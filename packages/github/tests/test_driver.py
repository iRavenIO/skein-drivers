"""What `GitHubApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import base64
import json
import re
import sys
import time
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, Service, service
from projects import ask, holding
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_github import GitHubApi

TOKEN = "token-of-the-test"
KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
PEM = KEY.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.TraditionalOpenSSL,
    serialization.NoEncryption(),
).decode()
APP = {"auth": "app", "app_id": "Iv23example", "installation_id": 7}
MINTED = "/app/installations/7/access_tokens"
JSON = {"Content-Type": "application/json"}


def make(root: Path, url: str, **settings: Any) -> Any:
    names = {"token": TOKEN, "private_key": PEM}
    wanted = "private_key" if settings.get("auth") == "app" else "token"
    environ = {f"SKEIN_DRIVERS__GITHUB__{wanted.upper()}": settings.pop(wanted, names[wanted])}
    return driver_for_test(
        GitHubApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    return lambda asked: Reply(status, json.dumps(body), {**JSON, **headers})


# ---- a request ----------------------------------------------------------------------------


def test_a_request_names_the_token_and_the_version_of_the_api(tmp_path: Path) -> None:
    with service(says({"number": 7})) as web:
        assert make(tmp_path, web.url).pulls_get("octocat", "Hello-World", 7) == {"number": 7}
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("GET", "/repos/octocat/Hello-World/pulls/7")
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"
    assert asked.headers["accept"] == "application/vnd.github+json"
    assert asked.headers["x-github-api-version"] == "2026-03-10"


def test_an_older_server_gets_its_own_version_or_none(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, api_version="2022-11-28").meta_get()
        make(tmp_path, web.url, api_version="").meta_get()
    old, none = web.asked
    assert old.headers["x-github-api-version"] == "2022-11-28"
    assert "x-github-api-version" not in none.headers


def test_a_list_follows_the_link_header(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        page = dict(asked.query).get("page", "1")
        more = {"Link": f'<{web.url}{asked.path}?per_page=100&page=2>; rel="next"'}
        found = json.dumps([{"number": int(page)}])
        return Reply(body=found, headers=JSON | (more if page == "1" else {}))

    with service(answer) as web:
        found = make(tmp_path, web.url).pulls_list("octocat", "Hello-World", state="all")
    assert found == [{"number": 1}, {"number": 2}]
    assert web.asked[0].query == [("state", "all"), ("per_page", "100")]


def test_a_list_inside_an_object_is_joined_too(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        last = ("page", "2") in asked.query
        more = {} if last else {"Link": f'<{web.url}{asked.path}?page=2>; rel="next"'}
        run = {"total_count": 2, "check_runs": [{"id": 2 if last else 1}]}
        return Reply(body=json.dumps(run), headers=JSON | more)

    with service(answer) as web:
        found = make(tmp_path, web.url).checks_list_for_ref("octocat", "Hello-World", "main")
    assert found == {"total_count": 2, "check_runs": [{"id": 1}, {"id": 2}]}


def test_a_path_with_folders_is_one_argument(tmp_path: Path) -> None:
    with service(says({"type": "file"})) as web:
        make(tmp_path, web.url).repos_get_content("octocat", "Hello-World", "docs/a b.md")
    assert web.asked[0].path == "/repos/octocat/Hello-World/contents/docs%2Fa%20b.md"


@pytest.mark.parametrize("status", [403, 429])
def test_the_secondary_limit_is_a_rate_limit(tmp_path: Path, status: int) -> None:
    said = {"message": "You have exceeded a secondary rate limit. Please wait."}
    with (
        service(says(said, status)) as web,
        pytest.raises(DriverError, match="secondary") as error,
    ):
        make(tmp_path, web.url).issues_create("octocat", "Hello-World", {"title": "x"})
    assert (error.value.kind, error.value.retry_after_s) == ("rate_limit", 60)
    assert error.value.data == {"status": status}


def test_another_403_stays_what_it_is(tmp_path: Path) -> None:
    said = {"message": "Resource not accessible by personal access token"}
    with service(says(said, 403)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).issues_create("octocat", "Hello-World", {"title": "x"})
    assert error.value.kind == "auth"


@pytest.mark.parametrize(("base", "path"), [("", "/graphql"), ("/api/v3", "/api/graphql")])
def test_graphql_and_where_an_enterprise_server_has_it(
    tmp_path: Path, base: str, path: str
) -> None:
    with service(says({"data": {"viewer": {"login": "octocat"}}})) as web:
        found = make(tmp_path, web.url + base).graphql_read("{ viewer { login } }")
    assert found == {"viewer": {"login": "octocat"}}
    assert [(a.method, a.path) for a in web.asked] == [("POST", path)]


# ---- a GitHub App -------------------------------------------------------------------------


def claims(asked: Asked) -> dict[str, Any]:
    """What the signed token of the app says, after its signature was checked."""
    head, body, signature = asked.headers["authorization"].removeprefix("Bearer ").split(".")
    KEY.public_key().verify(
        decoded(signature), f"{head}.{body}".encode(), padding.PKCS1v15(), hashes.SHA256()
    )
    assert json.loads(decoded(head)) == {"alg": "RS256", "typ": "JWT"}
    found: dict[str, Any] = json.loads(decoded(body))
    return found


def decoded(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def at(seconds: float) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + seconds))


@pytest.fixture
def github() -> Iterator[Service]:
    """Gives a new installation token each time, good for an hour."""
    given = iter(range(1, 9))

    def answer(asked: Asked) -> Reply:
        if asked.path != MINTED:
            return Reply(body='{"ok": true}')
        body = {"token": f"ghs_number{next(given)}", "expires_at": at(3600)}
        return Reply(201, json.dumps(body))

    with service(answer) as web:
        yield web


def test_an_app_gets_a_token_for_its_installation(tmp_path: Path, github: Service) -> None:
    driver = make(tmp_path, github.url, **APP)
    assert driver.meta_get() == {"ok": True}
    driver.issues_create("octocat", "Hello-World", {"title": "x"})
    minted, first, second = github.asked
    assert (minted.method, minted.path) == ("POST", MINTED)
    said = claims(minted)
    assert said["iss"] == "Iv23example"
    assert said["iat"] <= time.time() < said["exp"] <= time.time() + 600
    assert first.headers["authorization"] == "Bearer ghs_number1"
    assert second.headers["authorization"] == "Bearer ghs_number1"  # one token for both


def test_the_token_is_renewed_before_it_ends(
    tmp_path: Path, github: Service, monkeypatch: pytest.MonkeyPatch
) -> None:
    driver = make(tmp_path, github.url, **APP)
    driver.meta_get()
    real = time.time
    monkeypatch.setattr(time, "time", lambda: real() + 3400)
    driver.meta_get()
    assert [a.headers["authorization"] for a in github.asked if a.path == "/meta"] == [
        "Bearer ghs_number1",
        "Bearer ghs_number2",
    ]


def test_operations_of_the_app_itself_take_the_signed_token(
    tmp_path: Path, github: Service
) -> None:
    driver = make(tmp_path, f"{github.url}/api/v3", **APP)
    driver.apps_get_authenticated()
    driver.apps_get_repo_installation("octocat", "Hello-World")
    driver.api_get("/app/installations")
    assert [claims(asked)["iss"] for asked in github.asked] == ["Iv23example"] * 3


def test_the_operations_that_need_the_signed_token_are_known() -> None:
    from skein_drivers_github.driver import for_the_app

    (file,) = (Path(__file__).parents[1] / "vendor").glob("*.json")
    paths = json.loads(file.read_text(encoding="utf-8"))["paths"]
    wanted = {
        path
        for path, item in paths.items()
        for operation in item.values()
        if re.search(r"must use a \[JWT\]", operation.get("description", ""))
    }
    known = {path for path in paths if for_the_app(re.sub(r"\{\w+\}", "x", path))}
    assert len(wanted) > 15 and wanted <= known
    # The rest is below /app too, where the description says it in other words.
    assert all(path.startswith("/app/") for path in known - wanted)


@pytest.mark.parametrize(
    ("status", "kind"), [(401, "auth"), (404, "auth"), (422, "auth"), (502, "unavailable")]
)
def test_an_app_that_gets_no_token(tmp_path: Path, status: int, kind: str) -> None:
    with (
        service(says({"message": "no such app"}, status)) as web,
        pytest.raises(DriverError, match="no token for the installation 7.*no such app") as e,
    ):
        make(tmp_path, web.url, **APP).issues_create("octocat", "Hello-World", {"title": "x"})
    assert e.value.kind == kind
    # the issue was never sent
    assert e.value.data == {"status": status, "sent": False}
    assert [asked.path for asked in web.asked] == [MINTED]


def test_no_message_holds_the_token_of_the_installation(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == MINTED:
            return Reply(201, json.dumps({"token": "ghs_number1", "expires_at": at(3600)}))
        return Reply(400, json.dumps({"message": "what is ghs_number1?"}))

    with service(answer) as web, pytest.raises(DriverError, match=r"what is \*\*\*\?"):
        make(tmp_path, web.url, **APP).meta_get()


def test_a_cut_message_holds_no_part_of_the_token(tmp_path: Path) -> None:
    """The core masks a whole token. So the driver masks before it cuts a long message."""

    def answer(asked: Asked) -> Reply:
        if asked.path == MINTED:
            return Reply(201, json.dumps({"token": "ghs_number1", "expires_at": at(3600)}))
        size = int(dict(asked.query)["size"])
        return Reply(400, json.dumps({"message": "x" * size + "ghs_number1"}))

    with service(answer) as web:
        driver = make(tmp_path, web.url, **APP)
        for size in range(240, 300):
            with pytest.raises(DriverError) as error:
                driver.api_get("/meta", {"size": size})
            assert "ghs" not in error.value.message


@pytest.mark.parametrize(
    ("call", "status"),
    [("api_get('/meta')", 200), ("api_get('/app')", 200), ("api_get('/meta')", 400)],
)
def test_a_run_never_shows_a_token_that_the_driver_made(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, call: str, status: int
) -> None:
    """The service repeats what it was sent, in its answer or in an error: the token of the
    installation, or the one that the app signs."""
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__PRIVATE_KEY", PEM)

    def answer(asked: Asked) -> Reply:
        if asked.path == MINTED:
            return Reply(201, json.dumps({"token": "ghs_number1", "expires_at": at(3600)}))
        said = {"message": asked.headers["authorization"]}
        return Reply(status, json.dumps(said), JSON)

    with service(answer) as web:
        run = ask(tmp_path, "skein_drivers_github:GitHubApi", {"base_url": web.url, **APP}, call)
    if status == 200:
        assert run.status == "passed", run.explain()
        assert run.outputs("answer") == {"said": {"message": "Bearer ***"}}
    else:
        assert run.status == "failed" and "Bearer ***" in run.explain()
    for asked in web.asked:
        assert holding(run, asked.headers["authorization"].removeprefix("Bearer ")) == []


def test_a_key_that_is_none(tmp_path: Path, github: Service) -> None:
    driver = make(tmp_path, github.url, **APP, private_key="not-a-key")
    with pytest.raises(DriverError, match="private_key is no RSA key") as error:
        driver.meta_get()
    assert error.value.kind == "auth"
    assert "not-a-key" not in str(error.value)
    assert github.asked == []


@pytest.mark.parametrize("missing", ["app_id", "installation_id", "private_key"])
def test_an_app_needs_all_three_settings(tmp_path: Path, missing: str) -> None:
    given: dict[str, Any] = {**APP, "private_key": PEM}
    given[missing] = type(given[missing])()
    with pytest.raises(ValueError, match="auth app needs app_id, installation_id and private_key"):
        make(tmp_path, "https://api.github.com", **given)


def test_without_the_extra_it_says_what_to_install(
    tmp_path: Path, github: Service, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in [n for n in sys.modules if n.startswith("cryptography")]:
        monkeypatch.delitem(sys.modules, name)
    monkeypatch.setitem(sys.modules, "cryptography", None)
    with pytest.raises(DriverError, match=r"skein-drivers-github\[app\]"):
        make(tmp_path, github.url, **APP).meta_get()


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert (
            outcome(lambda: driver.issues_create("octocat", "Hello-World", {"title": "x"}))
            == WAYS[way]
        )


@pytest.mark.parametrize("way", WAYS)
def test_without_the_token_of_an_app_nothing_is_sent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str
) -> None:
    """The request for the token fails, so the one of the step never leaves."""
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings, **APP)
        kind, nothing_sent = outcome(
            lambda: driver.issues_create("octocat", "Hello-World", {"title": "x"})
        )
    assert (kind, nothing_sent) == (WAYS[way][0], True)


@pytest.mark.parametrize(
    "call",
    [
        lambda api: api.api_post("no-path"),
        lambda api: api.api("TRACE", "/x"),
        lambda api: api.issues_create("", "Hello-World", {"title": "x"}),
        lambda api: api.graphql("rename"),
        lambda api: api.graphql_read("mutation { a }"),
    ],
)
def test_a_call_that_is_refused(tmp_path: Path, call: Any) -> None:
    with service(says({})) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == ("invalid_request", True)
    assert web.asked == []

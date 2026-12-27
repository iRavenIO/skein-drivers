"""What `BitbucketApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from projects import ask, holding
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_bitbucket import BitbucketApi

TOKEN = "token-of-the-test"
EMAIL = "mia@example.com"
PAIR = base64.b64encode(f"{EMAIL}:{TOKEN}".encode()).decode()


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__BITBUCKET__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(BitbucketApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def test_an_access_token(tmp_path: Path) -> None:
    with service(says({"id": 1})) as web:
        assert make(tmp_path, web.url).get_repositories_pullrequests_by_pull_request_id(
            "team", "app", 1
        ) == {"id": 1}
    (asked,) = web.asked
    assert asked.path == "/repositories/team/app/pullrequests/1"
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_an_email_and_an_api_token(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, auth="basic", email=EMAIL).get_user()
    assert web.asked[0].headers["authorization"] == f"Basic {PAIR}"


def test_as_nobody(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, token="", auth="none").get_user()
    assert "authorization" not in web.asked[0].headers


@pytest.mark.parametrize(
    ("given", "missing"), [({"auth": "basic"}, "an email"), ({"token": ""}, "a token")]
)
def test_what_is_missing_is_said_before_a_request(
    tmp_path: Path, given: dict[str, str], missing: str
) -> None:
    with service(says({})) as web, pytest.raises(ValueError, match=missing):
        make(tmp_path, web.url, **given)
    assert web.asked == []


@pytest.mark.parametrize("secret", [TOKEN, PAIR, f"{EMAIL}:{TOKEN}"])
def test_no_error_shows_the_token(tmp_path: Path, secret: str) -> None:
    answer = says({"error": {"message": f"bad: {secret}."}}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, auth="basic", email=EMAIL).get_user()
    assert error.value.kind == "auth"
    assert TOKEN not in str(error.value) and PAIR not in str(error.value)


def test_no_record_of_a_run_holds_the_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__TOKEN", TOKEN)
    with service(lambda asked: Reply(body=json.dumps(asked.headers["authorization"]))) as web:
        settings = {"base_url": web.url, "auth": "basic", "email": EMAIL}
        run = ask(tmp_path, "skein_drivers_bitbucket:BitbucketApi", settings, "api_get('/echo')")
    assert run.status == "passed", run.explain()
    assert holding(run, f"{EMAIL}:{TOKEN}") == [] and holding(run, TOKEN) == []


def listed(pages: int, host: str = "") -> Answer:
    """Pages as Bitbucket gives them: the address of the next one is in `next`."""

    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query).get("page") or 1)
        body: dict[str, Any] = {"values": [number]}
        if number < pages:
            start = host or f"http://{asked.headers['host']}"
            body["next"] = f"{start}/repositories/team/app/pullrequests?page={number + 1}"
        return Reply(200, json.dumps(body))

    return answer


def test_the_address_of_the_next_page_is_followed(tmp_path: Path) -> None:
    with service(listed(3)) as web:
        found = make(tmp_path, web.url).get_repositories_pullrequests("team", "app")
    assert found["values"] == [1, 2, 3]
    assert [asked.query for asked in web.asked] == [
        [("pagelen", "50")],
        [("page", "2")],
        [("page", "3")],
    ]


def test_max_pages(tmp_path: Path) -> None:
    with service(listed(3)) as web:
        found = make(tmp_path, web.url, max_pages=2, page_size=0).get_repositories_pullrequests(
            "team", "app"
        )
    assert found["values"] == [1, 2]
    assert web.asked[0].query == []


def test_an_empty_list(tmp_path: Path) -> None:
    with service(says({"values": []})) as web:
        found = make(tmp_path, web.url).get_repositories_pullrequests("team", "app")
    assert found == {"values": []} and len(web.asked) == 1


def test_a_next_page_on_another_host_is_refused(tmp_path: Path) -> None:
    with (
        service(listed(2, "https://elsewhere.example")) as web,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, web.url).get_repositories_pullrequests("team", "app")
    assert error.value.kind == "invalid_request" and len(web.asked) == 1


def test_a_diff_is_text_and_the_token_stays_on_the_host(tmp_path: Path) -> None:
    text = {"Content-Type": "text/plain"}
    with service(lambda asked: Reply(200, "diff --git a b", text)) as other:
        elsewhere = other.url.replace("127.0.0.1", "localhost") + "/diff"

        def answer(asked: Asked) -> Reply:
            if asked.path.endswith("/diff"):
                return Reply(302, "", {"Location": "/here"})
            if asked.path == "/here":
                return Reply(302, "", {"Location": elsewhere})
            return Reply(404)

        with service(answer) as web:
            found = make(tmp_path, web.url).get_repositories_pullrequests_diff("team", "app", 1)
    assert found == "diff --git a b"
    assert web.asked[1].headers["authorization"] == f"Bearer {TOKEN}"
    assert "authorization" not in other.asked[0].headers


def test_a_file_in_a_folder(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, "x = 1", {"Content-Type": "text/plain"})) as web:
        driver = make(tmp_path, web.url)
        assert driver.get_repositories_src_by_path("team", "app", "main", "src/a b.py") == "x = 1"
        with pytest.raises(DriverError):
            driver.get_repositories_src_by_path("team", "app", "main", "src/../../user")
    assert [a.path for a in web.asked] == ["/repositories/team/app/src/main/src/a%20b.py"]


def test_nothing_there(tmp_path: Path) -> None:
    answer = says({"type": "error", "error": {"message": "No such repository."}}, 404)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_repositories_by_repo_slug("team", "none")
    assert error.value.kind == "not_found"
    assert "No such repository" in str(error.value)


@pytest.mark.parametrize("way", sorted(WAYS))
def test_what_a_failure_says_about_the_request(
    tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, **{"url": settings.pop("base_url"), "timeout": 1, **settings})
        call = lambda: driver.post_repositories_pullrequests_comments("t", "a", 1, {})  # noqa: E731
        assert outcome(call) == WAYS[way]


def listing(folder: str, kind: str = "commit_file", **more: Any) -> str:
    entry = {"type": kind, "path": f"{folder}/a.py"}
    return json.dumps({"values": [entry], "pagelen": 1, **more})


@pytest.mark.parametrize(
    ("body", "cut"),
    [
        (listing("src", next="/x?page=2"), True),
        (listing("src"), False),  # the last page
        (listing("other", next="/x?page=2"), False),  # a file that looks like one
        (listing("src", "issue", next="/x?page=2"), False),
        ('{"values": [], "next": "/x"}', False),
        ("plain text", False),
    ],
)
def test_a_directory_without_a_slash_says_that_it_is_cut(
    tmp_path: Path, body: str, cut: bool
) -> None:
    said: list[str] = []
    with service(lambda asked: Reply(200, body, {"Content-Type": "application/json"})) as web:
        driver = make(tmp_path, web.url)
        driver._more = said.append
        assert driver.get_repositories_src_by_path("team", "app", "main", "src") == body
    assert bool(said) is cut and len(web.asked) == 1


TRAP = '{"values": [1], "next": "/user?page=2"}'
JSON = {"Content-Type": "application/json"}
FILES: list[tuple[str, tuple[str, ...], dict[str, Any]]] = [
    ("get_repositories_src_by_path", ("team", "app", "main", "data.json"), {}),
    ("get_snippets_by_workspace_by_encoded_id_files_by_path", ("team", "x", "data.json"), {}),
    (
        "get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path",
        ("team", "x", "abc", "data.json"),
        {},
    ),
    ("get_repositories_downloads_by_filename", ("team", "app", "data.json"), {}),
]


@pytest.mark.parametrize(("name", "given", "more"), FILES, ids=[f[0] for f in FILES])
def test_a_file_comes_back_unchanged_with_one_request(
    tmp_path: Path, name: str, given: tuple[str, ...], more: dict[str, Any]
) -> None:
    with service(lambda asked: Reply(200, TRAP, JSON)) as web:
        assert getattr(make(tmp_path, web.url), name)(*given, **more) == TRAP
    assert len(web.asked) == 1 and web.asked[0].query == []


def test_a_property_is_one_answer(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, TRAP, JSON)) as web:
        found = make(tmp_path, web.url).get_repositories_properties_by_property_name(
            "team", "app", "key", "name"
        )
    assert found == json.loads(TRAP) and len(web.asked) == 1


def test_a_directory_listing_follows_its_pages(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        body: dict[str, Any] = {"values": [asked.query[-1][1]]}
        if ("page", "2") not in asked.query:
            body["next"] = f"http://{asked.headers['host']}{asked.path}?page=2"
        return Reply(200, json.dumps(body))

    with service(answer) as web:
        found = make(tmp_path, web.url).get_repositories_src_by_path("team", "app", "main", "src/")
    assert found["values"] == ["50", "2"]
    assert [a.path for a in web.asked] == ["/repositories/team/app/src/main/src/"] * 2


@pytest.mark.parametrize(
    ("name", "given"),
    [
        ("get_repositories_merge_queues", ("team", "app")),
        ("get_repositories_merge_queues_queue", ("team", "app", "q1")),
    ],
)
def test_a_merge_queue_has_pages_with_numbers(
    tmp_path: Path, name: str, given: tuple[str, ...]
) -> None:
    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query)["page"])
        values = [number, number] if number < 3 else [number]
        return Reply(200, json.dumps({"values": values, "page": number, "pagelen": 2}))

    with service(answer) as web:
        found = getattr(make(tmp_path, web.url, page_size=2), name)(*given)
    assert found["values"] == [1, 1, 2, 2, 3]
    assert web.asked[0].query == [("pagelen", "2"), ("page", "1")]


@pytest.mark.parametrize(
    ("name", "given", "body", "secret"),
    [
        ("post_repositories_hooks", ("t", "a"), {"secret": "fresh-123456"}, "fresh-123456"),
        (
            "post_repositories_pipelines_config_runners",
            ("t", "a"),
            {"oauth_client": {"secret": "fresh-654321"}},
            "fresh-654321",
        ),
        (
            "get_repositories_pipelines_steps",
            ("t", "a", "p"),
            {"values": [{"image": {"password": "fresh-abcdef"}}]},
            "fresh-abcdef",
        ),
    ],
)
def test_a_secret_in_an_answer_is_masked(
    tmp_path: Path, name: str, given: tuple[Any, ...], body: Any, secret: str
) -> None:
    with service(says(body)) as web:
        driver = make(tmp_path, web.url)
        getattr(driver, name)(*given)
    assert secret in driver._made

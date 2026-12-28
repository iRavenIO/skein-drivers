"""The `oci` driver: the contract suite over the fake, the flags, and a registry in the test."""

from __future__ import annotations

import base64
import functools
import hashlib
import json
import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from failures import WAYS, broken, outcome
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_oci import Oci, OciApi, ScriptedOci
from skein_drivers_oci import driver as module
from skein_drivers_openapi import flags

PASSWORD = "pw-of-the-test-1234567"
PAIR = base64.b64encode(f"mia:{PASSWORD}".encode()).decode()
IMAGE = "application/vnd.oci.image.manifest.v1+json"
INDEX = "application/vnd.oci.image.index.v1+json"
REPO = "team/app"


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


CONFIG = json.dumps(
    {
        "architecture": "amd64",
        "os": "linux",
        "created": "2026-01-02T03:04:05Z",
        "config": {"User": "app", "Labels": {"a": "b"}},
    }
).encode()
MANIFEST = (
    '{"schemaVersion": 2,\n  "mediaType": "'
    + IMAGE
    + '", "config": {"digest": "'
    + sha(CONFIG)
    + f'", "size": {len(CONFIG)}}}, "layers": []}}'
).encode()
DIGEST = sha(MANIFEST)

SAMPLES: dict[str, dict[str, Any]] = {
    "tags": {"repository": REPO},
    "manifest": {"repository": REPO, "reference": "v1"},
    "digest": {"repository": REPO, "reference": "v1"},
    "image_config": {"repository": REPO, "reference": "v1"},
    "referrers": {"repository": REPO, "digest": DIGEST},
    "tag": {"repository": REPO, "reference": "v1", "tag": "v2"},
    "delete": {"repository": REPO, "digest": DIGEST},
    "api_get": {"path": "/v2/"},
    "api_head": {"path": "/v2/"},
    "api_download": {"path": "/v2/", "to": "out"},
    "api_put": {"path": f"/v2/{REPO}/manifests/v3"},
    "api_delete": {"path": f"/v2/{REPO}/blobs/{DIGEST}"},
    "api_post": {"path": f"/v2/{REPO}/blobs/uploads/"},
    "api_patch": {"path": f"/v2/{REPO}/blobs/uploads/1"},
}

TestOci = contract_suite(Oci, functools.cache(lambda: ScriptedOci(empty=True)), samples=SAMPLES)


def make(root: Path, url: str, password: str | None = PASSWORD, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__OCI__TOKEN": password} if password else {}
    given: dict[str, Any] = {"base_url": url, **settings}
    if password:
        given.setdefault("user", "mia")
    else:
        given.setdefault("auth", "none")
    return driver_for_test(OciApi, root=root, settings=given, environ=environ)


def found(body: bytes = MANIFEST, kind: str = IMAGE, **headers: str) -> Reply:
    own = {"Content-Type": kind, "Docker-Content-Digest": sha(body)}
    return Reply(200, body, own | {k.replace("_", "-"): v for k, v in headers.items()})


def said(body: Any, status: int = 200, **headers: str) -> Reply:
    own = {"Content-Type": "application/json"}
    return Reply(
        status, json.dumps(body), own | {k.replace("_", "-"): v for k, v in headers.items()}
    )


def image(asked: Asked) -> Reply:
    if asked.method == "PUT":
        return Reply(201, "", {"Docker-Content-Digest": sha(asked.body)})
    if asked.method == "DELETE":
        return Reply(202, "")
    if asked.path.endswith(f"/blobs/{sha(CONFIG)}"):
        return Reply(200, CONFIG, {"Content-Type": "application/octet-stream"})
    return found()


def test_the_flag_of_every_capability() -> None:
    assert flags(Oci) == {
        "tags": "read_only",
        "manifest": "read_only",
        "digest": "read_only",
        "image_config": "read_only",
        "referrers": "read_only",
        "tag": "idempotent",
        "delete": "idempotent",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_put": "idempotent",
        "api_delete": "idempotent",
        "api_post": "",
        "api_patch": "",
    }


# ---- reading ---------------------------------------------------------------------------------


def test_the_manifest_the_digest_and_the_config(tmp_path: Path) -> None:
    with service(image) as web:
        api = make(tmp_path, web.url, None)
        got = api.manifest(REPO, "v1")
        assert got == {"digest": DIGEST, "media_type": IMAGE, "manifest": json.loads(MANIFEST)}
        assert (
            "application/vnd.docker.distribution.manifest.list.v2+json"
            in (web.asked[0].headers["accept"])
        )
        assert api.digest(REPO, "v1") == {"digest": DIGEST}
        assert web.asked[-1].method == "HEAD"
        config = api.image_config(REPO, "v1")
    assert config["user"] == "app" and config["labels"] == {"a": "b"}
    assert config["created"] == "2026-01-02T03:04:05Z" and config["digest"] == DIGEST


def test_the_config_of_one_platform_of_an_index(tmp_path: Path) -> None:
    index = json.dumps(
        {
            "schemaVersion": 2,
            "mediaType": INDEX,
            "manifests": [
                {
                    "digest": "sha256:" + "0" * 64,
                    "platform": {"os": "linux", "architecture": "arm"},
                },
                {"digest": DIGEST, "platform": {"os": "linux", "architecture": "amd64"}},
            ],
        }
    ).encode()

    def answer(asked: Asked) -> Reply:
        return found(index, INDEX) if asked.path.endswith("/v1") else image(asked)

    with service(answer) as web:
        api = make(tmp_path, web.url, None)
        assert api.image_config(REPO, "v1")["user"] == "app"
        with pytest.raises(DriverError, match="linux/arm") as error:
            api.image_config(REPO, "v1", platform="windows/amd64")
    assert error.value.kind == "invalid_request"


@pytest.mark.parametrize("call", ["manifest", "digest"])
def test_a_digest_that_does_not_fit_is_an_error(tmp_path: Path, call: str) -> None:
    other = "sha256:" + "1" * 64
    with service(lambda asked: found()) as web, pytest.raises(DriverError, match="digest"):
        getattr(make(tmp_path, web.url, None), call)(REPO, other)
    with service(lambda asked: found(Docker_Content_Digest=other)) as web:
        api = make(tmp_path, web.url, None)
        if call == "manifest":
            with pytest.raises(DriverError, match="digest"):
                api.manifest(REPO, "v1")


def test_a_blob_that_does_not_fit_its_digest_is_an_error(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if "/blobs/" in asked.path:
            return Reply(200, b'{"os": "other"}', {"Content-Type": "application/octet-stream"})
        return found()

    with service(answer) as web, pytest.raises(DriverError, match="digest"):
        make(tmp_path, web.url, None).image_config(REPO, "v1")


def test_a_redirect_of_a_blob_to_another_host_goes_without_the_token(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, CONFIG, {})) as store:

        def answer(asked: Asked) -> Reply:
            if "authorization" not in asked.headers:
                return Reply(401, "", {"WWW-Authenticate": 'Basic realm="r"'})
            if "/blobs/" in asked.path:
                return Reply(307, "", {"Location": f"{store.url}/data"})
            return found()

        with service(answer) as web:
            assert make(tmp_path, web.url).image_config(REPO, "v1")["user"] == "app"
    assert "authorization" not in store.asked[0].headers


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    reply = Reply(302, "", {"Location": "/users/sign_in"})
    with service(lambda asked: reply) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, None).manifest(REPO, "v1")
    assert error.value.kind == "auth"


def test_the_tags_of_every_page(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if ("last", "b") in asked.query:
            return said({"name": REPO, "tags": ["c"]})
        link = f'</v2/{REPO}/tags/list?n=2&last=b>; rel="next"'
        return said({"name": REPO, "tags": ["a", "b"]}, Link=link)

    with service(answer) as web:
        got = make(tmp_path, web.url, None).tags(REPO)
        assert got == {"name": REPO, "tags": ["a", "b", "c"], "truncated": False}
        cut = make(tmp_path, web.url, None, max_pages=1).tags(REPO)
    assert cut == {"name": REPO, "tags": ["a", "b"], "truncated": True}


def test_an_empty_list_of_tags(tmp_path: Path) -> None:
    with service(lambda asked: said({"name": REPO, "tags": None})) as web:
        assert make(tmp_path, web.url, None).tags(REPO)["tags"] == []


@pytest.mark.parametrize(
    "link",
    [
        "http://other.example/v2/team/app/tags/list?last=a",
        "http://x:abc/v2/team/app/tags/list",
        "/v2/team/app/manifests/v1",
        "/v2/team/app/tags/list?n=100",  # used already
    ],
)
def test_a_next_page_that_is_not_taken(tmp_path: Path, link: str) -> None:
    reply = said({"tags": ["a"]}, Link=f'<{link}>; rel="next"')
    with service(lambda asked: reply) as web:
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).tags(REPO)
        assert len(web.asked) == 1
    assert "sent" not in error.value.data and PASSWORD not in str(error.value)


@pytest.mark.parametrize("body", ["<html>log in</html>", "[1]", '{"other": 1}'])
def test_an_answer_that_is_no_list_of_tags(tmp_path: Path, body: str) -> None:
    reply = Reply(200, body, {"Content-Type": "text/html"})
    with service(lambda asked: reply) as web, pytest.raises(DriverError):
        make(tmp_path, web.url, None).tags(REPO)


def test_referrers_and_the_older_way(tmp_path: Path) -> None:
    index = {
        "schemaVersion": 2,
        "mediaType": INDEX,
        "manifests": [{"digest": "sha256:" + "2" * 64}],
    }
    with service(lambda asked: said(index)) as web:
        got = make(tmp_path, web.url, None).referrers(REPO, DIGEST)
    assert got == {"manifests": index["manifests"], "truncated": False}
    tag = DIGEST.replace(":", "-")

    def older(asked: Asked) -> Reply:
        if "/referrers/" in asked.path:
            return Reply(404)
        if asked.path.endswith(tag):
            return found(json.dumps(index).encode(), INDEX)
        return found()

    with service(older) as web:
        got = make(tmp_path, web.url, None).referrers(REPO, DIGEST)
    assert got["manifests"] == index["manifests"]

    def none(asked: Asked) -> Reply:
        return found() if asked.path.endswith(DIGEST) and "/manif" in asked.path else Reply(404)

    with service(none) as web:
        assert make(tmp_path, web.url, None).referrers(REPO, DIGEST)["manifests"] == []
    with service(lambda asked: Reply(404)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, None).referrers(REPO, DIGEST)
    assert error.value.kind == "not_found"


# ---- changing --------------------------------------------------------------------------------


def test_tag_writes_back_the_exact_bytes(tmp_path: Path) -> None:
    with service(image) as web:
        assert make(tmp_path, web.url, None).tag(REPO, "v1", "v2") == {
            "digest": DIGEST,
            "tag": "v2",
        }
    put = web.asked[-1]
    assert (put.method, put.path) == ("PUT", f"/v2/{REPO}/manifests/v2")
    assert put.body == MANIFEST and put.headers["content-type"] == IMAGE


@pytest.mark.parametrize(
    "reply",
    [Reply(202, ""), Reply(201, "", {"Docker-Content-Digest": "sha256:" + "3" * 64})],
)
def test_a_tag_that_is_not_surely_written(tmp_path: Path, reply: Reply) -> None:
    def answer(asked: Asked) -> Reply:
        return reply if asked.method == "PUT" else found()

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, None).tag(REPO, "v1", "v2")
    assert "sent" not in error.value.data


def test_delete_takes_a_digest_and_no_tag(tmp_path: Path) -> None:
    with service(image) as web:
        api = make(tmp_path, web.url, None)
        assert api.delete(REPO, DIGEST) == {"digest": DIGEST, "deleted": True}
        calls: list[Callable[[], Any]] = [
            lambda: api.delete(REPO, "v1"),
            lambda: api.api_delete(f"/v2/{REPO}/manifests/v1"),
            lambda: api.api_delete(f"/v2/{REPO}/manifests/v1/"),
            lambda: api.api_delete(f"/v2/{REPO}/%6Danifests/v1"),
            lambda: api.api_delete(f"/v2/{REPO}/tags/reference/v1"),
        ]
        for call in calls:
            with pytest.raises(DriverError) as error:
                call()
            assert error.value.data == {"sent": False}
        assert len(web.asked) == 1


@pytest.mark.parametrize(
    ("name", "args"),
    [
        ("tags", ("../x",)),
        ("tags", ("a?b",)),
        ("manifest", ("a", "x/y")),
        ("tag", ("a", "v1", "..")),
        ("referrers", ("a", "v1")),
        ("api_get", ("/token",)),
        ("api_get", ("/service/token",)),
    ],
)
def test_a_name_that_is_none_is_refused(tmp_path: Path, name: str, args: tuple[str, ...]) -> None:
    api = make(tmp_path, "http://127.0.0.1:1")
    with pytest.raises(DriverError) as error:
        getattr(api, name)(*args)
    assert error.value.data == {"sent": False}


def test_a_token_in_a_raw_answer_is_a_secret(tmp_path: Path) -> None:
    with service(lambda asked: said({"token": "handed-out-12345"})) as web:
        api = make(tmp_path, web.url, None)
        api.api_get("/v2/token")
    assert "handed-out-12345" not in api._clean("handed-out-12345")


# ---- logging in ------------------------------------------------------------------------------


class Registry:
    """A registry that wants a token from its own `/token`, or from `realm`."""

    def __init__(self, realm: str = "", expires: int = 300) -> None:
        self.realm, self.expires, self.url = realm, expires, ""
        self.tokens: list[str] = []
        self.ended: set[str] = set()

    def __call__(self, asked: Asked) -> Reply:
        if asked.path == "/token":
            self.tokens.append(f"tok-{len(self.tokens)}-abcdefgh")
            return said({"token": self.tokens[-1], "expires_in": self.expires})
        sent = asked.headers.get("authorization", "").removeprefix("Bearer ")
        if sent not in self.tokens or sent in self.ended:
            realm = self.realm or f"{self.url}/token"
            scope = f"repository:{REPO}:{'pull' if asked.method in ('GET', 'HEAD') else 'push'}"
            header = f'Bearer realm="{realm}",service="reg",scope="{scope}"'
            return Reply(401, "", {"WWW-Authenticate": header})
        return image(asked)


def test_a_token_is_got_once_and_again_when_it_ended(tmp_path: Path) -> None:
    registry = Registry()
    with service(registry) as web:
        registry.url = web.url
        api = make(tmp_path, web.url)
        api.manifest(REPO, "v1")
        api.manifest(REPO, "v1")
        assert len(registry.tokens) == 1
        registry.ended.add(registry.tokens[0])
        api.manifest(REPO, "v1")
        assert len(registry.tokens) == 2
        api.tag(REPO, "v1", "v2")  # another right
    asked = [a for a in web.asked if a.path == "/token"]
    assert asked[0].headers["authorization"] == f"Basic {PAIR}"
    assert ("scope", f"repository:{REPO}:pull") in asked[0].query
    assert ("service", "reg") in asked[0].query
    assert web.asked[-1].body == MANIFEST
    assert all(t not in api._clean(t) for t in registry.tokens)


def test_a_token_that_has_run_out_is_not_sent(tmp_path: Path) -> None:
    registry = Registry(expires=0)
    with service(registry) as web:
        registry.url = web.url
        api = make(tmp_path, web.url)
        api.manifest(REPO, "v1")
        api.manifest(REPO, "v1")
    assert len(registry.tokens) == 2
    assert "authorization" not in web.asked[3].headers


def test_as_nobody_the_token_is_asked_without_a_password(tmp_path: Path) -> None:
    registry = Registry()
    with service(registry) as web:
        registry.url = web.url
        make(tmp_path, web.url, None).manifest(REPO, "v1")
    assert "authorization" not in web.asked[1].headers


def stand_in(monkeypatch: pytest.MonkeyPatch, registry: Registry) -> list[httpx.Request]:
    """The token server over https, without a network."""
    seen: list[httpx.Request] = []

    def answer(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        registry.tokens.append("tok-abcdefgh")
        return httpx.Response(200, json={"access_token": "tok-abcdefgh"})

    monkeypatch.setattr(
        OciApi,
        "_login_client",
        lambda self, address: httpx.Client(transport=httpx.MockTransport(answer)),
    )
    return seen


@pytest.mark.parametrize(
    ("realm", "settings"),
    [
        ("https://auth.example/token", {"token_hosts": ["auth.example"]}),
        ("https://auth.example:8443/token", {"token_hosts": ["auth.example:8443"]}),
    ],
)
def test_a_token_host_of_the_settings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, realm: str, settings: dict[str, Any]
) -> None:
    registry = Registry(realm)
    seen = stand_in(monkeypatch, registry)
    with service(registry) as web:
        make(tmp_path, web.url, **settings).manifest(REPO, "v1")
    assert seen[0].headers["authorization"] == f"Basic {PAIR}"


@pytest.mark.parametrize(
    "realm",
    [
        "https://evil.example/token",
        "http://auth.example/token",
        "https://auth.example:444/token",
        "https://a@auth.example/token",
        "https://auth.example.evil.example/token",
        "https://x:abc/token",
        "/token",
        "",
    ],
)
def test_a_token_address_on_a_strange_host_gets_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, realm: str
) -> None:
    registry = Registry(realm or " ")
    seen = stand_in(monkeypatch, registry)
    with service(registry) as web:
        api = make(tmp_path, web.url, token_hosts=["auth.example"])
        with pytest.raises(DriverError) as error:
            api.manifest(REPO, "v1")
        assert len(web.asked) == 1
    assert error.value.kind == "auth" and not seen
    assert PASSWORD not in str(error.value) and "sent" not in error.value.data


def test_docker_hub_is_known(tmp_path: Path) -> None:
    api = make(tmp_path, "https://registry-1.docker.io")
    assert api._token_address("https://auth.docker.io/token")
    with pytest.raises(DriverError):
        make(tmp_path, "https://other.example")._token_address("https://auth.docker.io/token")


@pytest.mark.parametrize(
    "reply", [Reply(401), Reply(302, "", {"Location": "/login"}), said({"nothing": 1})]
)
def test_a_token_server_that_refuses(tmp_path: Path, reply: Reply) -> None:
    registry = Registry()

    def answer(asked: Asked) -> Reply:
        return reply if asked.path == "/token" else registry(asked)

    with service(answer) as web:
        registry.url = web.url
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).manifest(REPO, "v1")
    assert error.value.kind == "auth" and PASSWORD not in str(error.value)


def test_a_refusal_holds_no_secret(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if "authorization" not in asked.headers:
            return Reply(401, "", {"WWW-Authenticate": 'Basic realm="r"'})
        errors = [{"code": "DENIED", "message": f"{asked.headers['authorization']} {PASSWORD}"}]
        return said({"errors": errors}, 403)

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).tags(REPO)
    assert error.value.kind == "auth" and "DENIED" in str(error.value)
    assert PASSWORD not in str(error.value) and PAIR not in str(error.value)


@pytest.mark.parametrize("way", list(WAYS))
@pytest.mark.parametrize(("name", "args"), [("tags", (REPO,)), ("delete", (REPO, DIGEST))])
def test_each_way_to_fail(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str, name: str, args: tuple[str, ...]
) -> None:
    with broken(way, monkeypatch) as settings:
        api = make(tmp_path, **{"url": settings.pop("base_url")}, **settings)
        assert outcome(lambda: getattr(api, name)(*args)) == WAYS[way]


@pytest.mark.parametrize(
    "settings",
    [{"auth": "bearer"}, {"user": "a:b"}, {"user": None}, {"token_hosts": ["http://x"]}],
)
def test_a_setting_that_is_wrong(tmp_path: Path, settings: dict[str, Any]) -> None:
    with pytest.raises(Exception, match="auth|user|token_hosts"):
        make(tmp_path, "https://r.example", **settings)


def test_a_password_is_needed(tmp_path: Path) -> None:
    with pytest.raises(Exception, match="token"):
        make(tmp_path, "https://r.example", None, auth="basic", user="mia")


def test_a_secret_deep_in_a_raw_answer_is_told(tmp_path: Path) -> None:
    body = {"items": [{"token": "deep-secret-123456"}]}
    with service(lambda asked: said(body)) as web:
        api = make(tmp_path, web.url, None)
        api.api_get("/v2/_catalog")
    assert "deep-secret-123456" not in api._clean("deep-secret-123456")


def sha5(data: bytes) -> str:
    return "sha512:" + hashlib.sha512(data).hexdigest()


def manifest_of(blob: str, size: Any) -> bytes:
    described: dict[str, Any] = {"digest": blob}
    if size is not None:
        described["size"] = size
    return json.dumps({"schemaVersion": 2, "mediaType": IMAGE, "config": described}).encode()


def serve(manifest: bytes, blob: bytes, **headers: str) -> Callable[[Asked], Reply]:
    def answer(asked: Asked) -> Reply:
        if "/blobs/" in asked.path:
            return Reply(200, blob, {"Content-Type": "application/octet-stream"})
        return Reply(200, manifest, {"Content-Type": IMAGE} | headers)

    return answer


def test_sha512(tmp_path: Path) -> None:
    manifest = manifest_of(sha5(CONFIG), len(CONFIG))
    header = {"Docker-Content-Digest": sha5(manifest)}
    with service(serve(manifest, CONFIG, **header)) as web:
        api = make(tmp_path, web.url, None)
        assert api.image_config(REPO, sha5(manifest))["config_digest"] == sha5(CONFIG)
        assert api.digest(REPO, sha5(manifest)) == {"digest": sha5(manifest)}


def test_an_answer_without_the_digest_header(tmp_path: Path) -> None:
    with service(serve(MANIFEST, CONFIG)) as web:
        api = make(tmp_path, web.url, None)
        assert api.digest(REPO, "v1") == {"digest": DIGEST}
        assert api.manifest(REPO, DIGEST)["digest"] == DIGEST
    assert [asked.method for asked in web.asked] == ["HEAD", "GET", "GET"]


@pytest.mark.parametrize("size", [None, 10, len(CONFIG) + 1, "7"])
def test_a_config_of_another_length_than_said(tmp_path: Path, size: Any) -> None:
    answer = serve(manifest_of(sha(CONFIG), size), CONFIG)
    with service(answer) as web, pytest.raises(DriverError, match="size"):
        make(tmp_path, web.url, None).image_config(REPO, "v1")


@pytest.mark.parametrize("call", ["manifest", "image_config"])
def test_reading_stops_at_the_limit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, call: str
) -> None:
    monkeypatch.setattr(module, "MAX_CONFIG", 1000)
    large = b"x" * 5000
    manifest = manifest_of(sha(large), 10) if call == "image_config" else large
    with service(serve(manifest, large)) as web, pytest.raises(DriverError) as error:
        getattr(make(tmp_path, web.url, None), call)(REPO, "v1")
    assert "too large" in str(error.value) and error.value.kind == "invalid_request"


def index_of(*entries: Any) -> bytes:
    return json.dumps({"schemaVersion": 2, "mediaType": INDEX, "manifests": entries}).encode()


AMD = {"os": "linux", "architecture": "amd64"}


@pytest.mark.parametrize(
    "index",
    [
        index_of("x"),
        index_of({"digest": 5, "platform": AMD}),
        index_of({"digest": DIGEST, "platform": "linux/amd64"}),
        json.dumps({"schemaVersion": 2, "mediaType": INDEX, "manifests": 5}).encode(),
    ],
)
def test_an_index_that_is_wrong(tmp_path: Path, index: bytes) -> None:
    with service(lambda asked: found(index, INDEX)) as web, pytest.raises(DriverError):
        make(tmp_path, web.url, None).image_config(REPO, "v1")


@pytest.mark.parametrize(("deep", "fine"), [(2, True), (3, True), (4, False)])
def test_an_index_inside_an_index(tmp_path: Path, deep: int, fine: bool) -> None:
    documents = {sha(MANIFEST): (MANIFEST, IMAGE)}
    below = DIGEST
    for level in range(deep):
        kind = IMAGE if level == 0 else INDEX
        entry: dict[str, Any] = {"digest": below, "mediaType": kind}
        if level == 0:
            entry["platform"] = AMD
        index = index_of(entry)
        below = sha(index)
        documents[below] = (index, INDEX)

    def answer(asked: Asked) -> Reply:
        if "/blobs/" in asked.path:
            return image(asked)
        name = asked.path.rpartition("/")[2]
        return found(*documents[below if name == "v1" else name])

    with service(answer) as web:
        api = make(tmp_path, web.url, None)
        if fine:
            assert api.image_config(REPO, "v1")["user"] == "app"
        else:
            with pytest.raises(DriverError, match="index"):
                api.image_config(REPO, "v1")


BEARER = 'Bearer realm="https://auth.example/token",service="reg",scope="repository:a:pull"'
BASIC = 'Basic realm="Registry Realm"'


@pytest.mark.parametrize(
    "headers",
    [
        {"WWW-Authenticate": f"{BEARER}, {BASIC}"},
        {"WWW-Authenticate": f"{BASIC}, {BEARER}"},
        {"WWW-Authenticate": BEARER, "www-authenticate": BASIC},
    ],
)
def test_each_challenge_is_read_by_itself(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, headers: dict[str, str]
) -> None:
    registry = Registry()
    seen = stand_in(monkeypatch, registry)

    def answer(asked: Asked) -> Reply:
        sent = asked.headers.get("authorization", "")
        return image(asked) if sent.startswith("Bearer ") else Reply(401, "", headers)

    with service(answer) as web:
        make(tmp_path, web.url, token_hosts=["auth.example"]).manifest(REPO, "v1")
    assert seen[0].url.host == "auth.example"
    assert ("service", "reg") in seen[0].url.params.multi_items()


def test_a_platform_that_is_null_counts_as_none(tmp_path: Path) -> None:
    index = index_of(
        {"digest": "sha256:" + "0" * 64, "platform": None}, {"digest": DIGEST, "platform": AMD}
    )

    def answer(asked: Asked) -> Reply:
        return found(index, INDEX) if asked.path.endswith("/v1") else image(asked)

    with service(answer) as web:
        assert make(tmp_path, web.url, None).image_config(REPO, "v1")["user"] == "app"


def test_every_inner_index_is_searched(tmp_path: Path) -> None:
    other = {"os": "linux", "architecture": "arm"}
    first = index_of({"digest": "sha256:" + "0" * 64, "platform": other})
    second = index_of({"digest": DIGEST, "platform": AMD})
    outer = index_of(*({"digest": sha(one), "mediaType": INDEX} for one in (first, second)))
    documents = {"v1": outer, sha(first): first, sha(second): second}

    def answer(asked: Asked) -> Reply:
        name = asked.path.rpartition("/")[2]
        return found(documents[name], INDEX) if name in documents else image(asked)

    with service(answer) as web:
        api = make(tmp_path, web.url, None)
        assert api.image_config(REPO, "v1")["user"] == "app"
        with pytest.raises(DriverError, match="no image for windows/amd64.*linux/arm"):
            api.image_config(REPO, "v1", platform="windows/amd64")


@pytest.mark.parametrize("held", ["PUT", "GET"])
def test_a_call_during_another_is_not_changed_by_it(tmp_path: Path, held: str) -> None:
    there, go = threading.Event(), threading.Event()

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/tags/list"):
            return said({"tags": []})
        if asked.method == held and not there.is_set():
            there.set()
            go.wait(5)
        return image(asked)

    with service(answer) as web, ThreadPoolExecutor(1) as other:
        api = make(tmp_path, web.url, None)
        # A tag holds the Content-Type of its manifest, a read holds the limit of its size.
        slow = other.submit(api.tag, REPO, "v1", "v2")
        assert there.wait(5)
        assert api.tags(REPO)["tags"] == []
        assert api.api_download("/v2/_catalog", "out")["size"] == len(MANIFEST)
        go.set()
        assert slow.result(10)["digest"] == DIGEST
    (listed,) = [a for a in web.asked if a.path.endswith("/tags/list")]
    assert "content-type" not in listed.headers


def test_a_platform_of_a_very_long_word_is_left_out(tmp_path: Path) -> None:
    platform = {"os": "linux", "architecture": "x" * 4094}
    index = index_of({"digest": DIGEST, "platform": platform})
    answer = service(lambda asked: found(index, INDEX))
    with answer as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, None).image_config(REPO, "v1", platform="windows/amd64")
    assert error.value.message == (
        "there is no image for windows/amd64: there are "
        "(an answer of 4100 characters without a space to cut it at, not shown)"
    )


@pytest.mark.parametrize("length", [300, 4100])
def test_a_long_token_host_does_not_push_out_the_advice(tmp_path: Path, length: int) -> None:
    api = make(tmp_path, "https://registry.example")
    with pytest.raises(DriverError) as error:
        api._token_address(f"https://{'x' * length}/token")
    told = "it needs https, and its host in token_hosts. The host: "
    assert told in error.value.message
    assert error.value.message.endswith(
        "characters without a space to cut it at, not shown)" if length > 4000 else "x..."
    )

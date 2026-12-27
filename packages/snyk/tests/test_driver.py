"""What `SnykApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_snyk import Snyk, SnykApi
from skein_drivers_snyk.driver import NO_NEXT

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__SNYK__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(SnykApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, kind: str = "application/json") -> Answer:
    text = body if isinstance(body, str) else json.dumps(body)
    return lambda asked: Reply(status, text, {"Content-Type": kind})


def page(ids: list[str], after: Any = None) -> str:
    links = {"next": after} if after else {}
    return json.dumps({"data": [{"id": i} for i in ids], "links": links})


def pages(*found: str) -> Answer:
    left = list(found)
    return lambda asked: Reply(200, left.pop(0), {"Content-Type": "application/vnd.api+json"})


def test_the_word_token_and_the_version(tmp_path: Path) -> None:
    with service(says({"data": []})) as web:
        driver = make(tmp_path, web.url + "/rest")
        driver.list_orgs()
        driver.api_get("/self")
        make(tmp_path, web.url, auth="bearer", api_version="2025-11-05").list_orgs()
    assert web.asked[0].headers["authorization"] == f"token {TOKEN}"
    assert web.asked[2].headers["authorization"] == f"Bearer {TOKEN}"
    versions = [dict(a.query)["version"] for a in web.asked]
    assert versions == ["2026-09-09", "2026-09-09", "2025-11-05"]
    assert web.asked[1].path == "/rest/self"


@pytest.mark.parametrize(
    ("given", "missing"), [({"token": ""}, "a token"), ({"api_version": "x"}, "api_version")]
)
def test_what_is_missing_is_said_first(tmp_path: Path, given: Any, missing: str) -> None:
    with pytest.raises(ValueError, match=missing):
        make(tmp_path, "http://127.0.0.1:1", **given)


def test_all_pages_of_a_list(tmp_path: Path) -> None:
    second = "/orgs?version=2026-09-09&starting_after=a"
    third = {"href": "/rest/orgs?starting_after=b"}
    with service(pages(page(["a"], second), page(["b"], third), page(["c"]))) as web:
        found = make(tmp_path, web.url + "/rest", page_size=25).list_orgs()
    assert [i["id"] for i in found["data"]] == ["a", "b", "c"]
    assert [a.path for a in web.asked] == ["/rest/orgs"] * 3
    assert ("limit", "20") in web.asked[0].query
    assert [[n for n, _ in a.query].count("version") for a in web.asked] == [1, 1, 1]
    assert ("starting_after", "b") in web.asked[2].query


def test_an_empty_list_max_pages_and_another_host(tmp_path: Path) -> None:
    with service(pages(page([]))) as web:
        assert make(tmp_path, web.url).list_orgs()["data"] == []
    with service(pages(page(["a"], "/orgs?starting_after=a"))) as web:
        assert len(make(tmp_path, web.url, max_pages=1).list_orgs()["data"]) == 1
    other = "http://elsewhere.invalid/rest/orgs"
    with service(pages(page(["a"], other))) as web, pytest.raises(DriverError, match="host"):
        make(tmp_path, web.url).list_orgs()
    assert len(web.asked) == 1


def test_the_lists_without_a_next_page_are_these(tmp_path: Path) -> None:
    vendor = Path(__file__).parents[1] / "vendor" / "openapi.json"
    text = json.loads(vendor.read_bytes())

    def resolve(node: Any) -> Any:
        while "$ref" in node:
            found = text
            for part in node["$ref"][2:].split("/"):
                found = found[part]
            node = found
        return node

    def properties(node: Any) -> dict[str, Any]:
        node = resolve(node)
        found = dict(node.get("properties", {}))
        for part in node.get("allOf", []):
            found |= properties(part)
        return found

    cut = set()
    for path, item in text["paths"].items():
        get = item.get("get")
        if not get:
            continue
        names = {resolve(p)["name"] for p in get.get("parameters", [])}
        answer = resolve(get["responses"].get("200", {"content": {}})).get("content", {})
        for media in list(answer.values())[:1]:
            fields = properties(media.get("schema", {}))
            many = resolve(fields.get("data", {})).get("type") == "array"
            links = properties(fields.get("links", {}))
            if "limit" in names and many and "next" not in links:
                cut.add(path)
    assert cut == {Snyk.operations[name]["path"] for name in NO_NEXT}


def test_a_full_list_without_a_next_page_says_that_it_may_be_cut(tmp_path: Path) -> None:
    with service(says({"data": [{}] * 100, "links": {}})) as web:
        driver = make(tmp_path, web.url)
        driver.get_filter_values_org("o", "severity")
    assert ("limit", "100") in web.asked[0].query
    assert "may be more" in str(driver.log.records)


def test_the_secrets_of_an_answer_are_masked(tmp_path: Path) -> None:
    made = {"data": {"attributes": {"client_secret": "shh-123456", "api_key": "key-654321"}}}
    with service(says(made)) as web:
        driver = make(tmp_path, web.url)
        assert driver.api_post("/orgs/o/apps", body={}) == made
    for secret in ("shh-123456", "key-654321"):
        assert secret not in driver._clean(f"said {secret}")


def test_a_page_to_sign_in_is_no_success(tmp_path: Path) -> None:
    web_page = says("<html>sign in</html>", kind="text/html")
    with service(web_page) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).list_orgs()
    assert error.value.kind == "auth"


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"errors": [{"detail": f"bad: {TOKEN}."}]}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).list_orgs()
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


@pytest.mark.parametrize("way", WAYS)
def test_what_a_failure_says(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        given = {"timeout": 1.0, **settings}
        driver = make(tmp_path, given.pop("base_url"), **given)
        assert outcome(lambda: driver.list_orgs()) == WAYS[way]


@pytest.mark.parametrize("name", ["list_findings", "list_component_findings"])
def test_findings_are_asked_in_pages(tmp_path: Path, name: str) -> None:
    given = ("o", "t") if name == "list_findings" else ("o", "t", "c")
    with service(pages(page(["a"], "/x?starting_after=a"), page(["b"]))) as web:
        found = getattr(make(tmp_path, web.url), name)(*given)
    assert [i["id"] for i in found["data"]] == ["a", "b"]
    assert ("limit", "100") in web.asked[0].query


def test_the_projects_of_an_asset_have_a_next_page(tmp_path: Path) -> None:
    with service(pages(page(["a"], "/x?starting_after=a"), page(["b"]))) as web:
        found = make(tmp_path, web.url).list_asset_projects_org("o", "asset")
    assert [i["id"] for i in found["data"]] == ["a", "b"]

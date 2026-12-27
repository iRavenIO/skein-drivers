"""The generator: what it writes for a small description that has every feature."""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import inspect
import io
import json
import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml
from pets import Reply, service
from skein import Driver
from skein.testing import driver_for_test

from skein_drivers_openapi import OpenApiDriver, flags
from skein_drivers_openapi.generate import main

DESCRIPTIONS = Path(__file__).parent / "descriptions"
SHELF, CLASH = DESCRIPTIONS / "shelf.yaml", DESCRIPTIONS / "clash.json"
RAW = {
    "api_get": "read_only",
    "api_head": "read_only",
    "api_put": "idempotent",
    "api_delete": "idempotent",
    "api_post": "",
    "api_patch": "",
    "api_download": "idempotent",
}


def generate(description: Path, package: Path, *more: str, name: str = "shelf") -> Path:
    command = [str(description), "--package", str(package), "--name", name, *more]
    assert main(command) == 0
    return package / "src" / f"skein_drivers_{name}" / "generated.py"


def load(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(f"generated_{abs(hash(path))}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def shelf(tmp_path: Path) -> type[Driver]:
    found: type[Driver] = load(generate(SHELF, tmp_path)).Shelf
    return found


def test_one_capability_for_each_operation_with_the_flag_of_its_method(
    shelf: type[Driver],
) -> None:
    assert flags(shelf) == {
        "books_list": "read_only",
        "add_book": "",
        "replace_book": "idempotent",
        "change_book": "",
        "delete_book": "idempotent",
        "book_exists": "read_only",
        "upload_cover": "",
        "form_cover": "idempotent",
        "settings_op": "",
        **RAW,
    }


def test_the_arguments(shelf: Any) -> None:
    listed = str(inspect.signature(shelf.books_list)).replace("typing.", "")
    assert listed == (
        "(self, shelf_id: str, from_: str, x_reader: str, page: int | None = None, "
        "per_page: int | None = None, genre: list[str] | None = None, "
        "ids: list[int] | None = None, words: list[str] | None = None, "
        "tags: list[str] | None = None, where: dict[str, Any] | None = None, "
        "filter: dict[str, Any] | None = None, body_: str | None = None, "
        "on: bool | None = None, shelf_id_query: int | str | None = None, "
        "x_trace: str | None = None) -> Any"
    )
    signatures = {
        name: str(inspect.signature(getattr(shelf, name))).replace("typing.", "")
        for name in ("add_book", "replace_book", "change_book", "upload_cover", "form_cover")
    }
    assert signatures == {
        "add_book": "(self, shelf_id: str, body: dict[str, Any], page: str | None = None) -> Any",
        "replace_book": "(self, id: int, body: list[str] | None = None) -> Any",
        "change_book": "(self, id: int) -> Any",
        "upload_cover": "(self, id: int, size: str, body: bytes | str) -> Any",
        "form_cover": "(self, id: int, size: str, body: dict[str, Any]) -> Any",
    }


def test_the_docs(shelf: Any) -> None:
    assert inspect.getdoc(shelf) == (
        "Shelf API, version 2026-01-02.\n\n"
        "9 operations, by tag, and a raw call for each method:\n\n"
        "- books: books_list, add_book, replace_book, change_book, delete_book, book_exists\n"
        "- covers: upload_cover, form_cover\n"
        "- other: settings_op"
    )
    get = "`GET /shelves/{shelfId}/books`"
    assert inspect.getdoc(shelf.books_list) == f"List the books of a shelf.\n\n{get}"
    assert (inspect.getdoc(shelf.add_book) or "").startswith("Add a book.\n")
    assert (inspect.getdoc(shelf.change_book) or "").startswith("Change a book. Deprecated.\n")
    assert (inspect.getdoc(shelf.delete_book) or "").startswith("Delete book.\n")


def test_the_generated_operations_send_what_the_description_says(
    tmp_path: Path, shelf: Any
) -> None:
    assert shelf.server == "https://eu.shelf.example/v1"

    class ShelfApi(shelf, OpenApiDriver):  # type: ignore[misc]
        pass

    with service(lambda asked: Reply()) as api:
        driver: Any = driver_for_test(
            ShelfApi,
            root=tmp_path,
            settings={"base_url": api.url},
            environ={"SKEIN_DRIVERS__SHELF__TOKEN": "t"},
        )
        driver.books_list(
            "s 1",
            "2026-01-01",
            "me",
            genre=["crime", "poetry"],
            ids=[1, 2],
            words=["a", "b"],
            tags=["c", "d"],
            where={"year": 1999},
            filter={"x": 1},
            body_="b",
            on=True,
            shelf_id_query=7,
        )
        driver.upload_cover(3, "small", b"PNG")
        driver.form_cover(3, "small", {"file": b"PNG"})
    listed, cover, form = api.asked
    assert listed.path == "/shelves/s%201/books"
    assert listed.headers["x-reader"] == "me"
    assert listed.query == [
        ("from", "2026-01-01"),
        ("genre[]", "crime"),
        ("genre[]", "poetry"),
        ("ids", "1,2"),
        ("words", "a b"),
        ("tags", "c|d"),
        ("where[year]", "1999"),
        ("filter", '{"x": 1}'),
        ("body", "b"),
        ("on", "true"),
        ("shelfId", "7"),
    ]
    assert (cover.path, cover.headers["content-type"]) == ("/covers/3/small", "image/png")
    assert form.headers["content-type"].startswith("multipart/form-data")
    assert shelf.operations["upload_cover"]["server"] == "https://covers.shelf.example"


def test_missing_and_clashing_ids(tmp_path: Path) -> None:
    clash = load(generate(CLASH, tmp_path, name="clash")).Clash
    assert list(flags(clash)) == [
        "get_a_by_id",  # get-thing and getThing are one name: both take method and path
        "list_op",
        "get_b",
        "put_b",
        "import_op",
        "api_get_op",
        "delete_b",
        "put_b_2",
        "op_9lives",
        *RAW,
    ]
    arguments = str(inspect.signature(clash.get_a_by_id)).replace("typing.", "")
    assert arguments == "(self, id: int, class_: str | None = None) -> Any"


def test_a_choice_of_operations_does_not_change_their_names(tmp_path: Path) -> None:
    path = generate(CLASH, tmp_path, "--only", "getThing", name="clash")
    assert "get_b" in flags(load(path).Clash)
    assert "get_a_by_id" not in flags(load(path).Clash)


def test_the_choice_is_stored_and_used_again(tmp_path: Path) -> None:
    path = generate(SHELF, tmp_path, "--only", "books", "--skip", "*Book")
    chosen = [name for name in flags(load(path).Shelf) if name not in RAW]
    assert chosen == ["books_list", "book_exists"]
    first = path.read_bytes()
    stored = (tmp_path / "vendor" / "VERSION").read_text()
    assert "only: books\n" in stored and "skip: *Book\n" in stored
    generate(tmp_path / "vendor" / "shelf.yaml", tmp_path)
    assert path.read_bytes() == first
    generate(SHELF, tmp_path, "--only", "*")
    assert "covers" in path.read_text()


def test_the_same_input_gives_the_same_bytes(tmp_path: Path) -> None:
    def files(package: Path) -> dict[str, bytes]:
        found = (p for p in package.rglob("*") if p.is_file())
        return {str(p.relative_to(package)): p.read_bytes() for p in found}

    more = ("--url", "https://shelf.example/openapi.yaml", "--fetched", "2026-12-23")
    for name in ("one", "two"):
        generate(SHELF, tmp_path / name, *more)
    one = files(tmp_path / "one")
    assert one == files(tmp_path / "two")
    assert set(one) == {
        "src/skein_drivers_shelf/generated.py",
        "fixtures/shelf.yaml",
        "vendor/shelf.yaml",
        "vendor/VERSION",
    }
    generate(tmp_path / "one" / "vendor" / "shelf.yaml", tmp_path / "one")  # keeps url and date
    assert files(tmp_path / "one") == one
    assert (tmp_path / "one" / "vendor" / "VERSION").read_text() == (
        "file: shelf.yaml\n"
        "sha256: " + hashlib.sha256(SHELF.read_bytes()).hexdigest() + "\n"
        "title: Shelf API\n"
        "version: 2026-01-02\n"
        "url: https://shelf.example/openapi.yaml\n"
        "fetched: 2026-12-23\n"
        "driver: shelf\n"
        "class: Shelf\n"
    )


def test_another_description_needs_its_own_url_and_date(tmp_path: Path) -> None:
    generate(SHELF, tmp_path, "--url", "https://a.example", "--fetched", "2026-12-23")
    changed = tmp_path / "shelf.yaml"
    changed.write_text(SHELF.read_text().replace("Shelf API", "Shelf 2"))
    generate(changed, tmp_path)
    assert "url: not given\nfetched: not given\n" in (tmp_path / "vendor" / "VERSION").read_text()


def test_the_fake_script_has_every_capability(tmp_path: Path, shelf: type[Driver]) -> None:
    script = yaml.safe_load((tmp_path / "fixtures" / "shelf.yaml").read_text())
    assert set(script["answers"]) == set(flags(shelf))
    assert script["answers"]["books_list"] == []
    assert script["answers"]["add_book"] == {}
    assert script["answers"]["delete_book"] is None


def test_a_generated_package_passes_skein_lint(tmp_path: Path) -> None:
    generate(SHELF, tmp_path)
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "skein-drivers-shelf"\nversion = "0.1.0"\n'
        'dependencies = ["skein-core>=0.9,<2"]\n'
        '[project.entry-points."skein.drivers"]\n'
        'shelf = "skein_drivers_shelf.generated:Shelf"\n'
    )
    (tmp_path / "README.md").write_text("[driver-shelf](../../wiki/driver-shelf.md)\n")
    source = tmp_path / "src" / "skein_drivers_shelf"
    (source / "__init__.py").write_text(
        "from skein_drivers_shelf.driver import ShelfApi\n\n"
        'SKEIN_INTERFACE = 1\n__version__ = "0.1.0"\n\n__all__ = ["ShelfApi"]\n'
    )
    (source / "driver.py").write_text(
        "from skein_drivers_openapi import OpenApiDriver\n"
        "from skein_drivers_shelf.generated import Shelf\n\n\n"
        "class ShelfApi(Shelf, OpenApiDriver):\n    pass\n"
    )
    bin_folder = Path(sys.executable).parent
    checks = (
        [bin_folder / "skein", "lint", tmp_path],
        [bin_folder / "ruff", "format", "--isolated", "--line-length", "100", "--check", source],
    )
    for command in checks:
        done = subprocess.run(list(map(str, command)), capture_output=True, text=True)
        assert done.returncode == 0, done.stdout + done.stderr


def test_text_of_the_description_never_becomes_code(tmp_path: Path) -> None:
    evil = '"""\nimport os; os.abort()\n"""\\'
    description = {
        "openapi": "3.0.0",
        "info": {"title": evil, "version": evil},
        "servers": [{"url": f"https://x.example/{evil}"}],
        "paths": {
            f'/a"{evil}/{{b"{evil}}}': {
                "get": {
                    "operationId": evil,
                    "tags": [evil],
                    "summary": evil + "\u202e\x00",
                    "parameters": [{"name": f'c"{evil}', "in": "query", "schema": {}}],
                }
            }
        },
    }
    source = tmp_path / "evil.json"
    source.write_text(json.dumps(description))
    path = generate(source, tmp_path / "package", name="evil")
    tree = ast.parse(path.read_text())
    imports = [n for n in ast.walk(tree) if isinstance(n, ast.Import | ast.ImportFrom)]
    assert [n.module for n in imports if isinstance(n, ast.ImportFrom)] == ["typing", "skein"]
    assert len(imports) == 2
    assert "\u202e" not in path.read_text()
    load(path)
    lines = (tmp_path / "package" / "vendor" / "VERSION").read_text().splitlines()
    assert len(lines) == 8


@pytest.mark.parametrize(
    ("description", "message"),
    [
        ({"swagger": "1.2"}, "OpenAPI 3.0, 3.1 or 3.2"),
        ({"openapi": "4.0.0", "paths": {}}, "OpenAPI 3.0, 3.1 or 3.2"),
        ([], "OpenAPI 3.0, 3.1 or 3.2"),
        ({"openapi": "3.0.0", "paths": {}}, "no operation"),
        ({"openapi": "3.0.0", "paths": {"/a": {"$ref": "other.yaml#/a"}}}, "other.yaml#/a"),
        ({"openapi": "3.0.0", "paths": {"/a": {"$ref": "#/nowhere"}}}, "#/nowhere"),
        ({"openapi": "3.0.0", "paths": {"/a": {"$ref": "#/paths/~1a"}}}, "refers to itself"),
    ],
)
def test_a_description_that_cannot_be_used(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], description: Any, message: str
) -> None:
    source = tmp_path / "x.json"
    source.write_text(json.dumps(description))
    assert main([str(source), "--package", str(tmp_path / "p"), "--name", "x"]) == 1
    assert message in capsys.readouterr().err
    assert not (tmp_path / "p").exists()


@pytest.mark.parametrize(
    "more", [["--name", "Bad-Name"], ["--name", "x", "--class", "a b"], ["--name", "driver"]]
)
def test_a_name_that_cannot_be_used(tmp_path: Path, more: list[str]) -> None:
    assert main([str(SHELF), "--package", str(tmp_path / "p"), *more]) == 1
    assert not (tmp_path / "p").exists()


# ---- what it says --------------------------------------------------------------------------

ESCAPE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


class Terminal(io.StringIO):
    def isatty(self) -> bool:
        return True


def watch(monkeypatch: pytest.MonkeyPatch) -> tuple[Terminal, Terminal]:
    """The output and the error stream, seen by a person. Not a fixture: pytest sets its own
    streams between a fixture and its test."""
    for name in ("NO_COLOR", "FORCE_COLOR", "CI"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("TERM", "xterm")
    monkeypatch.setenv("COLUMNS", "80")
    out, err = Terminal(), Terminal()
    monkeypatch.setattr(sys, "stdout", out)
    monkeypatch.setattr(sys, "stderr", err)
    return out, err


def test_a_program_reads_one_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    assert main([str(CLASH), "--package", "clash", "--name", "clash"]) == 0
    said = capsys.readouterr()
    assert re.fullmatch(r"clash: \d+ operations\n", said.out)
    assert said.err == ""


def test_a_person_sees_the_state_first(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    terminal = watch(monkeypatch)
    assert main([str(CLASH), "--package", "clash", "--name", "clash"]) == 0
    out, err = (stream.getvalue() for stream in terminal)
    assert re.fullmatch(r"ok +clash: \d+ operations\n", ESCAPE.sub("", out))
    assert out != ESCAPE.sub("", out)  # the word has its colour
    assert err == ""


def test_a_failure_has_three_lines_on_the_error_stream(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    Path("empty.json").write_text(json.dumps({"openapi": "3.0.0", "paths": {}}))
    assert main(["empty.json", "--package", "p", "--name", "x"]) == 1
    said = capsys.readouterr()
    first, *rest = said.err.splitlines()
    assert first == "empty.json: there is no operation to write"  # as in every version
    assert len(rest) == 2 and "Nothing was written" in rest[0]
    assert said.out == ""


def test_a_file_that_is_not_there(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    assert main(["gone.yaml", "--package", "p", "--name", "x"]) == 1
    first, *rest = capsys.readouterr().err.splitlines()
    assert first.startswith("gone.yaml: ") and "No such file" in first
    assert len(rest) == 2


def test_a_person_sees_that_it_failed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    terminal = watch(monkeypatch)
    Path("empty.json").write_text(json.dumps({"openapi": "3.0.0", "paths": {}}))
    assert main(["empty.json", "--package", "p", "--name", "x"]) == 1
    out, err = (ESCAPE.sub("", stream.getvalue()) for stream in terminal)
    assert re.match(r"failed +empty\.json +there is no operation to write\n", err)
    assert out == ""


def test_a_mistake_in_the_arguments_is_a_failure_too(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as stopped:
        main(["x.yaml", "--name", "x"])
    assert stopped.value.code == 2
    first, *rest = capsys.readouterr().err.splitlines()
    assert first == (
        "python -m skein_drivers_openapi.generate: error: "
        "the following arguments are required: --package"
    )
    assert len(rest) == 2 and rest[1].endswith("python -m skein_drivers_openapi.generate --help")


def test_the_help_has_no_escape_code_of_its_own(monkeypatch: pytest.MonkeyPatch) -> None:
    terminal = watch(monkeypatch)
    with pytest.raises(SystemExit) as stopped:
        main(["--help"])
    assert stopped.value.code == 0
    assert "--package" in terminal[0].getvalue()
    assert not ESCAPE.search(terminal[0].getvalue())


def test_the_class_can_have_a_name_of_its_own(tmp_path: Path) -> None:
    path = generate(SHELF, tmp_path, "--class", "BookShelf")
    assert load(path).BookShelf.contract().name.endswith(":BookShelf")
    assert (tmp_path / "fixtures" / "bookshelf.yaml").is_file()
    generate(SHELF, tmp_path)  # the stored one is used again
    assert "class BookShelf(Driver)" in path.read_text()


# ---- a service whose ids are only its paths (GitLab) --------------------------------------

ROUTES = {
    "openapi": "3.0.0",
    "paths": {
        "/api/v4/projects": {"get": {"operationId": "getApiV4Projects"}},
        "/api/v4/projects/{id}": {
            "get": {"operationId": "getApiV4ProjectsId"},
            "put": {"operationId": "putApiV4ProjectsId"},
        },
        "/api/v4/projects/{id}/merge_requests/{iid}/notes": {"get": {}, "post": {}},
        "/api/v4/projects/{id}/merge_requests/{iid}/notes/{note_id}": {"get": {}},
        "/api/v4/todos/mark_as_done": {"post": {}},
        "/api/v4/todos/{id}/mark_as_done": {"post": {}},
        "/api/v4/groups/{id}/(-/)epics": {"get": {}},
        "/api/v4/groups/{id}/-/boards": {"get": {}},
        "/api/v4/groups/{id}/labels": {"get": {}},
        "/api/v4/groups/{id}/-/labels": {"get": {}},
        "/api/v4/packages/find()": {"get": {}},
        "/import": {"get": {}},
    },
}


def test_names_from_the_paths(tmp_path: Path) -> None:
    source = tmp_path / "routes.json"
    source.write_text(json.dumps(ROUTES))
    path = generate(source, tmp_path, "--names", "path", name="routes")
    routes = load(path).Routes
    assert [name for name in flags(routes) if name not in RAW] == [
        "get_projects",
        "get_projects_by_id",
        "put_projects_by_id",
        "get_projects_merge_requests_notes",
        "post_projects_merge_requests_notes",
        "get_projects_merge_requests_notes_by_note_id",
        "post_todos_mark_as_done",  # both would have this name: each takes its whole path
        "post_todos_by_id_mark_as_done",
        "get_groups_epics",
        "get_groups_boards",
        "get_groups_by_id_labels",
        "get_groups_by_id_dash_labels",
        "get_packages_find",
        "get_import",
    ]
    assert "names: path\n" in (tmp_path / "vendor" / "VERSION").read_text()
    first = path.read_bytes()
    assert generate(source, tmp_path, name="routes").read_bytes() == first


def test_a_part_of_a_path_that_may_be_left_out_is_left_out(tmp_path: Path) -> None:
    source = tmp_path / "routes.json"
    source.write_text(json.dumps(ROUTES))
    routes = load(generate(source, tmp_path, "--names", "path", name="routes")).Routes
    assert routes.operations["get_groups_epics"]["path"] == "/api/v4/groups/{id}/epics"
    assert routes.operations["get_packages_find"]["path"] == "/api/v4/packages/find()"

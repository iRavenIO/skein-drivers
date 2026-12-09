# Stage 6 · The `search` driver

Result: `skein_drivers_search` with the `Search` contract, `Passage` and `LocalSearch` (BM25, no dependency), tested without network. Version 0.1.0 at the end of Stage 7.

Read first: [docs/search.md](../docs/search.md) completely, `../Core/docs/08-drivers.md`, `../Core/docs/17-settings-and-services.md`, `../Core/docs/20-language-0.2.1.md · The engine writes no data`.

---

### T6.1 · The contract and the fake

Build:
- `packages/search`, created with `uv run python scripts/new.py driver search`; dependencies as in docs/layout.md.
- `contract.py`: `Passage` and `Search` exactly as in docs/search.md.
- `fixtures/search.yaml`: answers for `build` and `query`.
- `__init__.py` exports `Search`, `Passage`, keeps `SKEIN_INTERFACE = 0`. The template's `echo` is replaced.
- The entry point `search = "skein_drivers_search.contract:Search"` in `skein.drivers`.

Details:
- `query` returns `list[Passage]`. If the core's `contract_suite` cannot check a list of a dataclass, record it in `docs/DECISIONS.md` and test the return type separately; do not weaken the suite in the core.

Tests: capabilities and flags (`build` idempotent, `query` read-only); a step that declares only `search` is safe (plan a one-line feature); the fake builds `Passage` objects from the script; `contract_suite` for the fake.

Done when:
```console
uv run pytest packages/search -q
uv run skein lint packages/search
make check
```

---

### T6.2 · Passages

Read: [docs/search.md · Passages](../docs/search.md#passages).

Build: `passages.py`: `split(text, passage_chars) -> list[tuple[int, int, str]]` (start, stop, the passage's text with its heading), working on a string, no files.

Details:
- Offsets are character offsets in the original text, so `text[start:stop]` is the passage without its added heading: test it for every passage of every sample.
- A paragraph is never split when it fits; only a paragraph longer than `passage_chars` is cut.
- Windows line endings (`\r\n`) count as one line break.

Tests: blank-line paragraphs; headings at every level, and a heading followed directly by text; a paragraph longer than the limit cut at a sentence end, and one with no sentence end cut at the limit; an empty document (no passages); a document of one short line; `text[start:stop]` for every passage.

Done when:
```console
uv run pytest packages/search -q -k passage
make check
```

---

### T6.3 · `LocalSearch`

Read: [docs/search.md · Index](../docs/search.md#index), [Query](../docs/search.md#query), [Settings](../docs/search.md#settings), [Errors](../docs/search.md#errors), [Log and metrics](../docs/search.md#log-and-metrics).

Build:
- `bm25.py`: writing `passages.jsonl` and `terms.json`; loading them; `score(terms, passage)`.
- `local.py`: `LocalSearch(Search)` with `Config(Settings)`: `passage_chars`, `extensions`, `encoding`. `build` writes the index atomically (a temporary folder in `out_dir`, then a rename); `query` keeps the loaded index per path in the object.

Details:
- Relative document paths are relative to `self.project_root`; `Passage.source` is the path as given to `build`.
- `build` reads the documents in the order given, so the same list gives byte-for-byte the same index: test it.
- Memory of `build` grows with the number of distinct terms, not with the size of the documents: stream each document's passages to `passages.jsonl` as they are made.

Tests: a corpus of ten small Markdown files in `tmp_path`, where the expected best passage for five queries is known; ties broken by source then start; a score of 0 is not returned; `k` larger than the passages; each error row; settings from YAML through `driver_for_test`; a warning when the settings differ from those of the index; log records carry no text of documents or queries; metrics; `contract_suite` for `LocalSearch`.

Done when:
```console
uv run pytest packages/search -q
uv run skein lint packages/search
make check
```

---

### T6.4 · A feature that uses it, docs

Build:
- `packages/search/tests/project/`: a project with `docs/` (the ten Markdown files of T6.3), a step that builds the index (`GIVEN the documents {docs:files}`) and a step that queries it (`GIVEN the {k:int} passages about {text} from {index:file}`), both in `steps/`, and a feature in the language of core 0.2.1 that builds the index at the root and runs an outline `PER [question] IN {input.questions}` over a CSV of five questions, each pass returning the source of its best passage.
- A test through `run_feature`: the five sources are the expected ones; the index is built once (one `build` call in the run log); a second run of the feature with the result cache on (core docs/20 · The result cache, the step declares `cache=True`) does not call `build` or `query` again.
- `packages/search/README.md`, `wiki/` regenerated.

Done when:
```console
uv run pytest packages/search -q
uv run skein docs packages/* --out wiki/ --check
make check
```

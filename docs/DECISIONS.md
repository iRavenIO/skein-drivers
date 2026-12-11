# Decisions

Decisions made while building. One row per decision.

| Question | Decision | Task |
|---|---|---|
| How do the repositories name each other? | The workspace folder holds `Core/`, `Drivers/` and `Steps/`. Sibling paths, `[tool.uv.sources]` and the CI checkout folders use `../Core`, `../Drivers`, `../Steps`. The GitHub names (`iRavenIO/Skein`, `iRavenIO/skein-drivers`, `iRavenIO/skein-steps`) do not change. | workspace |
| Which core does this repository build on? | The core's version 0.2.1 (its Stage 13): the language of its docs/20, rules and the result cache on steps, and `skein.rows`. Every package depends on `skein>=0.2.1,<1`. | plan 0.2.1 |
| What do `files.index` and `files.slice` add, now that the core indexes list files for outlines? | What the core's reader does not do: JSON arrays inside a document (`at`), JSON too large to load (streamed with `ijson`), and slices of many rows for one step. Both use the core's offsets format, so a `Rows` from either is read by either; a test proves it. | plan 0.2.1 |
| Why a `search` driver, and why BM25? | Grounding a model's answer in documents needs passages, and passages need a search. BM25 needs no model and no dependency, gives the same result every time, and fits corpora of a few hundred megabytes. Embeddings need a model, and a driver never calls another driver, so they will be a class of their own with its own provider client. | plan 0.2.1 |

## Decisions made during implementation

| Question | Decision | Task |
|---|---|---|
| How does the template type `self.config`? | The core types `Driver.config` as `Settings \| None`, so `self.config.prefix` fails `mypy --strict`. Each implementation declares `config: Config` next to its nested `Config` class (a narrowing annotation, no value) and drops the `is not None` check. The template and `scripts/new.py` output carry it. | T1.1 |
| Which Python does the workspace use? | 3.12, pinned in `.python-version` like the core. Without it `uv` picked a 3.15 interpreter. | T1.1 |
| How do the template's tests import it, since it is not a workspace member? | `pythonpath = ["templates/driver/src"]` in the pytest options of the root. | T1.1 |
| The template asked for `skein>=0.2,<1`; docs/layout.md says `skein>=0.2.1,<1`. | The docs decide: the template says `skein>=0.2.1,<1`. | T1.1 |
| `scripts/new.py` writes `from pkg import Model, LocalModel`, which `ruff` (rule `I`) rejects for names that sort the other way round. | The two generated packages were fixed with `ruff check --fix`. The generator is left as it is. | T1.1 |
| What does `scripts/new.py` call the fixture of a name with an underscore (`slack_bot`)? | `fixtures/slackbot.yaml`: the contract class name in lower case, as core docs/18 (`L023`) says. It wrote `slack_bot.yaml`, which `skein lint` rejects; the test of T1.2 found it. | T1.2 |
| Which core does CI check out? | `iRavenIO/Skein` at `ref: v0.2.1`, because version 0.2.1 is on that branch until its pull request is merged. After the merge, remove the `ref` line. | T1.2 |
| Where is the new CI workflow? | In `.github/ci.next.yml`, not in `.github/workflows/ci.yml`. The GitHub login used for this work has no `workflow` scope, so GitHub refuses a push that changes a workflow file. To install it: `mv .github/ci.next.yml .github/workflows/ci.yml`, commit and push with a login that has the scope. Until then the old workflow runs, and it does not know the core's branch `v0.2.1`. | T1.2 |
| How does the `writer` capability pass `contract_suite` and `L024` on a fake? | `RowWriter` is a dataclass (`count: int = 0`). The core's `fake()` builds a dataclass return type from a mapping, so the fixture says `writer: {count: 0}` and nothing is skipped. | T2.1 |
| How is `list` typed in `Files`, a method that hides the builtin? | `-> builtins.list[str]` with `from __future__ import annotations`; `get_type_hints` still gives `list[str]`. | T2.1 |
| What does `LocalFiles` hold before T2.3? | `Config` and stub capabilities that raise `NotImplementedError`: `skein lint` requires every capability to be overridden (`L021`). | T2.1 |
| `ijson` warns that text streams are deprecated. How does `encoding` apply to JSON items? | `iter_json_items` takes a binary stream and an encoding. UTF-8 goes to `ijson` as it is; another encoding is decoded and re-encoded as UTF-8 by a small reader. Every other format takes a text stream. | T2.2 |
| How does `iter_json_items` know that there is no array at `at`? | `ijson.items` yields nothing for an object at the top, which looks like an empty array. When `at` is `item` or ends in `.item`, a first pass stops at the `start_array` of the prefix before it; no array is a `FormatError`. The stream must be seekable (an open file is). Floats come as `float` (`use_float=True`), not `Decimal`. | T2.2 |
| What does a CSV row with more cells than the header do? | It is a `FormatError` naming the line. A shorter row is padded with empty cells, and blank lines are skipped. | T2.2 |
| How does the streaming CSV/TSV writer get its columns "in the order they first appear"? | The columns are only known at the end, so `ItemWriter` spools the items as JSON lines in a temporary file and writes the CSV in `finish`. Memory stays flat. | T2.2 |
| What is the layout of JSON written by `write` and by the JSON writer? | `write`: `json.dumps(data, ensure_ascii=False, indent=2)` and a newline. The item writer: `[`, one item per line separated by commas, `]`. | T2.2 |
| The core's `contract_suite` calls `write(path="text", data=None, format="text")` on `LocalFiles`. What happens? | `None` is not text, so `write` refuses it (`DriverError`, `retryable=False`): `test_write` of the suite is skipped for `LocalFiles` with that reason, and `write` is tested on its own (`test_write_*`). The suite is not changed in the core. `writer` and `rows` pass the suite. | T2.3 |
| What does `exists` say for a folder? | `False`: it asks whether a file is there (`Path.is_file`). | T2.3 |
| What does `list` do with a pattern outside the root, or with `..`? | An absolute pattern is globbed from its anchor, and its results are relative to the root when inside it, absolute otherwise. A pattern `pathlib` refuses is `DriverError(retryable=False)`. No path restriction (docs/files.md · Paths). | T2.3 |
| When does `rows` report a missing or broken file? | At the first `next`, not at the call: the generator opens the file when iteration starts. Bad `start` or `limit` and an unknown format are reported at the call. | T2.3 |
| What are the log records of a `rows` generator? | `op="rows"` at the call and `op="rows.end"` with `rows` (the count yielded) when the generator ends, is closed or is collected. | T2.3 |
| What does the log record of `write` say? | `op="write"`, `path`, `format`, `rows` (the length of a list, else 0) and `bytes` of the new file. `writer` logs `op="writer"` when made and `op="write"` with the totals when closed. | T2.3 |
| Why does the feature test set `services.log.level` to `debug`? | The driver logs at `debug` (docs/files.md · Log and metrics), and the run log's default level is `info`, so the records are written only at `debug`. | T2.4 |
| Can `contract_suite` test `index`, `slice` and `read_range` on `LocalFiles`? | No: it calls them with `{}` for `rows` and `chunk` and the text `"text"` for `out_dir`, which is not the fields of a `Rows` or a `Chunk`. Their tests in the suite class are skipped with that reason, and each capability has its own tests (T3.3, T3.4). The fake passes all nine. The suite is not changed in the core. | T3.1 |
| Does the core expose a clone helper to use? | No: its clone code is private to its run store (`_ficlone`, `_clonefile` in `skein.storage.store`). `clone.py` has its own, with the same two system calls. | T3.2 |

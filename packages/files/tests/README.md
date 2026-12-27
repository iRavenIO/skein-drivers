# `packages/files/tests`

The tests of [`skein-drivers-files`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | The `local_files` fixture |
| [test_contract.py](test_contract.py) | The contract, the fake, `batched` |
| [test_local.py](test_local.py) | `LocalFiles` |
| [test_formats.py](test_formats.py) | The formats, on open streams |
| [test_csv_multiline.py](test_csv_multiline.py) | CSV and TSV fields with line breaks |
| [test_clone.py](test_clone.py) | Cloning a file |
| [test_index.py](test_index.py) | `index`, including a slow test on 2.4 GB |
| [test_slice.py](test_slice.py) | `slice` and `read_range` |
| [test_feature.py](test_feature.py) | A flow that streams CSV into JSONL |
| [test_large_feature.py](test_large_feature.py) | Flows over large sources |
| `project/` | The Skein project that the flow tests run |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.

## Test

```console
uv run pytest packages/files -q
uv run pytest packages/files -q -k contract     # one file or test
```

The slow test takes minutes and is off by default:

```console
uv run pytest packages/files/tests/test_index.py -m slow -s
```

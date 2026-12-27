# `packages/openapi/tests`

The tests of [`skein-drivers-openapi`](../README.md).

## Contents

| File | What it is |
|---|---|
| [pets.py](pets.py) | A small driver in the shape the generator writes, and a server on this machine |
| [failures.py](failures.py) | The ways in which a request can fail, and which of them say that nothing was sent |
| [projects.py](projects.py) | A project with one flow, to see what a run keeps of a driver |
| [test_runtime.py](test_runtime.py) | Requests, auth, errors, pages, flags and records |
| [test_logs.py](test_logs.py) | What the log of the HTTP libraries says |
| [test_generate.py](test_generate.py) | What the generator writes, names, choices, and that the output passes `skein lint` |
| [test_graphql.py](test_graphql.py) | GraphQL beside the operations of a driver |
| [test_scripted.py](test_scripted.py) | The fake, and the helper with the contract suite |
| [test_versions.py](test_versions.py) | Swagger 2.0 and OpenAPI 3.2 give the same contract |
| [test_several.py](test_several.py) | Several descriptions, a fixed query parameter, page headers |
| [test_header.py](test_header.py) | `--header` |
| [test_prefix.py](test_prefix.py) | `--prefix` |
| [test_unsafe.py](test_unsafe.py) | `--unsafe` |
| [test_login.py](test_login.py) | Short-lived tokens |
| [test_connection.py](test_connection.py) | Certificates and Unix sockets |
| [test_download.py](test_download.py) | Files that are downloaded |
| [test_api_download.py](test_api_download.py) | `api_download` |
| `recorded/` | Answers for the fake of `pets.py` |
| `descriptions/` | The descriptions that the generator tests read |
| [conftest.py](conftest.py) | Lets the tests import `failures`, `pets` and `projects` |

## Rules here

- No network: the server listens on 127.0.0.1.
- No real token.

## Test

```console
uv run pytest packages/openapi -q
```

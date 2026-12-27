# `skein_drivers_openapi`

The importable code of [`skein-drivers-openapi`](../../README.md): the generator, and what the generated drivers share.

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a driver package uses |
| [driver.py](driver.py) | `OpenApiDriver`, its settings, and the request |
| [methods.py](methods.py) | `Generated`: a method for each capability, and the flags |
| [values.py](values.py) | Arguments as path, query and header |
| [paging.py](paging.py) | `LinkPaging`, `CursorPaging`, `OffsetPaging`, `PagePaging` |
| [errors.py](errors.py) | The kind of each status, the wait the service asks for, and what it says |
| [graphql.py](graphql.py) | Sends a GraphQL document, and the errors of its answer; also for the driver `graphql` |
| [document.py](document.py) | Which operations a GraphQL document holds, and what a call refuses |
| [generate.py](generate.py) | The generator: the command, and the files it writes |
| [description.py](description.py) | Reads a description into a list of operations |
| [names.py](names.py) | The names of capabilities and arguments |
| [scripted.py](scripted.py) | `ScriptedOpenApi`: the fake, from recorded answers |
| [testing.py](testing.py) | `openapi_contract`: the tests every generated driver has |
| `py.typed` | Says that the package ships type hints |

## Rules here

- One request for each try. The core tries again, never this code.
- The flag of a capability follows from its HTTP method, without exception. GraphQL has only `POST`, so there the document decides: `graphql_read` refuses a mutation.
- The token goes to the host of `base_url`, or to the server the description names for an operation. Never anywhere else.
- Every error names its kind.
- The same description gives the same bytes. No text of it becomes code.

## Test

```console
uv run pytest packages/openapi -q
```

See [docs/openapi.md](../../../../docs/openapi.md).

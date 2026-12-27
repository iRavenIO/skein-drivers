<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-openapi

This package makes a driver for Skein from the OpenAPI description of a service, and holds what such drivers share.

```yaml
openapi: 3.0.3
info: {title: Bookshop, version: "1"}
servers: [{url: https://books.example.com}]
paths:
  /books/{id}:
    get:
      operationId: getBook
      summary: Read a book
      parameters: [{name: id, in: path, required: true, schema: {type: integer}}]
      responses: {"200": {description: The book}}
    delete:
      operationId: deleteBook
      summary: Delete a book
      parameters: [{name: id, in: path, required: true, schema: {type: integer}}]
      responses: {"204": {description: Deleted}}
```

```text
$ python -m skein_drivers_openapi.generate bookshop.yaml --package bookshop --name bookshop
ok       bookshop: 2 operations
```

## What it wrote

The generator writes the contract of the driver, `bookshop/src/skein_drivers_bookshop/generated.py`. The two operations become the capabilities `get_book` and `delete_book`. `get_book` only reads, so the core may repeat it. Six raw calls, such as `api_get`, reach what a description lacks.

The driver itself is a few lines:

```python
from skein_drivers_bookshop.generated import Bookshop
from skein_drivers_openapi import OpenApiDriver


class BookshopApi(Bookshop, OpenApiDriver):
    """Calls the service."""
```

## Install

A project does not install this package itself: it installs a driver that is made with it, [`github`](../github/README.md), [`gitlab`](../gitlab/README.md) or [`jira`](../jira/README.md), which brings it along. To make a driver of your own:

```console
uv add "skein-drivers-openapi[generate] @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/openapi"
```

Only the generator needs the extra `generate`. The package needs the core at 0.10.0 or newer, because the generator writes through `skein.look`.

## Settings

The package itself has none. The drivers that are made with it share theirs, such as `base_url`, `auth` and the secret `token`: [the table](../../docs/openapi.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_openapi/](src/skein_drivers_openapi/README.md) | the code |
| [tests/](tests/README.md) | the tests, against a server on this machine |

It needs the core (`skein`) 0.10.0 or newer, `httpx2` and `PyYAML`, and `ruff` for the generator. It imports no other driver package.

`library = true` under `[tool.skein]` in `pyproject.toml` tells `skein lint` that this package registers no driver.

## Test it

```console
uv run pytest packages/openapi -q
```

## Not finished

- A capability has the flag of its HTTP method. Where a service gives the method another meaning, somebody has to name it with [`--unsafe`](../../docs/openapi.md#flags).

## Documents

[docs/openapi.md](../../docs/openapi.md) explains the generator and the runtime in full. The package registers no driver, so it has no page in the [wiki](../../wiki/Home.md).

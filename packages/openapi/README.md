<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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

A project does not install this package itself: it installs a driver that is made with it, [`github`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/github/README.md), [`gitlab`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitlab/README.md) or [`jira`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jira/README.md), which brings it along. To make a driver of your own:

```console
uv add "skein-drivers-openapi[generate]"
```

Only the generator needs the extra `generate`. The package needs the core at 0.10.0 or newer, because the generator writes through `skein.look`.

## Settings

The package itself has none. The drivers that are made with it share theirs, such as `base_url`, `auth` and the secret `token`: [the table](https://github.com/iRavenIO/skein-drivers/blob/main/docs/openapi.md#settings).

## Methods

`OpenApiDriver` is the base class of a generated driver. A generated driver has one capability for each operation, and the raw calls `api_get`, `api_head`, `api_post`, `api_put`, `api_patch`, `api_delete` and `api_download`. A capability of a `GET`, `HEAD` or `OPTIONS` operation is repeatable, unless the generator was told otherwise.

`python -m skein_drivers_openapi.generate` writes the contract. [docs/openapi.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/openapi.md) lists its flags.

## Limits

- The generator reads Swagger 2.0 and OpenAPI 3.0, 3.1 and 3.2. A `$ref` to another file is an error: bundle the description first.
- A raw call sends one request and does not follow pages.
- A request follows at most 5 redirects.

## When it fails

| Message | What to do |
|---|---|
| `it does not say that it is Swagger 2.0, or OpenAPI 3.0, 3.1 or 3.2` | Give the generator a description of one of these versions. |
| `<address> is in another file: bundle the description first` | Bundle the description into one file. |
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |
| `<path> is not a path below base_url` | Start the path of a raw call with `/`, and put the query in `params`. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_openapi/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/openapi/src/skein_drivers_openapi/README.md) | the code |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/openapi/tests/README.md) | the tests, against a server on this machine |

It needs the core (`skein`) 0.10.0 or newer, `httpx2` and `PyYAML`, and `ruff` for the generator. It imports no other driver package.

`library = true` under `[tool.skein]` in `pyproject.toml` tells `skein lint` that this package registers no driver.

## Test it

```console
uv run pytest packages/openapi -q
```

## Not finished

- A capability has the flag of its HTTP method. Where a service gives the method another meaning, name the operation with [`--unsafe`](https://github.com/iRavenIO/skein-drivers/blob/main/docs/openapi.md#flags).

## Documents

[docs/openapi.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/openapi.md) explains the generator and the runtime in full. The package registers no driver, so it has no page in the [wiki](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/Home.md).

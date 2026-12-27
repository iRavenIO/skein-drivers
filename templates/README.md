# templates/

The packages that every new driver starts from.

| Folder | For |
|---|---|
| [driver/](driver/README.md) | a driver written by hand |
| [generated/](generated/README.md) | a driver made from an OpenAPI description; also the example of [docs/openapi.md](../docs/openapi.md) |

[driver/](driver/README.md) is a small driver that works, with a contract, an implementation, a fixture and tests. `scripts/new.py` copies it to `packages/<name>/` and puts the new name in:

```console
uv run python scripts/new.py driver weather
uv run python scripts/new.py driver bookshop --generated templates/generated/vendor/openapi.yaml
```

The second one takes `generated/`, and writes the contract from the description you give.

`make check` tests the templates like packages, so they stay correct. They are no members of the uv workspace and are never published. `tests/` in the root of the repository checks that a copy of each passes too.

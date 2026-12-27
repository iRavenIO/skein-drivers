<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-nexus

The `nexus` driver for Skein searches, stores and removes the components of a Sonatype Nexus Repository.

```skein
FLOW: Find components

  GIVEN the components matching {input.query}
    AS [count]
```

```text
$ skein run flows/find.skein --input query=a --driver nexus=skein_drivers_nexus:ScriptedNexus
flows/find.skein  1 line

ok       line 3  the components matching {input.query}                     0.6 s
         1 components

passed   1 line in 0.6 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055228-2cb7
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.nexus]
use = "skein_drivers_nexus:NexusApi"
```

`steps/components.py` has the step:

```python
from skein import Result, given


@given(
    "the components matching {query}",
    drivers={"nexus": ["list_search"]},
    outputs={"count": int},
)
def find(ctx, query):
    """Count the components that a search finds. It changes nothing."""
    found = ctx.drivers.nexus.list_search(q=query)
    ctx.log.info("%s components", len(found["items"]))
    return Result(0, outputs={"count": len(found["items"])})
```

The command names `ScriptedNexus`, a fake that comes with the package. It has recorded answers and sends nothing. To ask a real server, leave out `--driver` and set the address, the user and the password.

## Install

```console
uv add "skein-drivers-nexus @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/nexus"
```

## Settings

```yaml
# config/drivers/nexus.yaml
base_url: "https://nexus.example.com"
user: "mia"
```

`base_url` and `user` stand in `config/drivers/nexus.yaml`; the password comes from the environment: `SKEIN_DRIVERS__NEXUS__TOKEN`. The other settings have a default: [the table](../../docs/nexus.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_nexus/](src/skein_drivers_nexus/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/nexus -q
```

## Not finished

- It was not tried with a real server.
- It is written by hand, not generated, because the official description states no licence. The administration is reached with the raw calls.

## Documents

[docs/nexus.md](../../docs/nexus.md) explains the driver in full. [driver-nexus](../../wiki/driver-nexus.md) is the generated page of its capabilities and settings.

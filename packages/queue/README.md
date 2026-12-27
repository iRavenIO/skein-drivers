<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-queue

The `queue` contract for Skein sends messages to a queue, takes those that are there, and confirms them.

```skein
FLOW: Read the paid orders

  THEN the messages of {input.queue} are stored
    AS [orders]
```

```text
$ skein run flows/orders.skein --input queue=paid
flows/orders.skein  1 line

ok       line 3  the messages of {input.queue} are stored                  0.8 s
         1 messages are stored

passed   1 line in 0.8 s
         metrics: driver_calls 2
         see it with: skein show 20261225-055257-53c9
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.queue]
contract = "skein_drivers_queue:Queue"
use = "fake:fakes/queue.yaml"
```

`steps/orders.py` has the step. It stores the messages first and confirms them then, so none is lost:

```python
from skein import File, Result, then


@then(
    "the messages of {source} are stored",
    drivers={"queue": ["receive", "ack"]},
    outputs={"file": File, "count": int},
)
def store(ctx, source):
    """Receive, write, then confirm."""
    found = ctx.drivers.queue.receive(source)
    out = ctx.workdir / "orders.txt"
    out.write_text("".join(f"{one.body}\n" for one in found), encoding="utf-8")
    ctx.drivers.queue.ack(source, [one.receipt for one in found])
    ctx.log.info("%d messages are stored", len(found))
    return Result(0, outputs={"file": File(out), "count": len(found)})
```

`fakes/queue.yaml` answers in place of a server:

```yaml
answers:
  receive:
    - {id: m-1, body: order 7, headers: {}, key: null, time: null, redelivered: false, receipt: r-1}
  ack: null
```

This package has no product yet. It has the contract, the scripted fake and the tests that each product must pass. Each product will be a module with an extra of its name.

## Install

```console
uv add "skein-drivers-queue @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/queue"
```

## Settings

There are none yet. A product brings its own.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_queue/](src/skein_drivers_queue/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs only the core (`skein`).

## Test it

```console
uv run pytest packages/queue -q
```

## Not finished

- No product has a module yet. Kafka, RabbitMQ and NATS are planned.
- Nothing was tried with a real server.

## Documents

[docs/queue.md](../../docs/queue.md) describes the contract. [driver-queue](../../wiki/driver-queue.md) is the generated page of its capabilities.

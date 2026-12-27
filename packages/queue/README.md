<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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

## Install

```console
uv add skein-drivers-queue
```

or `pip install skein-drivers-queue`.

## Settings

There are none yet. A product brings its own.

## What each call does

| Call | What it does |
|---|---|
| `send(to, messages)` | Send the messages to a queue or topic that is there. A message is a text, bytes, or a dict with `body` and, if wanted, `headers` and `key`. Gives the ids of the server. |
| `receive(source, limit=, wait=)` | Take at most `limit` messages that are there, and wait up to `wait` seconds for one. Others do not see them for a time. They come again unless `ack` confirms them. |
| `ack(source, receipts)` | Confirm messages by their receipts, so that they do not come again. Do it in the same step as `receive`. When some receipts are old, the others are confirmed, and the error names the old ones in `data.old`. |

## When it fails

| What you see | What to do |
|---|---|
| `invalid_request` from `ack` | A receipt is old, and its message comes again. `data.old` names the old ones |
| A `send` of several messages fails | `data.stored`, `data.not_stored` and `data.unknown` hold the indexes of the messages |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_queue/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/queue/src/skein_drivers_queue/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/queue/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/queue/tests/README.md) | the tests |

It needs only the core (`skein`).

## Test it

```console
uv run pytest packages/queue -q
```

## Not finished

- It was not tried with a real service.
- No product has a module: the package holds the contract, the scripted fake and the tests that a product must pass.

## Documents

[docs/queue.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/queue.md) describes the contract. [driver-queue](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-queue.md) is the generated page of its capabilities.

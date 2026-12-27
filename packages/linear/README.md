<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-linear

The `linear` driver for Skein reads, opens and changes the issues of Linear, and comments on them.

```skein
FLOW: Comment on an issue

  THEN Build 42 passed. is posted as a comment on the issue {input.issue}
    AS [comment]
```

```text
$ skein run flows/comment.skein --input issue=ENG-123 --driver linear=skein_drivers_linear:ScriptedLinear
flows/comment.skein  1 line

ok       line 3  Build 42 passed. is posted as a comment on the            0.8 s
                 issue {input.issue}
         the comment is at https://linear.app/acme/issue/ENG-123#comment-c1

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055116-1e43
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.linear]
use = "skein_drivers_linear:LinearApi"
```

`steps/comments.py` has the step. The core never repeats this call, because posting twice shows the comment twice:

```python
from skein import Result, then


@then(
    "{text} is posted as a comment on the issue {id}",
    drivers={"linear": ["create_comment"]},
    outputs={"url": "required"},
)
def comment(ctx, text, id):
    """Post one comment, in Markdown."""
    made = ctx.drivers.linear.create_comment(id, text)
    ctx.log.info("the comment is at %s", made["url"])
    return Result(0, outputs={"url": made["url"]})
```

The command names `ScriptedLinear`, a fake that comes with the package. It has recorded answers and sends nothing. To post for real, leave out `--driver` and set your key ([Settings](#settings)). The driver also reads and searches issues, opens and changes them, and sends any GraphQL document.

## Install

```console
uv add "skein-drivers-linear @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/linear"
```

## Settings

The key comes from the environment: `SKEIN_DRIVERS__LINEAR__TOKEN`. The other settings have a default: [the table](../../docs/linear.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_linear/](src/skein_drivers_linear/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/linear -q
```

## Not finished

- It was not tried with a real key, so no issue and no comment was made in a real workspace.
- It receives nothing from Linear: no webhooks.

## Documents

[docs/linear.md](../../docs/linear.md) explains the driver in full. [driver-linear](../../wiki/driver-linear.md) is the generated page of its capabilities and settings.

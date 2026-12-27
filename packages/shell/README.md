<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-shell

The `shell` driver for Skein runs the commands that the project lists, and no other.

```skein
FLOW: Count the lines of a file

  THEN the lines of data/names.txt are counted
    AS [names]
```

```text
$ skein run flows/count.skein
flows/count.skein  1 line

ok       line 3  the lines of data/names.txt are counted                   0.9 s
         data/names.txt has 3 lines

passed   1 line in 0.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055330-3a05
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.shell]
use = "skein_drivers_shell:LocalShell"
```

`config/drivers/shell.yaml` lists the commands that a step may run to read something, and the variables that they see:

```yaml
allow_read: [wc]
env: [PATH]
```

`steps/count.py` has the step:

```python
from skein import Result, then


@then(
    "the lines of {source} are counted",
    drivers={"shell": ["read"]},
    outputs={"lines": int},
)
def count_lines(ctx, source):
    """Ask wc. A code that is not 0 is an answer of the command, not an error."""
    done = ctx.drivers.shell.read("wc", ["-l", source])
    if done["code"] != 0:
        return Result(done["code"], message=done["stderr"])
    lines = int(done["stdout"].split()[0])
    ctx.log.info("%s has %d lines", source, lines)
    return Result(0, outputs={"lines": lines})
```

`data/names.txt` has the lines:

```text
Ada
Grace
Linus
```

## Install

```console
uv add "skein-drivers-shell @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/shell"
```

## Settings

```yaml
# config/drivers/shell.yaml
allow_run: [make]     # commands that change something; a step calls them with `run`
timeout: 300          # seconds before a command is stopped
```

`allow_read` and `env` are in the example above. A variable with a secret is written `NAME:secret`. All settings: [the table](../../docs/shell.md#settings).

## What may run

The core never repeats a command of `allow_run`.

No shell stands between the step and the command: a `;` or a `$(…)` in an argument is plain text. Read [What may run](../../docs/shell.md#what-may-run) before you fill a list: an entry allows a command with every argument.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_shell/](src/skein_drivers_shell/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/shell -q
```

## Not finished

- Linux was not tried. Windows is not supported.

## Documents

[docs/shell.md](../../docs/shell.md) explains the driver in full. [driver-shell](../../wiki/driver-shell.md) is the generated page of its capabilities and settings.

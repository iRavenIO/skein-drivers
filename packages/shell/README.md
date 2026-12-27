<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-shell
```

## Settings

Write settings in `config/drivers/shell.yaml`, or as variables such as `SKEIN_DRIVERS__SHELL__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `allow_run` | `[]` | Commands for `run`: names or absolute paths, without patterns. |
| `allow_read` | `[]` | Commands for `read`: those that change nothing, whatever the arguments are. |
| `env` | `[]` | The variables that a command gets, by name. `NAME:secret` is masked in the output. |
| `timeout` | 300.0 | Seconds before a command is stopped. |
| `max_output` | 1000000 | Bytes kept of stdout and of stderr. The rest is cut off. |

## Methods

Both take `command`, `args` (a list), `cwd`, `stdin` and `timeout`, and return `code`, `stdout` and `stderr`.

| Capability | What it does |
|---|---|
| `run` | Runs a command of `allow_run`. The core never repeats it. |
| `read` | Runs a command of `allow_read`. Repeatable. |

No shell stands between the step and the command: a `;` or a `$(…)` in an argument is plain text. An entry of a list allows the command with every argument: read [What may run](https://github.com/iRavenIO/skein-drivers/blob/main/docs/shell.md#what-may-run) first.

## Limits

- It was not tested on Linux. Windows is not supported.

## When it fails

| Message | What to do |
|---|---|
| `is not in allow_run of this binding`, `is not in allow_read of this binding` | Add its name to `allow_run` or `allow_read`. |
| `there is no command <name> on PATH` | Install it, give an absolute path, or put `PATH` into `env`. |
| `cwd: there is no folder` | Create the folder or correct `cwd`. |

## What may run

The core never repeats a command of `allow_run`.

No shell stands between the step and the command: a `;` or a `$(…)` in an argument is plain text. Read [What may run](https://github.com/iRavenIO/skein-drivers/blob/main/docs/shell.md#what-may-run) before you fill a list: an entry allows a command with every argument.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_shell/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/shell/src/skein_drivers_shell/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/shell/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/shell/tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/shell -q
```

## Not finished

Nothing beyond [Limits](#limits).

## Documents

[docs/shell.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/shell.md) explains the driver in full. [driver-shell](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-shell.md) is the generated page of its capabilities and settings.

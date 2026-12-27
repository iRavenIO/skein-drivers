# The `shell` driver

Package `skein-drivers-shell`, import `skein_drivers_shell`. It runs commands on the machine of the worker, and only those that the binding lists.

## Use it

```toml
# skein.toml
[drivers.shell]
use = "skein_drivers_shell:LocalShell"
```

```yaml
# config/drivers/shell.yaml
allow_run: [make]
allow_read: [/usr/local/bin/last-commit]
env: [PATH, HOME]
```

```python
from skein import Result, then


@then("the pages are built", drivers={"shell": ["run"]}, outputs={"log": str})
def build(ctx):
    """Build the pages."""
    done = ctx.drivers.shell.run("make", ["pages"])
    return Result(done["code"], outputs={"log": done["stdout"]})
```

## Capabilities

| Capability | Flag | Allowed for |
|---|---|---|
| `run(command, args, cwd, stdin, timeout)` | none: never repeated | commands in `allow_run` |
| `read(command, args, cwd, stdin, timeout)` | `read_only`: may be repeated, and runs in a dry run | commands in `allow_read` |

Both give `{"code": …, "stdout": …, "stderr": …}`. A code that is not 0 is an answer, not an error: what it means depends on the command. A command that a signal ended has a code below 0.

| Argument | Meaning |
|---|---|
| `command` | exactly as it is in the list |
| `args` | a list of texts; each one reaches the command as one argument |
| `cwd` | the folder to run in, from the root of the project; without it, that root |
| `stdin` | a text for the input of the command; without it the input is empty |
| `timeout` | seconds, in place of the setting |

## What may run

- An entry of a list is a name (`git`) or an absolute path (`/usr/bin/git`). There are no patterns, and an entry holds no arguments. The two forms are different commands: `git` in the list does not allow `/usr/bin/git`.
- A name is looked for in the absolute folders of the worker's `PATH`. A file in the folder where the command runs is never taken for it.
- **No shell starts the command.** `;`, `$(…)`, `*` and `>` are plain letters in an argument.
- The list allows a command with **every** argument. So `git` in `allow_read` also allows `git push`, which the core could then repeat. Put a command there only when no argument makes it change something. For one use of a larger tool, write a small script and list the script.
- `sh`, `python`, `env` or `xargs` in a list allows everything.
- An argument that comes from outside, such as the title of a ticket, can begin with `-` and be read as an option. Put `--` before it when the command knows it.

## The environment

The command gets the variables in `env` and no others. That holds for `PATH` and `HOME` too: list them when the command needs them.

The core reads this list and brings the variables to the worker, so a step does not name them. They are for the command: the step does not see them in `ctx.env`. For example:

```yaml
env: [PATH, HOME, "DEPLOY_KEY:secret"]
```

A variable that is not set stops the run before it starts, with the problem `P017`. For a secret, `skein check` and `skein plan` only warn.

### Secrets

`NAME:secret` in `env` masks the value in `stdout` and `stderr`: the value itself, in base64, in an address and in JSON, and each line of 8 or more characters. A secret of fewer than 4 characters is not masked. A command that writes a secret in another form, or into a file, defeats this.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `allow_run` | Commands for `run` | empty: none |
| `allow_read` | Commands for `read` | empty: none |
| `env` | The variables a command gets: `NAME` or `NAME:secret` | empty: none |
| `timeout` | Seconds before a command is stopped | 300 |
| `max_output` | Bytes kept of `stdout`, and of `stderr` | 1,000,000 |

The start of an output is kept, and the rest is cut off. Then the log has a warning and the call record has `truncated`. A cut never leaves the first part of a secret.

## Errors

| What happened | Kind |
|---|---|
| the command is not in the list, is not there or cannot start | `invalid_request` |
| arguments that are no list of texts, a folder that is not there | `invalid_request` |
| the time is over | `timeout` |

- After the time, the command gets `SIGTERM`, and five seconds later `SIGKILL`. What it started itself can go on.
- When the core stops the step, it stops the command and what the command started.
- An error and a call record hold the name of the command, never its arguments.

## Tests

The tests run real commands on macOS. Linux was not tried, and Windows is not supported. A step's test uses the fake: `fake(Shell, answers={"run": {"code": 0, "stdout": "", "stderr": ""}})`.

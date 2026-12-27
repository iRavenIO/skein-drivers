# Driver `shell`

Run a command that the binding allows.

Package `skein-drivers-shell` · interface 1

## How to use

```toml
# skein.toml
[drivers.shell]
use = "skein_drivers_shell:LocalShell"
```

```yaml
# config/drivers/shell.yaml
allow_run: [make]
env: [PATH, HOME]
```

Read what a list allows before you fill it: [docs/shell.md](../docs/shell.md#what-may-run).

## Capabilities

### `run(command: str, args: list[str], cwd: str | None = None, stdin: str | None = None, timeout: float | None = None) -> dict[str, typing.Any]`

Run a command of `allow_run` and give `code`, `stdout` and `stderr`. It may change
something, so it is never repeated.

- Flags: neither
- A step that uses it is safe: no

### `read(command: str, args: list[str], cwd: str | None = None, stdin: str | None = None, timeout: float | None = None) -> dict[str, typing.Any]`

Run a command of `allow_read` and give `code`, `stdout` and `stderr`. It only reads,
so it may be repeated.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

### `LocalShell`

Runs the commands on the machine of the worker, without a shell.

```toml
[drivers.shell]
use = "skein_drivers_shell.local:LocalShell"
```

Install: `uv add "skein-drivers-shell @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/shell"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `allow_run` | list[str] | [] | no | Commands for `run`: names, or absolute paths. No patterns. | `allow_run` | `SKEIN_DRIVERS__SHELL__ALLOW_RUN` |
| `allow_read` | list[str] | [] | no | Commands for `read`: those that change nothing, whatever the arguments are. | `allow_read` | `SKEIN_DRIVERS__SHELL__ALLOW_READ` |
| `env` | list[str] | [] | no | The variables a command gets, by name; NAME:secret is masked in the output. | `env` | `SKEIN_DRIVERS__SHELL__ENV` |
| `timeout` | float | 300.0 | no | Seconds before a command is stopped. | `timeout` | `SKEIN_DRIVERS__SHELL__TIMEOUT` |
| `max_output` | int | 1000000 | no | Bytes kept of stdout, and of stderr; the rest is cut off. | `max_output` | `SKEIN_DRIVERS__SHELL__MAX_OUTPUT` |

## Example fake script

```yaml
# A fake script for the Shell contract: scripted answers, no command runs.
answers:
  run: {code: 0, stdout: "built 3 pages\n", stderr: ""}
  read:
    $sequence:
      - {code: 0, stdout: "main\n", stderr: ""}
      - {code: 1, stdout: "", stderr: "no such branch\n"}
```

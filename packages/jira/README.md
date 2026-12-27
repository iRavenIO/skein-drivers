<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-jira

The `jira` driver for Skein calls every operation of the REST API v3 of Jira Cloud.

```skein
FLOW: Read an issue

  GIVEN the issue {input.key}
    AS [issue]
```

```text
$ skein run flows/issue.skein --input key=EX-1 --driver jira=skein_drivers_jira:ScriptedJira
flows/issue.skein  1 line

ok       line 3  the issue {input.key}                                     1.5 s
         EX-1: The report is empty on Mondays (In Progress)

passed   1 line in 1.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055106-c978
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.jira]
use = "skein_drivers_jira:JiraApi"
```

`steps/issue.py` has the step:

```python
from skein import Result, given


@given(
    "the issue {key}",
    drivers={"jira": ["get_issue"]},
    outputs={"summary": "required", "status": "required"},
)
def read_issue(ctx, key):
    """Read the summary and the status of an issue."""
    fields = ctx.drivers.jira.get_issue(key)["fields"]
    ctx.log.info("%s: %s (%s)", key, fields["summary"], fields["status"]["name"])
    outputs = {"summary": fields["summary"], "status": fields["status"]["name"]}
    return Result(0, outputs=outputs)
```

The command names `ScriptedJira`, a fake that comes with the package. It has recorded answers and sends nothing. To ask Jira, leave out `--driver`, write your site and your address in `config/drivers/jira.yaml`, and set the API token ([Settings](#settings)). A raw call reaches what the description lacks.

## Install

```console
uv add "skein-drivers-jira @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jira"
```

## Settings

```yaml
# config/drivers/jira.yaml
base_url: "https://your-site.atlassian.net"
email: "you@example.com"
```

`base_url` is your site, and `email` the account that the API token belongs to. The token comes from the environment: `SKEIN_DRIVERS__JIRA__TOKEN`. For an OAuth token, or none, see [the table](../../docs/jira.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_jira/](src/skein_drivers_jira/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | Atlassian's description of the API (Apache 2.0), and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## A new description

Put the new `swagger-v3.v3.json` in `vendor/`, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/swagger-v3.v3.json --package . --name jira --url <address> --fetched <day>
```

Read the diff of `generated.py`. The tests then name what else must change: the number of operations in `docs/jira.md` and in `tests/test_flags.py`, and the tables `PAGES` and `RANGES` in `driver.py`.

## Test it

```console
uv run pytest packages/jira -q
```

## Not finished

- It was not tried with a real token, and no change was tried on a real site.
- Jira Data Center has another API and is not covered.

## Documents

[docs/jira.md](../../docs/jira.md) explains the driver in full. [driver-jira](../../wiki/driver-jira.md) is the generated page of its capabilities and settings.

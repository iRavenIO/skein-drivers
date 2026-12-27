<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-jira
```

## Settings

Write settings in `config/drivers/jira.yaml`, or as variables such as `SKEIN_DRIVERS__JIRA__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | required | `https://your-site.atlassian.net`. With an OAuth token or a token with scopes: `https://api.atlassian.com/ex/jira/<cloud id>`. |
| `token` (secret) | none | The token. With `basic`: `name:password`. |
| `auth` | `basic` | `basic` (email and API token), `bearer` (an OAuth token) or `none`. |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-jira/0.1.1` | The `User-Agent` header. |
| `page_size` | 100 | Entries of one page of a list. 0: as the service likes. |
| `max_pages` | 100 | Pages of one list at most. More are left out. |
| `email` | empty | The account of the API token. Needed with `basic`. |

The token variable is `SKEIN_DRIVERS__JIRA__TOKEN`.

```yaml
# config/drivers/jira.yaml
base_url: "https://your-site.atlassian.net"
email: "you@example.com"
```

## Methods

Each operation of the API is a capability, such as `get_issue`. `api_get`, `api_head`, `api_post`, `api_put`, `api_patch`, `api_delete` and `api_download` are the raw calls. A capability marked *repeatable* only reads: the core may try it again, and a dry run calls it. The core never repeats the others.

The [wiki](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-jira.md) lists every capability.

## Limits

- A list stops after `max_pages` pages.

## When it fails

| Message | What to do |
|---|---|
| `auth basic needs an email` | Set `email`. |
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_jira/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jira/src/skein_drivers_jira/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jira/fixtures/README.md) | the answers of the fake |
| `vendor/` | Atlassian's description of the API (Apache 2.0), and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jira/tests/README.md) | the tests |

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

- Jira Data Center has another API and is not covered.
- It was not tested with a real token or a real site.

## Documents

[docs/jira.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/jira.md) explains the driver in full. [driver-jira](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-jira.md) is the generated page of its capabilities and settings.

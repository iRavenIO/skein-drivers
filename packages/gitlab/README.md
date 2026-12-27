<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-gitlab

The `gitlab` driver for Skein calls every operation of the GitLab REST API, and GraphQL.

```skein
FLOW: List the open merge requests

  GIVEN the open merge requests of {input.project}
    AS [open]
```

```text
$ skein run flows/requests.skein --input project=my-group/my-project --driver gitlab=skein_drivers_gitlab:ScriptedGitLab
flows/requests.skein  1 line

ok       line 3  the open merge requests of {input.project}                2.2 s
         !1 test1
         !2 test2

passed   1 line in 2.2 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055032-32b9
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.gitlab]
use = "skein_drivers_gitlab:GitLabApi"
```

`steps/requests.py` has the step. The name of a capability comes from the method and the path of the operation:

```python
from skein import Result, given


@given(
    "the open merge requests of {project}",
    drivers={"gitlab": ["get_projects_merge_requests"]},
    outputs={"numbers": list},
)
def open_requests(ctx, project):
    """The numbers of the open merge requests."""
    found = ctx.drivers.gitlab.get_projects_merge_requests(project, state="opened")
    for request in found:
        ctx.log.info("!%d %s", request["iid"], request["title"])
    return Result(0, outputs={"numbers": [request["iid"] for request in found]})
```

The command names `ScriptedGitLab`, a fake that comes with the package. It has recorded answers and sends nothing. To ask GitLab, leave out `--driver` and set the token ([Settings](#settings)). A raw call reaches what GitLab's description lacks.

## Install

```console
uv add skein-drivers-gitlab
```

## Settings

Write settings in `config/drivers/gitlab.yaml`, or as variables such as `SKEIN_DRIVERS__GITLAB__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | `https://gitlab.com` | The instance, without `/api/v4`. |
| `token` (secret) | none | The token. With `basic`: `name:password`. |
| `auth` | `bearer` | `bearer`, `header:PRIVATE-TOKEN`, `header:JOB-TOKEN` (in a CI job) or `none`. |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-gitlab/0.1.1` | The `User-Agent` header. |
| `page_size` | 100 | Entries of one page of a list. 0: as the service likes. |
| `max_pages` | 100 | Pages of one list at most. More are left out. |

The token variable is `SKEIN_DRIVERS__GITLAB__TOKEN`.

## Methods

Each operation of the REST API is a capability named from its method and path, such as `get_projects_merge_requests`. `graphql_read` runs a query and `graphql` runs a mutation. `api_get`, `api_head`, `api_post`, `api_put`, `api_patch`, `api_delete` and `api_download` are the raw calls. A capability marked *repeatable* only reads: the core may try it again, and a dry run calls it. The core never repeats the others.

The [wiki](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-gitlab.md) lists every capability.

## Limits

- A list stops after `max_pages` pages, with a warning in the log.
- A raw call does not follow pages.

## When it fails

| Message | What to do |
|---|---|
| `status 404` for a project that exists | The token cannot see the project. Give it access. |
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |

## Start a flow from GitLab CI

The package also has the trigger writer `gitlab-ci`. It writes the jobs of GitLab CI that start the flows of a project ([how](https://github.com/iRavenIO/skein-drivers/blob/main/docs/gitlab.md#start-flows-from-gitlab-ci)).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_gitlab/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitlab/src/skein_drivers_gitlab/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitlab/fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of GitLab's description of its API, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitlab/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`, which asks for the core at 0.10.0 or newer.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/openapi_v3.yaml --package . --name gitlab --url <address> --fetched <day>
```

Read the diff of `generated.py`: a new operation can change the name of another one ([docs/gitlab.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/gitlab.md#the-names)). The tests then name what else must change: the number of operations in `docs/gitlab.md` and in `tests/test_flags.py`. Compare the table `KEYSET` in `driver.py` with GitLab's list of keyset pages.

## Test it

```console
uv run pytest packages/gitlab -q
```

## Not finished

- It was not tested with a real token or on an instance other than gitlab.com.
- The jobs of the trigger writer were not tested in a real pipeline.

## Documents

[docs/gitlab.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/gitlab.md) explains the driver in full. [driver-gitlab](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-gitlab.md) is the generated page of its capabilities and settings, and [trigger-gitlab-ci](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/trigger-gitlab-ci.md) the one of the trigger writer.

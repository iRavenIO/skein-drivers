# The `jenkins` driver

Package `skein-drivers-jenkins`, import `skein_drivers_jenkins`. It starts, watches and stops the builds of a [Jenkins](https://www.jenkins.io/doc/book/using/remote-access-api/) server, and reads any of its pages. Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand. Jenkins has no OpenAPI description, and its paths depend on the plugins and folders of each server.

## Use it

```toml
# skein.toml
[drivers.jenkins]
use = "skein_drivers_jenkins:JenkinsApi"
```

`config/drivers/jenkins.yaml` has the settings of the driver:

```yaml
base_url: "https://ci.example.com"
user: "mia"
```

The API token of the user comes from the environment: `SKEIN_DRIVERS__JENKINS__TOKEN`. With an API token a request needs no crumb.

For a test, `use = "skein_drivers_jenkins:ScriptedJenkins"` answers from `packages/jenkins/fixtures/` without a request.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the server, with its path when it has one | none, needed |
| `user` | The name of the user | none, needed |
| `token` | The API token, a secret | none, needed |
| `builds` | Builds that `job` gives, the newest first | 10 |
| `max_log` | Signs of a log at most; its end is kept | 100000 |
| `timeout` | Seconds without an answer | 30 |

## The capabilities

| Capability | What it does | Flag |
|---|---|---|
| `job(path)` | a job with its last builds, or a folder with its jobs | `read_only` |
| `build(path, number)` | one build | `read_only` |
| `build_log(path, number)` | the console output: `text`, `size`, `truncated` | `read_only` |
| `queue_item(id)` | a start that waits; `executable` has the number of the build | `read_only` |
| `start(path, parameters)` | start a build; gives `queue_id` and `url` | none |
| `stop(path, number)` | stop a build | none |
| `api_get(path, params)` | read any page | `read_only` |
| `api_download(path, to, query, sha256)` | save such a page, or an artifact, into a file ([openapi.md](openapi.md#files)) | `idempotent` |
| `api_head(path, params)` | its status and headers | `read_only` |
| `api_post(path, params, body)` | anything that changes something | none |

- The log is `build_log`, not `log`: every driver has a `log` of its own, which the core sets.
- A job in folders is written with `/`: `team/app/main` is `/job/team/job/app/job/main`. An empty name, `.` and `..` are refused. A branch with a `/` has the name Jenkins gives it, such as `feature%2Fx`.
- `start` without `parameters` calls `/build`. With an object it calls `/buildWithParameters`, and an empty object takes the defaults. A file cannot be a parameter.
- A `302` or `303` without a queue item is an error: the queue refused the start, or the job scans its branches, which looks the same. To scan, use `api_post("/job/<name>/build")`.
- Waiting for the end of a build is a step that asks again.
- `api_post` sends a text body as XML and an object as a form.

## What `api_get` takes

Jenkins does some things also for a `GET`. A job with a trigger token is started by `GET /job/<name>/build?token=...`, and a plugin starts builds by `GET /git/notifyCommit`. The core may repeat a `read_only` call. So `api_get` and `api_head` take only:

- a path that ends in `/api/json`, `/api/xml`, `/api/python`, `/consoleText`, `/config.xml`, `/logText/progressiveText`, `/logText/progressiveHtml` or `/wfapi/describe`, `log` or `runs`,
- a file that a build kept, below `/artifact/`,

and refuse a part such as `build`, `polling` or `restart` that is not the name of a job, view or computer, and a parameter `token`. Call anything else with `api_post`.

## Redirects

Jenkins answers many a `POST` with a redirect to a page. A `302` or `303` to the same server means done, and the answer is null. A redirect to a login page is an `auth` error, for every capability. A redirect of a `GET` to another host takes no token along.

## Tried live

Nothing was tried with a real server. The [live test](../packages/jenkins/tests/test_live.py) was not run.

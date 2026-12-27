# Driver `jenkins`

Start and watch the builds of a Jenkins server.

Package `skein-drivers-jenkins` · interface 1

## How to use

```toml
# skein.toml
[drivers.jenkins]
use = "skein_drivers_jenkins:JenkinsApi"
```

`base_url` and `user` are settings; the token comes from the environment: `SKEIN_DRIVERS__JENKINS__TOKEN`. Paths, raw calls and errors: [docs/jenkins.md](../docs/jenkins.md).

## About

A job is named by its path, such as `team/app/main`. An answer is the one Jenkins gives.

## Capabilities

### `job(path: str) -> Any`

A job with its last builds, or a folder with its jobs.

- Flags: read-only
- A step that uses it is safe: yes

### `build(path: str, number: int) -> Any`

One build. `building` is true and `result` is null until it ends.

- Flags: read-only
- A step that uses it is safe: yes

### `build_log(path: str, number: int) -> Any`

The console output of a build: `text`, its end when it is long, `size` in signs, and
`truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `queue_item(id: int) -> Any`

A start that waits. When the build began, `executable` has its number.

- Flags: read-only
- A step that uses it is safe: yes

### `start(path: str, parameters: dict[str, typing.Any] | None = None) -> Any`

Start a build, with `parameters` when the job has them: an empty object takes their
defaults. It gives `queue_id` for `queue_item`. Doing it twice starts two.

- Flags: neither
- A step that uses it is safe: no

### `stop(path: str, number: int) -> Any`

Stop a build.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read any page, such as `/computer/api/json`. A path that may change something is
refused.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and the headers of what `api_get` reads.

- Flags: read-only
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any request that changes something. A text `body` is sent as XML, an object as a
form.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `JenkinsApi`

Calls a Jenkins server.

```toml
[drivers.jenkins]
use = "skein_drivers_jenkins.driver:JenkinsApi"
```

Install: `uv add "skein-drivers-jenkins @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jenkins"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the service, for example https://api.example.com. | `base_url` | `SKEIN_DRIVERS__JENKINS__BASE_URL` |
| `token` | str | required | yes | The API token of the user. | none: environment only | `SKEIN_DRIVERS__JENKINS__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__JENKINS__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__JENKINS__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__JENKINS__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic: the user and the API token. | `auth` | `SKEIN_DRIVERS__JENKINS__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__JENKINS__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__JENKINS__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-jenkins/0.1.0" | no | The name Jenkins sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__JENKINS__USER_AGENT` |
| `user` | str | required | no | The name of the user. | `user` | `SKEIN_DRIVERS__JENKINS__USER` |
| `builds` | int | 10 | no | Builds that `job` gives, the newest first. | `builds` | `SKEIN_DRIVERS__JENKINS__BUILDS` |
| `max_log` | int | 100000 | no | Signs of a log at most: its end is kept. | `max_log` | `SKEIN_DRIVERS__JENKINS__MAX_LOG` |

### `ScriptedJenkins`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.jenkins]
use = "skein_drivers_jenkins.driver:ScriptedJenkins"
```

Install: `uv add "skein-drivers-jenkins @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jenkins"`

No settings.

## Example fake script

```yaml
# A script for a fake of Jenkins: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedJenkins` are in <capability>.json.
samples:
  job: {path: team/app}
  build: {path: team/app, number: 7}
  build_log: {path: team/app, number: 7}
  start: {path: team/app}
  stop: {path: team/app, number: 7}
  api_get: {path: /api/json}
  api_download: {path: /api/json, to: out}
  api_head: {path: /api/json}
  api_post: {path: /job/app/disable}
answers:
  job: {name: app, lastBuild: {number: 7}}
  build: {number: 7, result: SUCCESS}
  build_log: {text: "Finished: SUCCESS\n", size: 18, truncated: false}
  queue_item: {id: 25, executable: {number: 7}}
  start: {queue_id: 25, url: "https://ci.example.com/queue/item/25/"}
  stop: null
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {status: 200, headers: {}}
  api_post: null
```

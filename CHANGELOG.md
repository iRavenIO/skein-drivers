# Changelog

Every package has its own version. The packages of 0.4.0 and later are built for interface 1 of the core, those before for interface 0. The first public tag of this repository is `0.5.0`. Older versions have no tag here.

## Unreleased

### skein-drivers-model 0.6.0

- The profile `odin` hears what the gateway says beside an answer. `Completion` and `Embeddings` have `left`: the credits and calls that the run may still use. It is `None` with every other profile ([docs/model.md](docs/model.md#what-a-gateway-can-tell-the-driver)).
- The gateway decides whether a refused call is made again, and after how long. The driver no longer repeats what the gateway has tried in vain.
- With this profile and a core from 0.12.0, each call carries the trace of the run, so that a call in the gateway can be found from the line of the flow. No other profile sends it.

### skein-drivers-agent 0.1.0

- New. The contract `Agent` hands a piece of work to an agent: `start`, `state`, `answer` and `stop`. Nothing in it waits, and one key gives one run ([docs/agent.md](docs/agent.md)).
- `CommandAgent` starts a program on the machine of the worker, which reads the task as JSON and writes its result as JSON.
- `ScriptedAgent` is the fake for the tests of a flow.

## 0.6.0

28 December 2026. No error of a driver shows a part of a secret any more. The drivers that use `skein-drivers-openapi` ask for 0.9.0.

### skein-drivers-model 0.5.0

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay. The same holds for the model name and the stop reason in the log.
- A setting `token_limit` for `OpenAIModel` and `LocalModel`: `max_tokens` or `max_completion_tokens`, for a gateway, Azure, or OpenAI behind an address of your own, when the model refuses `max_tokens` ([docs/model.md](docs/model.md#token_limit)). Without it and without a profile nothing changes. The profiles `kimi` and `groq` now send `max_completion_tokens`.
- A profile `odin` for Huginn, the model gateway of Odin ([docs/model.md](docs/model.md#odin)). Set `base_url` to your installation. It asks for a structured answer with `json`, and for embeddings as numbers.
- A used-up spending ceiling of Odin (429 `ceiling_reached`) is no longer tried again. A refusal by a guard of Odin (`guard_refused`) has the kind `refusal`. `OpenAIModel` goes by these two codes whatever the profile is, also with only a `base_url`.
- An answer that says no money is left, or a spending or usage limit is reached, is no longer tried again. The codes of OpenAI, Anthropic, Kimi and GLM are in [docs/model.md](docs/model.md#errors). So is 503 `price_missing` of Odin. The message says what a person can do.
- `AnthropicModel` reads the code of an error answer, so `ceiling_reached` and `guard_refused` of a gateway behave as in `OpenAIModel`.
- The time in `details.resets_at` of an answer is in the message and in the `data` of the error.

### skein-drivers-openapi 0.9.0

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3. The same holds for the drivers built on this package. Of two secrets where one begins with the other, no rest is left. A password with `<` or `>` in an address is not cut in two. `errors.short` is gone: use `self.excerpt` of the driver.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay. This also holds for the drivers built on this package.
- An error whose answer is one very long word no longer gives an empty message. The message says that the answer was left out, and how long it was. Words before the long one are shown, and `...` says that the answer goes on. The same holds for the address of a redirect that is not followed, and for a host that a redirect names, when it is refused or cannot be reached. A redirect to a name that no host can have is now an error of the driver, not a `UnicodeError`. No part of the long word is shown, because it can hold a piece of a secret.

### skein-drivers-telegram 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- A long error text no longer gives an empty message: as in `skein-drivers-openapi`, the message says what was left out. The token in a `/bot<token>` path of that text is still masked.

### skein-drivers-argo-cd 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- A log that fails with an error of one very long word no longer gives an empty message: the message says that it was left out.

### skein-drivers-argo-workflows 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- A log that fails with an error of one very long word no longer gives an empty message: the message says that it was left out.

### skein-drivers-linear 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- An error of Linear of one very long word no longer gives an empty message: the message says that it was left out.

### skein-drivers-slack 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- An error or a warning of Slack of one very long word no longer gives an empty message: the message says that it was left out.
- An upload address with a host that cannot exist is now an error of the driver with `sent: False`, not a `UnicodeError`. The message does not show the address.

### skein-drivers-oci 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- A missing platform in an index with a name of one very long word no longer gives an empty message: the message says that it was left out.
- A token address on a host of a very long name no longer hides the advice about `token_hosts`.

### skein-drivers-http 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.
- A redirect to a refused host of a very long name no longer gives a message that ends before the reason: the message says that it was left out.

### skein-drivers-mcp 0.1.3

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3. The first line of a very long error output is left out, because it can begin in the middle of a secret.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay. A warning about the server is also masked and shortened.

### skein-drivers-decide 0.1.4

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay. The same holds for the model name in the log.

### skein-drivers-email 0.1.3

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3. This includes what the login sends in base64.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay.

### skein-drivers-forecast 0.2.3

- Security: an error never shows a part of a secret that stood where the text was cut, in any form that the core knows, also a secret of another driver or of the step. It needs Skein 0.11.3.
- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay. The same holds for the model name in the log.

### skein-drivers-s3 0.1.4

- An error message that repeats the text of a service is on one line and has no control characters and no signs that turn the direction of writing. Letters of every language and joined emoji stay.

### skein-drivers-vectors 0.1.4

- An error that repeats a name from the database file is on one line and has no control characters and no signs that turn the direction of writing.

### skein-drivers-files 0.3.4

- An error that quotes a file is on one line and has no control characters and no signs that turn the direction of writing.

### skein-drivers-local 0.1.3

- It asks for the model and the forecast driver that show no part of a secret in an error.
- The log of the service and the errors of a runner have no control characters and no signs that turn the direction of writing from Ollama or Hugging Face. Line breaks and tabs stay.

### skein-drivers-graphql 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-github 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-gitlab 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-jira 0.1.3

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-bitbucket 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-youtrack 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-confluence 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-notion 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-jenkins 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-artifactory 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-nexus 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-teams 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-azure-devops 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-snyk 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-mattermost 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-discord 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-sentry 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-sonarqube 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

### skein-drivers-gitea 0.1.2

- It asks for `skein-drivers-openapi` 0.9.0, which leaves no part of a secret in an error.

## 0.5.3

27 December 2026. No package changed.

- PyPI takes four new projects a day. A tag now publishes first what other packages need: `files`, `model`, `search` and `openapi`. A package waits until what it needs from Skein is on PyPI, so that every published package can be installed.
- Until a package is on PyPI, install it from this repository: `pip install "skein-drivers-files @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/files"`.

## 0.5.2

27 December 2026. The first version on PyPI. Every package has a new patch version: its page lists every setting with its default, what each call does, the limits, and the faults that people meet.

- The drivers that use `skein-drivers-openapi` ask for 0.8.1, because of the token after a redirect.
- [docs/questions.md](docs/questions.md) answers the questions that people ask.
- A version tag starts the tests on GitHub, and then publishes the packages.

### skein-drivers-argo-cd 0.1.1

- Its page is complete.

### skein-drivers-argo-workflows 0.1.1

- Its page is complete.

### skein-drivers-artifactory 0.1.1

- Calls in several threads do not mix their state.

### skein-drivers-azure-devops 0.1.1

- Calls in several threads do not mix their state.

### skein-drivers-bitbucket 0.1.1

- Its page is complete.

### skein-drivers-confluence 0.1.1

- Its page is complete.

### skein-drivers-decide 0.1.3

- A key with a line break, and the query of an address, no longer appear in an error text or in the log.
- A `base_url` that is no address gives a `DriverError`.

### skein-drivers-discord 0.1.1

- The check before a call refuses the raw paths that the call refuses.

### skein-drivers-email 0.1.2

- A server that repeats the login in its refusal no longer puts the encoded password into the error text.
- `security: starttls` without a login greets the server again after `STARTTLS`.
- A login outside ASCII gives a `DriverError` of the kind `auth`.
- On Python 3.11 an address that breaks off, such as `ann@`, gives a `DriverError` too.

### skein-drivers-files 0.3.3

- Its page is complete.

### skein-drivers-forecast 0.2.2

- A text no longer shows the name, the password or the query of `base_url`.

### skein-drivers-gitea 0.1.1

- Its page is complete.

### skein-drivers-github 0.1.2

- Two flows for `workflow_run_failed` no longer start each other.

### skein-drivers-gitlab 0.1.2

- Its page is complete.

### skein-drivers-graphql 0.1.2

- Its page is complete.

### skein-drivers-http 0.1.2

- `api("GET", ..., body=...)` is refused. The body was dropped without a word.

### skein-drivers-jenkins 0.1.1

- Its page is complete.

### skein-drivers-jira 0.1.2

- Its page is complete.

### skein-drivers-linear 0.1.1

- Its page is complete.

### skein-drivers-local 0.1.2

- A negative `Content-Length` gives status 400, and a NaN of the model status 500.

### skein-drivers-mattermost 0.1.1

- A post to a webhook no longer carries the token when `base_url` ends in `/api` or `/api/chat`.
- A relative file to send is found below the project folder.

### skein-drivers-mcp 0.1.2

- `max_answer_mb`, default 64, limits an answer over HTTP.
- The log of the HTTP library no longer has the address of a server.
- The address of a redirect is shown without a name, a password, a query or a fragment.

### skein-drivers-model 0.4.2

- A key with a line break, and the query of an address, no longer appear in an error text or in the log.
- Two threads that write the same sound file do not mix their bytes.
- `GeminiModel` does not send the key to another host after a redirect.

### skein-drivers-nexus 0.1.1

- `params` that would override `q` or `repository` are refused.

### skein-drivers-notion 0.1.1

- Its page is complete.

### skein-drivers-oci 0.1.1

- Calls in several threads do not mix their state.

### skein-drivers-openapi 0.8.1

- After a redirect to another host, the next page of a list no longer carries the token to that host.
- An address in an error text or in the log of a driver has no query, no name and no password.
- The mark that allows a download into a file ends with its call.

### skein-drivers-queue 0.1.1

- Its page is complete.

### skein-drivers-s3 0.1.3

- A key or a session token with a line break is refused, and is not in the error text.

### skein-drivers-search 0.3.4

- The place of a passage is right in a file with CRLF line endings.
- An unknown encoding gives a `DriverError`. Two threads can write the same index.

### skein-drivers-sentry 0.1.1

- Its page is complete.

### skein-drivers-shell 0.1.2

- A text that cannot be encoded is refused before the command starts.

### skein-drivers-slack 0.1.2

- The log of the HTTP library no longer has the address of an upload.

### skein-drivers-snyk 0.1.1

- Its page is complete.

### skein-drivers-sonarqube 0.1.1

- Calls in several threads do not mix their state.

### skein-drivers-sql 0.1.1

- Its page is complete.

### skein-drivers-teams 0.1.1

- Its page is complete.

### skein-drivers-telegram 0.1.1

- The size of a file is looked at before the file is read.

### skein-drivers-vectors 0.1.3

- Its page is complete.

### skein-drivers-youtrack 0.1.1

- Its page is complete.

## 0.5.0

Twenty new drivers, and two new packages with a contract each. Nothing was tried with a real service.

- The core is called `skein-core` now: the name `skein` on PyPI belongs to another project. The command and the import stay `skein`. A project that has `skein` in its dependencies replaces it with `skein-core`.
- The packages that had a tag get a new version for this dependency.
- [docs/foreign-files.md](docs/foreign-files.md) names every file that came from others. The descriptions of Bitbucket, Confluence, Notion, Snyk, GitLab and Sentry are cut to facts; their drivers do the same as before.
- Every package has its licence, its keywords and its addresses in its metadata.

### skein-drivers-decide 0.1.2

- It depends on `skein-core`.

### skein-drivers-email 0.1.1

- It depends on `skein-core`.

### skein-drivers-files 0.3.2

- It depends on `skein-core`.

### skein-drivers-forecast 0.2.1

- It depends on `skein-core`.

### skein-drivers-local 0.1.1

- It depends on `skein-core`.

### skein-drivers-mcp 0.1.1

- It depends on `skein-core`.

### skein-drivers-model 0.4.1

- It depends on `skein-core`.

### skein-drivers-s3 0.1.2

- It depends on `skein-core`.

### skein-drivers-search 0.3.3

- It depends on `skein-core`.

### skein-drivers-shell 0.1.1

- It depends on `skein-core`.

### skein-drivers-vectors 0.1.2

- It depends on `skein-core`.

### skein-drivers-openapi 0.8.0

- A download goes through a file on disk, once for every driver (`_save`). `artifactory` and `nexus` use it.
- Every driver with `api_get` has `api_download(path, to, query, sha256)`, which saves what `api_get` reads into a file. It is `idempotent`, not `read_only`. These drivers need this version.
- A new setting `max_answer_mb` (64): an answer above it is an error instead of filling the memory.
- A download that runs beside other calls of the same driver does not mix with them, a relative path that leads out of the project is refused, and a link is written to its target.
- The `build_log` of `jenkins` gives the end of a log of any size.

### skein-drivers-openapi 0.7.0

- A driver names the operations that give a new secret in `fresh_secrets`, and paths with a secret in `secret_path`. The runtime tells the core about them, and no error names them.
- A driver names its login pages in `login_paths`. A redirect there is an error of the kind `auth`.
- A next link that is marked `results="false"`, as Sentry's on the last page, is not followed.
- A file is sent again from its start after a new token. A file opened as text is refused. The content of a file is never read as a page, and a body may be an open file.

### skein-drivers-openapi 0.6.0

- The generator takes several descriptions and writes one contract, and has `--query`, for a query parameter that the driver sends itself. A paging style sees the headers of each page. A body of a `+json` media type is sent under that name. Operations under `x-ms-paths` are generated, and `--query` takes a parameter of any style.

### skein-drivers-argo-workflows 0.1.0

- A new driver for an Argo Workflows server. Nothing that starts, stops or resumes is repeated.

### skein-drivers-argo-cd 0.1.0

- A new driver for an Argo CD server. Secrets in an answer are masked.

### skein-drivers-snyk 0.1.0

- A new driver for the Snyk REST API.

### skein-drivers-azure-devops 0.1.0

- A new driver for Git, work items and pipelines of Azure DevOps.

### skein-drivers-openapi 0.5.0

- The runtime stops with `unavailable` when a list gives a page again. The generator has `--prefix`, for a part that stands before every path: a raw call with it is refused like the generated one.
- `skein-drivers-openapi` has `NextPaging`, for a service that puts the address of the next page in its answer, and `slashed`, for a path argument that may hold `/`. The generator has `--header`, for a header that the driver sends itself.

### skein-drivers-openapi 0.4.0

- A driver can say that a redirect after a request means done, and can keep a part of a path out of messages and the call record.
- An address in an answer that is none gives an error without the address, so no secret of a path gets into a message.

### skein-drivers-linear 0.1.0

- A new driver: read, open and change issues and comments of Linear, and GraphQL for the rest. Not tried with a real key.

### skein-drivers-jenkins 0.1.0

- A new driver: start, watch and stop the builds of a Jenkins server, and read any page. Not tried with a real server.

### skein-drivers-oci 0.1.0

- A new driver: read, tag and remove the images of a container registry. Not tried with a real registry.

### skein-drivers-artifactory 0.1.0

- A new driver: read, search, download, store, mark and remove the files of Artifactory. Not tried with a real server.

### skein-drivers-nexus 0.1.0

- A new driver: search, download, store and remove the components of Nexus Repository. Not tried with a real server.

### skein-drivers-teams 0.1.0

- A new driver: post to a channel of Microsoft Teams through a webhook or Graph, and read channels and messages. Not tried with a real tenant.

### skein-drivers-telegram 0.1.0

- A new driver: send messages and files with a bot of Telegram, read a chat and the new messages, and call any other method. Not tried with a real bot.

### skein-drivers-gitea 0.1.0

- Every operation of the Gitea API, made from the description of Gitea 28.5.0, for Gitea and Forgejo servers.

### skein-drivers-sonarqube 0.1.0

- The quality gate, issues, measures and hotspots of SonarQube Server and Cloud, comments and transitions, and raw calls. Written by hand.

### skein-drivers-sentry 0.1.0

- Every operation of the public Sentry API.

### skein-drivers-discord 0.1.0

- Every operation of the Discord API as a bot. Messages mention nobody unless the step says so, and `ONCE` sends a `nonce`.

### skein-drivers-mattermost 0.1.0

- Posts, channels, users and file uploads of a Mattermost server, and raw calls. Written by hand.

### skein-drivers-sql 0.1.0

- The contract `Sql`: `query`, `rows`, `execute` and `execute_many`, one rule for the types that JSON does not have, the scripted fake, and `sql_contract`, the test suite of an implementation.

### skein-drivers-queue 0.1.0

- The contract `Queue`: `send`, `receive` and `ack`, the scripted fake, and `queue_contract`, the test suite of an implementation.

### skein-drivers-openapi 0.3.0

- The generator reads Swagger 2.0 and OpenAPI 3.2 too. An operation that the runtime cannot send is refused by name, unless `--skip` leaves it out. The method `QUERY` has no flag.
- The generator has `--unsafe`, which takes a flag away where the HTTP method gives it wrongly. The raw calls refuse the path of such an operation.
- Every driver on the runtime has `ca_file`, `client_certificate` and the secret `client_key`, and takes `base_url: unix:///path/to/socket`. No setting turns the check of a certificate off.
- `skein_drivers_openapi.login` gets short-lived tokens: client credentials of Microsoft and service accounts of Google, the second with the new extra `sign`. No driver uses it yet.

### skein-drivers-http 0.1.1

- The settings and the socket of `skein-drivers-openapi` 0.3.0, which it now needs.

### skein-drivers-graphql 0.1.1

- The settings and the socket of `skein-drivers-openapi` 0.3.0, which it now needs.

### skein-drivers-github 0.1.1

- Five operations have no flag any more (docs/github.md · Flags).
- It needs `skein-drivers-openapi` 0.3.0, whose function signs the token of an app.

### skein-drivers-gitlab 0.1.1

- Three operations have no flag any more (docs/gitlab.md · Flags).
- It needs `skein-drivers-openapi` 0.3.0.

### skein-drivers-jira 0.1.1

- `edit_issue` has no flag any more (docs/jira.md · Flags).
- It needs `skein-drivers-openapi` 0.3.0.

### skein-drivers-slack 0.1.1

- The settings of `skein-drivers-openapi` 0.3.0, which it now needs.

### skein-drivers-bitbucket 0.1.0

- New. Every operation of the REST API 2.0 of Bitbucket Cloud. Not tried against the service.

### skein-drivers-youtrack 0.1.0

- New. Issues, comments, commands and articles of YouTrack, written by hand. Not tried against the service.

### skein-drivers-confluence 0.1.0

- New. Every operation of the REST API v2 of Confluence Cloud, and version 1 by the raw calls. Not tried against the service.

### skein-drivers-notion 0.1.0

- New. Every operation in the OpenAPI description of Notion. Not tried against the service.

## Before 0.5.0 (24 December 2026)

Never tagged. `skein-drivers-openapi` is 0.2.0: its generator changed, and it needs Core 0.10.0. No other package changed its version.

- `python -m skein_drivers_openapi.generate` writes through the core's `skein.look`. In a terminal it begins with `ok` or `failed`. A failure has two more lines: why, and what to do. A mistake in the arguments no longer prints the usage above it. The exit codes are the same. The drivers it made do not import `skein.look`.
- `skein-drivers-openapi` depends on `skein>=0.10.0,<2`, the first core with `skein.look`. `github`, `gitlab`, `graphql`, `http`, `jira` and `slack` use this package, so they bring in that core too. The other packages work with the core they asked for before.
- `uv.lock` names the core at 0.10.0. No driver had to change for it.
- The wiki pages are those of core 0.10.0.
- The outputs in the READMEs are those of the new core, which says how long a line took: `line 3: ok in 0.4 s`.
- The README of every package has the same headings in one order, and a test holds it.
- The logo of the new design is in `docs/logo/`, for a light and for a dark ground. The README of the repository and of each package begins with it.
- Each of these READMEs then says in one sentence what it is, and shows the smallest flow that runs, its output and its files. The flows of drivers that need a service run on a fake. `skein-drivers-openapi` shows a description and what its generator says.
- The tests run every one of these flows and compare the output with the page. `scripts/readme.py` writes a new output into a page. A package made with `scripts/new.py` has such a README too.
- A test refuses a colour, a picture that is not the logo, a font, and a diagram with a look of its own.

### skein-drivers-openapi 0.2.0

- It needs `skein>=0.10.0,<2`.
- The generator writes its results and failures through `skein.look`. What it writes into a package is the same.
- The name in `User-Agent` is `skein-drivers-openapi/0.2.0`.

## 0.4.0

Eleven new packages and new versions of the other seven.

**Every package needs the core's 0.9.0**: it has `SKEIN_INTERFACE = 1` and depends on `skein>=0.9,<2`. Core 0.9.0 refuses a package of interface 0. No contract changed for it. `skein-drivers-github`, `skein-drivers-gitlab` and `skein-drivers-local` need 0.9.2.

### skein-drivers-openapi 0.1.0

- `OpenApiDriver`: what a driver made from an OpenAPI description shares with the others. Settings, three ways to send a token or none, pages (link header, cursor, offset, numbers), errors with the core's kinds and with facts in `data`, and a raw call for each HTTP method. The token may be absent with `auth: none`. The core gives a driver the key of a line with `ONCE`; a driver whose service takes an idempotency key sends it.
- `python -m skein_drivers_openapi.generate`: writes the contract of a driver from an OpenAPI 3.0 or 3.1 description, one capability for each operation. The flags come from the HTTP method.
- `--graphql <path>`, for a service that has GraphQL too: the contract gets `graphql`, and `graphql_read`, which refuses a mutation.
- `--names path`, for a service whose ids are only its paths: `get_projects_merge_requests` instead of `get_api_v4_projects_id_merge_requests`.
- `ScriptedOpenApi`: the fake of a generated driver, with recorded answers. `openapi_contract` runs the contract suite over it.
- A driver that makes a token tells the core with `self.secret(token)`. The core then masks the token like a secret from the environment, and the driver masks it in its own messages.
- Every error that comes before a request says `sent: False`: a connection that was never made, a proxy that refuses, and a call that the driver refuses. The core needs it for a line with `ONCE`.

### skein-drivers-http 0.1.0

- `Http` with `get`, `head`, `put`, `delete`, `post` and `patch`, and `HttpApi`, which sends them. A request goes only to the host of `base_url` and to the hosts in `allowed_hosts`; the token goes to the first one only.
- Every capability takes `headers` for one request, and `full`, which gives the status and the headers of the answer with its body. A step cannot replace the header with the token.

### skein-drivers-graphql 0.1.0

- `GraphQL` with `query` and `mutate`, and `GraphQLApi`, which sends them. `query` refuses a document with a mutation, because the core may repeat a query. Errors in an answer with status 200 are driver errors.

### skein-drivers-github 0.1.0

- `GitHub`: the 1307 operations of the GitHub REST API (version 2026-03-10), the raw calls, `graphql` and `graphql_read`. `GitHubApi` calls github.com or an Enterprise Server with a token or as a GitHub App, whose installation token it makes and renews. `ScriptedGitHub` is the fake; it also answers for a repository, so a flow that opens a pull request into the default branch runs on it.
- The trigger writer `github-actions`: a workflow for each flow that a pull request, a failed workflow run or a schedule starts. It names the secrets that the flow can read, so a person only sets their values.
- Tried live on 23 December 2026 without a token, only reading. A token, a GitHub App, GraphQL and the workflows were not tried live.

### skein-drivers-gitlab 0.1.0

- `GitLab`: the 1973 operations that GitLab 19.7 describes, the raw calls, `graphql` and `graphql_read`. `GitLabApi` calls gitlab.com or an instance of your own, and asks for keyset pages where GitLab has them. The names come from the method and the path. `ScriptedGitLab` is the fake; it also answers for a project, so a flow that opens a merge request into the default branch runs on it.
- The trigger writer `gitlab-ci`: a file for GitLab CI with a job for each flow that a merge request, a failed pipeline or a schedule starts. A note above each job names the secrets to set in GitLab.
- Tried live on 23 December 2026 on gitlab.com without a token, only reading. A token, another instance and the jobs were not tried live.

### skein-drivers-jira 0.1.0

- `Jira`: the 632 operations of the Jira Cloud platform REST API v3, and the raw calls. `JiraApi` calls a site with an email and an API token, with an OAuth token or as nobody, and follows each kind of page that Jira has. `ScriptedJira` is the fake.
- Tried live on 23 December 2026 on a public site without a token, only reading. A token and changes were not tried live.

### skein-drivers-slack 0.1.0

- `Slack`: post and change a message, upload a file, read channels and threads, list the channels, find a user by email, and the raw calls. `SlackApi` calls Slack with the token of an app. An answer with `ok: false` is a driver error. `ScriptedSlack` is the fake.
- Tried live on 23 December 2026 without a real token: only that Slack refuses. No message and no file was sent.

### skein-drivers-shell 0.1.0

- `Shell` with `run` and `read`, and `LocalShell`, which starts the commands that the binding lists in `allow_run` and `allow_read`. No shell is used, the environment holds only the listed names, and secrets are masked in the output. The core brings the listed variables to the worker, so a step does not name them.

### skein-drivers-email 0.1.0

- `Email` with `send`, and `SmtpEmail`, over SMTP with STARTTLS or TLS: HTML, attachments, and a message to all recipients or to none. An error says `sent: False` when the message has not gone out. Under a line with `ONCE` the id of the message is made from the key of the line, and without a login no password is needed.
- After the text of a message, an answer that is neither a yes nor a no is `unavailable` without `sent: False`: the message may have been sent. It said the opposite. A message that is refused before the call says `sent: False`.

### skein-drivers-mcp 0.1.0

- `Mcp` with `tools`, `call_read` and `call`, and `McpClient`, for an MCP server that is a command (stdio) or an address (streamable HTTP). It speaks the protocol of 2026-07-28 and the four versions before it. `call_read` refuses a tool that the server does not mark as read-only, because the core may repeat it. A server over HTTP can get secret headers, such as a token, and a command the variables that `env` lists.
- `sent: False` also when the process had ended before the call, when a proxy refuses, and for arguments that are refused.

### skein-drivers-local 0.1.0

- `ModelServer`: a service of a run that serves one model on your own machine. It starts and stops with the run (`SERVE`), and a runner does the work. Settings: `runner`, `model`, `revision`, `source`, `cache_dir`, `port`, `bind` and `device`, `driver` for more settings of the driver that talks to the model, and `env` for the variables that the service gets, such as `OLLAMA_HOST`, `HTTPS_PROXY` or `HF_TOKEN:secret`.
- `--driver <service>=fake:<file>` tries a flow without the model.
- The runner `ollama`: text and vision models. It uses an Ollama that runs, or starts one that ends with the run, and pulls the model when it is absent. Tested with a stand-in, not with a real Ollama.
- The runner `transformers`: Mistral's Timestral models from Hugging Face, also without a GPU. The package ships no model; the licence of the weights has a condition about a company's revenue (`docs/local.md`). Tested with a stand-in and with random weights, not with the real ones.

### skein-drivers-forecast 0.2.0

- Interface 1.
- `LocalForecast`: the first provider of `forecast`. It asks a model server over a small HTTP API, which `docs/forecast.md` describes.

### skein-drivers-model 0.4.0

- Interface 1.
- `LocalModel`: `OpenAIModel` for a server that asks for no key. It needs `base_url` or a profile, and never sends the key of OpenAI.

### skein-drivers-files 0.3.1

- Interface 1. Nothing else changed.

### skein-drivers-search 0.3.2

- Interface 1. Nothing else changed.

### skein-drivers-decide 0.1.1

- Interface 1. Nothing else changed.

### skein-drivers-vectors 0.1.1

- Interface 1. Nothing else changed.

### skein-drivers-s3 0.1.1

- Interface 1. It needs `skein-drivers-files` 0.3.1, the first one with interface 1.

### Repository

- `scripts/new.py driver <name> --generated <description>` makes a whole driver package from an OpenAPI description, from the new `templates/generated`.
- The flows of the tests and documents use the language of Skein 0.7: `WITH … [binding]`, and free text after `RUN`. The packages did not change for it.

## After 0.3.0

The examples, the tests and the documents use the language of Skein 0.6: `FLOW:` and `flows/`. The packages did not change for it.

Tried since then against a real service: MiniMax (`MiniMaxModel` with MiniMax-M4, M3 and M2.5: structured answers, images, tools; `MiniMaxSpeech`: `transcribe` and `speak`) and S3 with a local MinIO. A live test for the decision services is new; no service has answered it yet.

### skein-drivers-search 0.3.1

- `under` finds the documents of a relative folder when the index holds absolute paths, as it does when a step built it from `File` values. A relative path starts at the project root.

## 0.3.0

Every package needs the core's 0.5.0. Feature files end in `.skein`.

Tried against a real service: `AnthropicModel` only. OpenAI, Gemini, MiniMax, the decision services and S3 are tested without network, with answers in the shape of their documentation.

### skein-drivers-files 0.3.0

- Every error has the core's `kind`.
- `index` stores a CSV or TSV file as JSONL, as the core does: a quoted field may hold line breaks, and any `encoding` works.
- `read` and `rows` leave out a UTF-8 byte order mark at the start of a CSV or TSV file, and lines of spaces, as `index` does.
- A new file gets the mode of a normal new file under the umask, and a file that is replaced keeps its mode. A write through a symbolic link writes to its target.
- `list("folder/**")` gives the files at any depth on every Python version. JSONL may start with a UTF-8 byte order mark.
- A row whose only cell is spaces is refused in CSV: a reader would skip it.

### skein-drivers-model 0.3.0

- Every error has the core's `kind`; a refusal is a `ModelRefusal`; a `Retry-After` header becomes `retry_after_s`.
- The core tries a call again after a rate limit, a timeout or an unavailable service (`call_retries`, 3 by default). The SDKs' own retries stay off.
- `docs/model.md`: a model per step. The OpenAI classes are marked "not tested live". `make live` runs the live tests.
- For compatible servers: `base_url` for the Anthropic class too, and `structured_mode` (`native`, `tool`, `json`) for the OpenAI and Anthropic classes.
- `profile`: the address and the mode of twelve known servers. `skein config <binding> --probe` tries every mode of a binding.
- A setting that a model refuses, such as `temperature`, is left out and the call is tried again; `on_unsupported: fail` keeps the error. `extra_params` sends fields the driver does not know. The probe also tries the optional settings.
- **Changed:** the tokens are in the core's call record and in its metrics `input_tokens` and `output_tokens`. The metrics `model_calls`, `model_input_tokens` and `model_output_tokens` are gone; `driver_calls` counts the calls.
- `transcribe(..., segments=True)` gives the parts of the speech with their times in `Transcript.segments`: MiniMax, and OpenAI with `whisper-1`.
- `GeminiModel` (extra `gemini`): text, structured answers, images, tools and embeddings. Not tested live.
- The checks of the schema, the names, the history, the tools and the texts are in the contract's `precheck`: a fake refuses what a provider refuses, and a scripted answer must fit the schema.
- Schemas: `["string", "null"]`, `null` in an `enum`, `minimum`, `maximum`, `minLength` and `maxLength`. The limits are not sent; the driver checks the answer against them.
- An error that a server sends with status 200, an answer without content and a web page in place of the API are a `DriverError` with the right kind.
- A refused setting is remembered for the run only once the call works without it. A message about a wrong value or a schema does not count.
- OpenAI: content that the filter blocks is a `refusal`; `embed` checks the number of vectors.
- A tool call that the token limit cut is not tried again, `NaN` is not a number, and `segments=True` without segments is an error.
- Anthropic: `input_tokens` includes the cached tokens. Gemini: a GIF is refused before the call.

### skein-drivers-decide 0.1.0

- A new package: `Decide.decide` asks a decision model typed questions and gets a probability for every option. For TypeSafe, OpenAI, OpenRouter and Perplexity. Not tested live.
- An answer must have exactly the options that were asked. Wrong arguments and a confidence outside 0 to 1 are a `DriverError`.

### skein-drivers-forecast 0.1.0

- A new package: the contract `Forecast.forecast` says how a series of numbers goes on, with quantiles. It has no provider yet, because no API offers Timestral. `docs/forecast.md` shows how a project brings its own.

### skein-drivers-vectors 0.1.0

- A new package: `Vectors` keeps vectors in a SQLite file and finds the nearest ones. `SqliteVectors` uses SQLite's extension vec1 0.8, which is compiled at install.
- `make recall` (2,000 vectors of 64 numbers, 100 questions, 22 December 2026): recall@10 is 1.000 for `flat`, and 1.000 for `ann` with 16 buckets and `nprobe` 0.25.
- A file that another job holds is `unavailable`, also when the extension loads. A query with fewer than `k` hits warns and names the setting to raise.
- Names that SQLite or vec1 keep for their own tables, and values they cannot store, are refused.

### skein-drivers-s3 0.1.0

- A new package: `S3Files`, the `files` contract for `s3://bucket/key` on AWS S3 and compatible stores. An index reads the object in place, fixed by its version or its ETag. Tested with an S3 in memory, not yet with a real store.
- The source plugin for `s3://`: a run can start with `--input data=s3://bucket/key`.
- An address with `#version=` or `#etag=` cannot be written. Sets in a pattern work as in the local driver. A range answer with other bytes than asked is `unavailable`.

### skein-drivers-search 0.3.0

- Every error has the core's `kind`.
- `query(..., under=...)`: only the documents in a folder, or in one of several folders.
- `build` removes a folder that a stopped build with the same process id left.

## 0.2.0

### skein-drivers-model 0.2.0

- Features: `Model.features` and `Speech.features` list the optional features; each implementation lists the ones its provider offers, and a call that needs a missing one fails before any request (core: `Driver.features`, lint rule `L027`).
- Images as input: `images` (paths of image files) on `complete` and `structured`, for OpenAI, Anthropic and MiniMax. Type from the bytes, the providers' limits checked before any request.
- `MiniMaxModel`: MiniMax's chat models through its OpenAI-compatible endpoint: text, structured answers (one tool call) and images; no temperature.
- The `speech` driver: `Speech.transcribe` with `OpenAISpeech` and `MiniMaxSpeech`.
- Tool calling: `tools` on `complete` and `Completion.calls` (`ToolCall`), for OpenAI, Anthropic and MiniMax. One turn; no tool results go back.
- Embeddings: `Model.embed` (`Embeddings`), OpenAI only (setting `embedding_model`); Anthropic and MiniMax fail with "does not offer embeddings".
- Text to speech: `Speech.speak` (`Spoken`), for OpenAI (its endpoint shuts down on 6 January 2027) and MiniMax; settings `speak_model` and `voice`.
- New extra `minimax`.

## 0.1.0

### skein-drivers-files 0.1.0

- The `Files` contract: `read`, `rows`, `exists`, `list`, `write`, `writer`, and for large sources `index`, `slice` and `read_range`.
- `LocalFiles`: CSV, TSV, JSON (streamed with `ijson`), JSONL, YAML and text; atomic writes; settings `root`, `encoding` and `snapshot`.
- Large sources: `index` reads a list file once (record finder, offsets, copy-on-write clone or copy while reading, SHA-256), writes the core's offsets format and returns the fields of `Rows`; `slice` and `read_range` read by seeking. Memory stays flat (2.4 GB indexed with a peak of 8 MB).
- `batched` for Python 3.11.

### skein-drivers-model 0.1.0

- The `Model` contract: `complete` and `structured`, and `Completion`.
- The schema subset of `structured` (`check_schema`, `strict`, `validate`).
- `OpenAIModel` (Chat Completions) and `AnthropicModel` (Messages API, a forced tool for `structured`); error mapping to `DriverError(retryable=...)`; log records and metrics per call. The contract imports no provider SDK.

### skein-drivers-search 0.1.0

- The `Search` contract: `build` and `query`, and `Passage`.
- `LocalSearch`: passages (paragraphs, headings, sentence cuts), BM25 over words, an index of two files, no dependency beyond the core.

### Repository

- A uv workspace, `make check` (ruff, mypy, tests without network, `skein lint`, `skein docs --check`), the template and `scripts/new.py`.

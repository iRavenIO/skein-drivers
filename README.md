<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers

Drivers for [Skein](https://github.com/iRavenIO/Skein), the Python library for AI workflows in plain text: a driver is how a step of a flow reaches a file, a model, a service or a command.

```skein
FLOW: Count the open tickets

  THEN the open tickets of data/tickets.csv are counted
    AS [open]
```

```text
$ skein run flows/count.skein
flows/count.skein  1 line

ok       line 3  the open tickets of data/tickets.csv are counted          0.3 s
         [files] files
         2 of 3 tickets are open

passed   1 line in 0.3 s
         metrics: driver_calls 1, files_rows_read 3
         see it with: skein show 20261225-054432-d48b
```

## The files of this flow

`skein.toml` names the steps of the project and the driver that they use:

```toml
[use]
steps = ["steps/"]

[drivers.files]
use = "skein_drivers_files:LocalFiles"
```

`steps/tickets.py` has the step. It asks for the capability `rows` of the driver `files`, and does not know what is behind it:

```python
from skein import Result, then


@then(
    "the open tickets of {source} are counted",
    drivers={"files": ["rows"]},
    outputs={"count": int},
)
def count_open(ctx, source):
    """Count the rows whose status is open."""
    status = [row["status"] for row in ctx.drivers.files.rows(source)]
    ctx.log.info("%d of %d tickets are open", status.count("open"), len(status))
    return Result(0, outputs={"count": status.count("open")})
```

`data/tickets.csv` has the tickets:

```text
id,status
1,open
2,closed
3,open
```

## Install

You need Python 3.11 or newer and [uv](https://docs.astral.sh/uv/). Add the package of one driver to your project. It brings the core, `skein-core`:

```console
uv add skein-drivers-files
```

The other packages install the same way, several at once if you like:

```console
uv add skein-drivers-search "skein-drivers-model[openai]"
```

To run the flow at the top, put it in `flows/count.skein`, beside the three files above, and run `uv run skein run flows/count.skein`.

## The packages

A driver has a contract (what it can do) and implementations (how).

| Package | Contract | Implementations | Docs |
|---|---|---|---|
| `skein-drivers-files` | `Files`: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text | `LocalFiles` | [docs/files.md](docs/files.md) |
| `skein-drivers-model` | `Model`: text and structured answers from a chat model, embeddings | `OpenAIModel`, `LocalModel` (a server without a key), `AnthropicModel`, `GeminiModel`, `MiniMaxModel` | [docs/model.md](docs/model.md) |
| `skein-drivers-model` | `Speech`: text to audio and audio to text | `OpenAISpeech`, `MiniMaxSpeech` | [docs/speech.md](docs/speech.md) |
| `skein-drivers-search` | `Search`: the passages of a set of documents that best match a text | `LocalSearch` (BM25) | [docs/search.md](docs/search.md) |
| `skein-drivers-decide` | `Decide`: typed questions about a state, answered with probabilities | `TypeSafeDecide`, `OpenAIDecide`, `OpenRouterDecide`, `PerplexityDecide` | [docs/decide.md](docs/decide.md) |
| `skein-drivers-agent` | `Agent`: start an agent, ask how it stands, answer it, stop it | `CommandAgent`, `ScriptedAgent` | [docs/agent.md](docs/agent.md) |
| `skein-drivers-forecast` | `Forecast`: how a series of numbers goes on, with quantiles | `LocalForecast`: Timestral on your own machine, with `skein-drivers-local` | [docs/forecast.md](docs/forecast.md) |
| `skein-drivers-vectors` | `Vectors`: vectors in a file, and the nearest ones to a vector | `SqliteVectors` (SQLite with vec1) | [docs/vectors.md](docs/vectors.md) |
| `skein-drivers-sql` | `Sql`: ask a SQL database and change it | none yet: a scripted fake and a test suite | [docs/sql.md](docs/sql.md) |
| `skein-drivers-queue` | `Queue`: send messages, take those that are there, and confirm them | none yet: a scripted fake and a test suite | [docs/queue.md](docs/queue.md) |
| `skein-drivers-s3` | `Files` (of `skein-drivers-files`) for `s3://` addresses | `S3Files`: AWS S3 and compatible stores | [docs/s3.md](docs/s3.md) |
| `skein-drivers-openapi` | none: a library for drivers made from an OpenAPI description | | [docs/openapi.md](docs/openapi.md) |
| `skein-drivers-http` | `Http`: one request to any REST API, with a capability for each method | `HttpApi` | [docs/http.md](docs/http.md) |
| `skein-drivers-graphql` | `GraphQL`: queries and mutations of any GraphQL API | `GraphQLApi` | [docs/graphql.md](docs/graphql.md) |
| `skein-drivers-github` | `GitHub`: every operation of the GitHub API, and GraphQL | `GitHubApi` | [docs/github.md](docs/github.md) |
| `skein-drivers-gitlab` | `GitLab`: every operation of the GitLab API, and GraphQL | `GitLabApi` | [docs/gitlab.md](docs/gitlab.md) |
| `skein-drivers-jira` | `Jira`: every operation of the Jira Cloud platform API | `JiraApi` | [docs/jira.md](docs/jira.md) |
| `skein-drivers-bitbucket` | `Bitbucket`: every operation of the Bitbucket Cloud API | `BitbucketApi` | [docs/bitbucket.md](docs/bitbucket.md) |
| `skein-drivers-youtrack` | `YouTrack`: issues, comments, commands and articles | `YouTrackApi` | [docs/youtrack.md](docs/youtrack.md) |
| `skein-drivers-confluence` | `Confluence`: every operation of version 2 of the Confluence Cloud API | `ConfluenceApi` | [docs/confluence.md](docs/confluence.md) |
| `skein-drivers-notion` | `Notion`: every operation of the Notion API | `NotionApi` | [docs/notion.md](docs/notion.md) |
| `skein-drivers-gitea` | `Gitea`: every operation of the Gitea API, for Gitea and Forgejo | `GiteaApi` | [docs/gitea.md](docs/gitea.md) |
| `skein-drivers-sonarqube` | `SonarQube`: the quality gate, issues and measures | `SonarQubeApi` | [docs/sonarqube.md](docs/sonarqube.md) |
| `skein-drivers-sentry` | `Sentry`: every operation of the public Sentry API | `SentryApi` | [docs/sentry.md](docs/sentry.md) |
| `skein-drivers-discord` | `Discord`: post and read messages, and every other operation | `DiscordApi` | [docs/discord.md](docs/discord.md) |
| `skein-drivers-mattermost` | `Mattermost`: post and read messages, and upload files | `MattermostApi` | [docs/mattermost.md](docs/mattermost.md) |
| `skein-drivers-argo-workflows` | `ArgoWorkflows`: workflows and templates of an Argo server | `ArgoWorkflowsApi` | [docs/argo-workflows.md](docs/argo-workflows.md) |
| `skein-drivers-argo-cd` | `ArgoCd`: applications and their sync | `ArgoCdApi` | [docs/argo-cd.md](docs/argo-cd.md) |
| `skein-drivers-snyk` | `Snyk`: every operation of the Snyk REST API | `SnykApi` | [docs/snyk.md](docs/snyk.md) |
| `skein-drivers-azure-devops` | `AzureDevops`: Git, work items and pipelines | `AzureDevopsApi` | [docs/azure-devops.md](docs/azure-devops.md) |
| `skein-drivers-slack` | `Slack`: send messages and files, read channels, and call any other method | `SlackApi` | [docs/slack.md](docs/slack.md) |
| `skein-drivers-linear` | `Linear`: read, open and change issues and comments, and GraphQL | `LinearApi` | [docs/linear.md](docs/linear.md) |
| `skein-drivers-jenkins` | `Jenkins`: start, watch and stop builds, and read any page | `JenkinsApi` | [docs/jenkins.md](docs/jenkins.md) |
| `skein-drivers-oci` | `Oci`: read, tag and remove the images of a container registry | `OciApi` | [docs/oci.md](docs/oci.md) |
| `skein-drivers-artifactory` | `Artifactory`: files, their properties and a search | `ArtifactoryApi` | [docs/artifactory.md](docs/artifactory.md) |
| `skein-drivers-nexus` | `Nexus`: search, store and remove components | `NexusApi` | [docs/nexus.md](docs/nexus.md) |
| `skein-drivers-teams` | `Teams`: post to a channel and read it | `TeamsApi` | [docs/teams.md](docs/teams.md) |
| `skein-drivers-telegram` | `Telegram`: send messages and files with a bot, and read what it got | `TelegramApi` | [docs/telegram.md](docs/telegram.md) |
| `skein-drivers-shell` | `Shell`: run a command that the project allows | `LocalShell` | [docs/shell.md](docs/shell.md) |
| `skein-drivers-email` | `Email`: send a message | `SmtpEmail` | [docs/email.md](docs/email.md) |
| `skein-drivers-mcp` | `Mcp`: the tools of any MCP server | `McpClient` | [docs/mcp.md](docs/mcp.md) |
| `skein-drivers-local` | none: a model server that runs beside a run | `ModelServer`, a service | [docs/local.md](docs/local.md) |

Two packages also write the files that start the flows of a project: `gitlab-ci` in `skein-drivers-gitlab` ([how](docs/gitlab.md#start-flows-from-gitlab-ci)) and `github-actions` in `skein-drivers-github` ([how](docs/github.md#start-flows-from-github-actions)).

Status: version 0.6.0 of the repository. `agent` at 0.1.0, `forecast` at 0.2.3, `model` at 0.6.0, `openapi` at 0.9.0, `queue` and `sql` at 0.1.1, `files` and `search` at 0.3.4, `decide`, `s3` and `vectors` at 0.1.4, `email`, `github`, `gitlab`, `graphql`, `http`, `jira`, `local`, `mcp` and `slack` at 0.1.3, and all others at 0.1.2 (see [CHANGELOG.md](CHANGELOG.md)).

What was tried against a real service:

| Tried | Drivers |
|---|---|
| yes | `AnthropicModel`, MiniMax (`MiniMaxModel`, `MiniMaxSpeech`), `S3Files` with a local MinIO |
| no: tested without network, against a server on one machine | `bitbucket`, `youtrack`, `confluence`, `notion`, `argo_workflows`, `argo_cd`, `snyk`, `azure_devops` |
| only reading, without a token | `github`, `gitlab`, `jira`. For `slack` only that it refuses a wrong token |
| no: tested without network, with answers in the shape of the documentation | OpenAI, Gemini, the decision services, `email`, `linear`, `jenkins`, `telegram`, `oci`, `artifactory`, `nexus`, `teams` |
| no: tested against servers and commands on one machine | `http`, `graphql`, `shell`, `mcp`, `gitea`, `sonarqube`, `sentry`, `discord`, `mattermost` |
| no: tested with stand-ins | the model server, for Ollama and Timestral |

The files of the trigger writers did not run on GitHub or in a real GitLab. Linux was not tried.

**Drivers do the data work.** Every read and write of data happens in a driver, called by a step, inside a job that runs on a worker, wherever that worker is. The Skein engine only sends jobs and decides what runs next; it never opens a data file ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#the-engine-writes-no-data)).

To add a driver, read [CONTRIBUTING.md](CONTRIBUTING.md). `skein lint`, a part of `make check`, checks every package against the core's interface 1.

## Using a driver

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"

[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"

[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

```yaml
# config/drivers/model.yaml
model: <the model name>
```

```console
export SKEIN_DRIVERS__MODEL__API_KEY=...     # secrets come only from the environment
skein config model                           # where each setting came from
```

How settings and the run log work: [Skein docs/17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md).

## Work on this repository

In a clone of this repository (the core comes from GitHub, pinned by `uv.lock`):

```console
uv sync --all-extras
make check                       # ruff, mypy, tests without network, skein lint, wiki up to date
uv run pytest -m live -q         # real APIs; needs the keys (see docs/model.md); never run by `make check`
uv run pytest packages/files/tests/test_index.py -m slow -s    # indexes 2.4 GB; about 3 minutes
```

## The directories

| Directory | What is in it |
|---|---|
| [packages/](packages/README.md) | the driver packages, the library `openapi` and the model server `local` |
| [docs/](docs/README.md) | one page per driver, the layout of the repository and the decisions |
| [wiki/](wiki/Home.md) | one generated page per driver: its capabilities and settings |
| [templates/](templates/README.md) | the two example packages that a new driver starts from |
| [scripts/](scripts/README.md) | `new.py` (a new package), `readme.py` (runs the flow of a README), `facts.py` (cuts a description to its facts) and `recall.py` (measures the recall of `vectors`) |
| [tests/](tests/README.md) | checks of the whole repository: versions, sources, the template, the READMEs and the logo |

## Documents

Start with the page of the driver you need, in the column "Docs" of [the packages](#the-packages). Then read [docs/providers.md](docs/providers.md) (what each provider can do), [docs/layout.md](docs/layout.md) (the repository) or [docs/DECISIONS.md](docs/DECISIONS.md) (each decision with its reason). For a problem, see [the questions people ask](docs/questions.md).

## License

Apache 2.0

The iRaven raven mark was drawn for iRaven. © iRaven. It is not covered by the Apache licence of the code.

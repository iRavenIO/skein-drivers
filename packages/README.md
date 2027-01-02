# packages/

The driver packages. Each folder is a Python package of its own, with its own version, that a Skein project installs by itself.

| Folder | What it gives a project |
|---|---|
| [files/](files/README.md) | read, stream, write and list files on the disk |
| [model/](model/README.md) | chat models and embeddings (`model`), and speech (`speech`) |
| [search/](search/README.md) | search in a set of documents by words |
| [decide/](decide/README.md) | typed questions, answered with probabilities |
| [agent/](agent/README.md) | hand work to an agent and come back for the result |
| [forecast/](forecast/README.md) | how a series of numbers goes on, from a model on your own machine |
| [vectors/](vectors/README.md) | store vectors in a SQLite file and find the nearest ones |
| [sql/](sql/README.md) | the contract of the SQL databases; no database yet |
| [queue/](queue/README.md) | the contract of the message queues; no product yet |
| [s3/](s3/README.md) | the `files` driver for `s3://` addresses |
| [openapi/](openapi/README.md) | what drivers made from an OpenAPI description share; a library, not a driver |
| [http/](http/README.md) | requests to any REST API |
| [graphql/](graphql/README.md) | queries and mutations of any GraphQL API |
| [github/](github/README.md) | every operation of the GitHub API, and GraphQL |
| [gitlab/](gitlab/README.md) | every operation of the GitLab API, and GraphQL |
| [jira/](jira/README.md) | every operation of the Jira Cloud platform API |
| [slack/](slack/README.md) | messages, files and channels of Slack |
| [telegram/](telegram/README.md) | a bot of Telegram: messages and files |
| [jenkins/](jenkins/README.md) | jobs and builds of a Jenkins server |
| [oci/](oci/README.md) | images of a container registry |
| [artifactory/](artifactory/README.md) | files and properties of JFrog Artifactory |
| [nexus/](nexus/README.md) | components of Sonatype Nexus Repository |
| [teams/](teams/README.md) | channels of Microsoft Teams |
| [linear/](linear/README.md) | issues and comments of Linear |
| [argo_cd/](argo_cd/README.md) | every operation of the Argo CD API |
| [argo_workflows/](argo_workflows/README.md) | every operation of the Argo Workflows API |
| [azure_devops/](azure_devops/README.md) | Git, work items and pipelines of Azure DevOps |
| [bitbucket/](bitbucket/README.md) | every operation of the Bitbucket API |
| [confluence/](confluence/README.md) | pages and spaces of Confluence |
| [discord/](discord/README.md) | messages of Discord, and the rest of its API |
| [gitea/](gitea/README.md) | every operation of the Gitea API, for Gitea and Forgejo |
| [mattermost/](mattermost/README.md) | messages of a Mattermost server |
| [notion/](notion/README.md) | pages and databases of Notion |
| [sentry/](sentry/README.md) | issues and releases of Sentry, and the rest of its API |
| [snyk/](snyk/README.md) | every operation of the Snyk REST API |
| [sonarqube/](sonarqube/README.md) | quality gate, issues and measures of SonarQube |
| [youtrack/](youtrack/README.md) | issues and articles of YouTrack |
| [shell/](shell/README.md) | commands that the project allows |
| [email/](email/README.md) | send email over SMTP |
| [mcp/](mcp/README.md) | the tools of any MCP server |
| [local/](local/README.md) | a model server beside a run, for models on your own machine; a library with a service, not a driver |

Every folder has the same shape: `src/` (the code), `tests/`, `fixtures/` (example answers for a fake of the driver), `pyproject.toml` and a `README.md` that shows how to use it.

## Rules

- A package imports `skein` and its own dependencies. It imports another driver package only when it implements the contract of that one: `s3` builds on `files`. `openapi` is a library that generated drivers, `http`, `graphql` and `slack` import; it is no driver.
- The code of a provider's SDK stays in one module, so the contract works without it.
- `skein lint` checks these rules.

## Test

In the root of the repository:

```console
uv sync --all-extras
uv run pytest packages/files -q      # one package
uv run skein lint packages/*
```

To add a package, start with `uv run python scripts/new.py driver <name>` and read [CONTRIBUTING.md](../CONTRIBUTING.md).

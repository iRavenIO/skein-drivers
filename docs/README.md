# `docs`

The written specification of the drivers: one document for each driver, and documents about the repository. The rules that all drivers share are in the core's documents [08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md) and [17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md).

## Contents

| File | What it is |
|---|---|
| [questions.md](questions.md) | Questions that people ask, each with a short answer |
| [files.md](files.md) | The `files` driver |
| [model.md](model.md) | The `model` driver |
| [speech.md](speech.md) | The `speech` driver, in the same package as `model` |
| [providers.md](providers.md) | What each model provider offers |
| [search.md](search.md) | The `search` driver |
| [decide.md](decide.md) | The `decide` driver |
| [agent.md](agent.md) | The `agent` driver |
| [forecast.md](forecast.md) | The `forecast` driver |
| [vectors.md](vectors.md) | The `vectors` driver |
| [sql.md](sql.md) | The `sql` contract |
| [queue.md](queue.md) | The `queue` contract |
| [s3.md](s3.md) | `files` on S3 and compatible stores |
| [oci.md](oci.md) | The `oci` driver |
| [artifactory.md](artifactory.md) | The `artifactory` driver |
| [nexus.md](nexus.md) | The `nexus` driver |
| [teams.md](teams.md) | The `teams` driver |
| [openapi.md](openapi.md) | Drivers made from an OpenAPI description |
| [http.md](http.md) | The `http` driver |
| [graphql.md](graphql.md) | The `graphql` driver |
| [github.md](github.md) | The `github` driver |
| [gitlab.md](gitlab.md) | The `gitlab` driver |
| [jira.md](jira.md) | The `jira` driver |
| [gitea.md](gitea.md) | The `gitea` driver |
| [sonarqube.md](sonarqube.md) | The `sonarqube` driver |
| [sentry.md](sentry.md) | The `sentry` driver |
| [discord.md](discord.md) | The `discord` driver |
| [mattermost.md](mattermost.md) | The `mattermost` driver |
| [slack.md](slack.md) | The `slack` driver |
| [telegram.md](telegram.md) | The `telegram` driver |
| [jenkins.md](jenkins.md) | The `jenkins` driver |
| [linear.md](linear.md) | The `linear` driver |
| [argo-cd.md](argo-cd.md) | The `argo_cd` driver |
| [argo-workflows.md](argo-workflows.md) | The `argo_workflows` driver |
| [azure-devops.md](azure-devops.md) | The `azure_devops` driver |
| [bitbucket.md](bitbucket.md) | The `bitbucket` driver |
| [confluence.md](confluence.md) | The `confluence` driver |
| [notion.md](notion.md) | The `notion` driver |
| [snyk.md](snyk.md) | The `snyk` driver |
| [youtrack.md](youtrack.md) | The `youtrack` driver |
| [shell.md](shell.md) | The `shell` driver |
| [email.md](email.md) | The `email` driver |
| [mcp.md](mcp.md) | The `mcp` driver |
| [local.md](local.md) | Models on your own machine: the service `ModelServer` |
| [layout.md](layout.md) | Repository layout, packaging and checks |
| [foreign-files.md](foreign-files.md) | The files that came from others, and their licences |
| [logo/](logo/README.md) | The logo, for light and for dark |
| [DECISIONS.md](DECISIONS.md) | Decisions: the question and the answer with its reason |

## How to use it

Read the document of the driver you need. To find where an error kind or a setting is described:

```console
grep -n "structured_mode" docs/*.md
```

## Dependencies

- Module docstrings in `packages/*/src` point to these files by name and section.
- The pages in [wiki/](../wiki/Home.md) are generated from the code by `skein docs`, not from these files.

## Rules here

- The documents are the specification: if code and a document disagree, fix the code, or record the decision in `DECISIONS.md`.
- Never put a key or another secret in a document.

## Test

`tests/test_indexes.py` checks that the table above names every document, and `tests/test_driver_settings.py` reads the TOML blocks. The code that the documents describe is tested with:

```console
uv run pytest packages/files tests/test_indexes.py tests/test_driver_settings.py -q
```

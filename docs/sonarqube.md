# The `sonarqube` driver

Package `skein-drivers-sonarqube`, import `skein_drivers_sonarqube`. It reads the quality gate, the issues and the measures of a project on SonarQube Server or SonarQube Cloud, and answers to issues. It has a raw call for the rest.

The contract is written by hand. Sonar publishes [OpenAPI descriptions](https://api-docs.sonarsource.com/), but states no licence that allows a copy in this repository, so none is in `vendor/` and nothing is generated. The requests, pages and errors are those of [openapi.md](openapi.md).

## Use it

```toml
# skein.toml
[drivers.sonarqube]
use = "skein_drivers_sonarqube:SonarQubeApi"
```

```yaml
# config/drivers/sonarqube.yaml
base_url: https://sonarqube.example.com   # the Cloud: https://sonarcloud.io
```

A [token](https://docs.sonarsource.com/sonarqube-server/extension-guide/web-api) comes from the environment: `SKEIN_DRIVERS__SONARQUBE__TOKEN`. It is sent as `bearer`.

```python
from skein import Result, given


@given(
    "the quality gate of {project}",
    drivers={"sonarqube": ["api_qualitygates_project_status"]},
    outputs={"gate": str},
)
def quality_gate(ctx, project):
    """OK or ERROR."""
    found = ctx.drivers.sonarqube.api_qualitygates_project_status(projectKey=project)
    return Result(0, outputs={"gate": found["projectStatus"]["status"]})
```

For a test, `use = "skein_drivers_sonarqube:ScriptedSonarQube"` answers from `packages/sonarqube/fixtures/` without a request.

## Capabilities

| Capability | Flag | What it does |
|---|---|---|
| `api_qualitygates_project_status` | `read_only` | the quality gate of a project |
| `api_issues_search` | `read_only` | issues, all pages |
| `api_measures_component` | `read_only` | measures, such as the coverage |
| `api_hotspots_search` | `read_only` | security hotspots, all pages |
| `api_ce_task` | `read_only` | whether an analysis is finished |
| `api_issues_add_comment` | none | a comment on an issue |
| `api_issues_do_transition` | none | mark an issue as accepted or as a false alarm |

A list of names, such as `metricKeys`, is sent as one text with commas.

## Server and Cloud

The paths are the same. Some names of arguments differ:

| What | Server | Cloud |
|---|---|---|
| the project of a search for issues | `components` | `componentKeys`, with `organization` |
| the project of a search for hotspots | `project` | `projectKey` |

## Pages

A search has pages with `p` and `ps`, at most 500 entries each. The driver reads all pages. SonarQube gives at most 10,000 entries for one search. The driver then stops and warns; ask for less, for example by file, by rule or by date. This number is not in the descriptions and was not tried.

## Raw calls

`api_get` reaches any address that reads, and `/api/webservices/list` names what your server has. `api_post` takes its values in `params` for version 1. `api_put`, `api_delete` and `api_patch`, and a `body` in JSON, are for version 2.

`/api/settings/generate_secret_key` is a `GET` that makes a new key and stores nothing. Its answer is a secret, and it would stand in the record of the call, so do not call it from a step.

## Answers

A new user token or secret key in the answer of a raw call is told to Skein, so records hide it. A search warns when fewer entries were read than it found, or when it names no total. The `components`, `rules` and `users` of all pages are joined, each once.

## Tried live

Nothing was tried against a server.

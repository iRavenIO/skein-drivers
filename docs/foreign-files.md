# Files that came from others

The code of this repository is Apache-2.0. Some drivers are made from the description that a service publishes of its own API, and one driver compiles a file of SQLite. This page says where each file came from and under which licence it stands here. `vendor/VERSION` of each package has the address, the day and the checksum.

## Copied as they are

| Package | From | Licence |
|---|---|---|
| `argo_cd` | Argo CD v3.6.7 | Apache-2.0 |
| `argo_workflows` | Argo Workflows v4.1.8 | Apache-2.0 |
| `azure_devops` | Microsoft Docs, `vsts-rest-api-specs` | MIT, in `vendor/LICENSE` |
| `discord` | Discord, `discord-api-spec` | MIT, in `vendor/LICENSE` |
| `gitea` | Gitea | MIT, in `vendor/LICENSE` |
| `github` | GitHub, `rest-api-description` | MIT, in `vendor/LICENSE` |
| `jira` | Atlassian, Jira Cloud | Apache-2.0, named in the file |
| `linear` (tests only) | Linear, the schema of its API | MIT, in `tests/data/vendor/LICENSE` |
| `vectors` | SQLite 3.55.0: `vec1.c` and two headers | public domain, in `vendor/LICENSE` |

Each file of `azure_devops` also names "Microsoft Software License Terms". Its link leads to no such terms, so the MIT licence of the repository counts here.

## Cut to facts

The descriptions of these services name no licence, or one that does not fit into an Apache-2.0 repository. So no copy of them is here. `vendor/` holds what [scripts/facts.py](../scripts/facts.py) leaves: paths, methods, names, titles of the operations and types. All descriptions, examples and notes of the service are gone.

| Package | From | What the source says |
|---|---|---|
| `bitbucket` | Atlassian, Bitbucket Cloud | names no licence |
| `confluence` | Atlassian, Confluence Cloud | names no licence |
| `notion` | Notion | names no licence |
| `snyk` | Snyk | names no licence |
| `gitlab` | GitLab | CC BY-SA 4.0 |
| `sentry` | Sentry, `sentry-api-schema` | FSL-1.1-Apache-2.0 |

For a new version, take the file from the address in `vendor/VERSION`, run `uv run python scripts/facts.py <file> packages/<name>/vendor/<file>`, then run the generator as the page of the package says.

## Written by hand

The descriptions of Mattermost, Nexus, SonarQube and YouTrack may not be copied, so these drivers are written by hand and nothing of them is here.

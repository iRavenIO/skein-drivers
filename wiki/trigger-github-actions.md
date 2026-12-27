# Trigger `github-actions`

Write the workflows of GitHub Actions that start the flows of a project.

Each flow that a pull request, a failed workflow run or a schedule starts gets a file of its
own, `.github/workflows/skein-<flow>.yml`. GitHub runs a schedule, and a workflow that follows
another one, only when the file is on the default branch.

Package `skein-drivers-github` · group `skein.triggers` · interface 1

## Use

Every installed writer is asked for the `START` lines of a project.

Install: `uv add "skein-drivers-github @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/github"`

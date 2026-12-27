# Trigger `gitlab-ci`

Write the jobs of GitLab CI that start the flows of a project.

One file, `.gitlab/skein.gitlab-ci.yml`, has a job for each flow that a merge request, a failed
pipeline or a schedule starts. The project includes it in its `.gitlab-ci.yml`. A person makes
each schedule in GitLab, and sets the secrets; the file says which.

Package `skein-drivers-gitlab` · group `skein.triggers` · interface 1

## Use

Every installed writer is asked for the `START` lines of a project.

Install: `uv add "skein-drivers-gitlab @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/gitlab"`

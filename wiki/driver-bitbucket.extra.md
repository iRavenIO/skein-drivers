## How to use

```toml
# skein.toml
[drivers.bitbucket]
use = "skein_drivers_bitbucket:BitbucketApi"
```

The token comes from the environment: `SKEIN_DRIVERS__BITBUCKET__TOKEN`. Other ways to log in, files, pages and flags: [docs/bitbucket.md](../docs/bitbucket.md).

`post_repositories_hooks` and `post_repositories_pipelines_config_runners` have no body, because Atlassian's description gives none. Send one with `api_post`, such as `api_post("/repositories/{workspace}/{repo_slug}/hooks", body={...})`.

## How to use

```toml
# skein.toml
[drivers.jira]
use = "skein_drivers_jira:JiraApi"
```

```yaml
# config/drivers/jira.yaml
base_url: https://your-site.atlassian.net
email: you@example.com
```

The API token comes from the environment: `SKEIN_DRIVERS__JIRA__TOKEN`. Other ways to log in, long texts, pages and what is not here: [docs/jira.md](../docs/jira.md).

## How to use

```toml
# skein.toml
[drivers.confluence]
use = "skein_drivers_confluence:ConfluenceApi"
```

`config/drivers/confluence.yaml` has the settings of the driver:

```yaml
base_url: "https://your-site.atlassian.net"
email: "you@example.com"
```

The API token comes from the environment: `SKEIN_DRIVERS__CONFLUENCE__TOKEN`. Texts, pages, version 1 and flags: [docs/confluence.md](../docs/confluence.md).

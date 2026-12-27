## How to use

```toml
# skein.toml
[drivers.slack]
use = "skein_drivers_slack:SlackApi"
```

The token of the app comes from the environment: `SKEIN_DRIVERS__SLACK__TOKEN`. The scopes it needs, text from outside, uploads, pages and errors: [docs/slack.md](../docs/slack.md).

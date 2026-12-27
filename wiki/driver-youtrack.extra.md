## How to use

```toml
# skein.toml
[drivers.youtrack]
use = "skein_drivers_youtrack:YouTrackApi"
```

`config/drivers/youtrack.yaml` has the settings of the driver:

```yaml
base_url: "https://example.youtrack.cloud"
```

The permanent token comes from the environment: `SKEIN_DRIVERS__YOUTRACK__TOKEN`. Ask for `fields`, or an answer holds only `id` and `$type`. More: [docs/youtrack.md](../docs/youtrack.md).

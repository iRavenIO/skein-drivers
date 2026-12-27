## How to use

```toml
# skein.toml
[drivers.shell]
use = "skein_drivers_shell:LocalShell"
```

```yaml
# config/drivers/shell.yaml
allow_run: [make]
env: [PATH, HOME]
```

Read what a list allows before you fill it: [docs/shell.md](../docs/shell.md#what-may-run).

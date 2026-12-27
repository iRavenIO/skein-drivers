## How to use

```toml
# skein.toml
[drivers.decide]
use = "skein_drivers_decide.typesafe:TypeSafeDecide"
```

```yaml
# config/drivers/decide.yaml
model: jev-latest
```

The key comes from the environment: `SKEIN_DRIVERS__DECIDE__API_KEY`. Questions, answers and providers: [docs/decide.md](../docs/decide.md).

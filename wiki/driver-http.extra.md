## How to use

```toml
# skein.toml
[drivers.http]
use = "skein_drivers_http:HttpApi"
```

```yaml
# config/drivers/http.yaml
base_url: https://api.example.com/v1
```

The token comes from the environment: `SKEIN_DRIVERS__HTTP__TOKEN`. Addresses, hosts and errors: [docs/http.md](../docs/http.md).

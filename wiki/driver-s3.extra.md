## How to use

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_s3:S3Files"

[sources.s3]
binding = "files"
```

The key comes from the environment: `SKEIN_DRIVERS__FILES__ACCESS_KEY_ID` and `SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY`. Settings, versions, errors and stores: [docs/s3.md](../docs/s3.md).

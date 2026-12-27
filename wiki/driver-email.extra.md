## How to use

```toml
# skein.toml
[drivers.email]
use = "skein_drivers_email:SmtpEmail"
```

```yaml
# config/drivers/email.yaml
host: smtp.example.com
username: support
from_address: Support <support@example.com>
```

The password comes from the environment: `SKEIN_DRIVERS__EMAIL__PASSWORD`. Addresses, security and errors: [docs/email.md](../docs/email.md).

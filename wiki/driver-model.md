# Driver `model`

Echo text back. Replace this with what your driver does.

Package `skein-drivers-model` · interface 0

## Capabilities

### `echo(text: str) -> str`

The text, with the configured prefix in front.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

### `LocalModel`

Echoes in-process.

```toml
[drivers.model]
use = "skein_drivers_model.local:LocalModel"
```

Install: `pip install skein-drivers-model`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `prefix` | str | "" | no | Text put in front of every answer. | `prefix` | `SKEIN_DRIVERS__MODEL__PREFIX` |

## Example fake script

```yaml
# A fake script for the Model contract: scripted answers, no I/O.
answers:
  echo:
    $sequence:
      - "hello"
      - "again"
```

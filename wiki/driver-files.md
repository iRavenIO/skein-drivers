# Driver `files`

Echo text back. Replace this with what your driver does.

Package `skein-drivers-files` · interface 0

## Capabilities

### `echo(text: str) -> str`

The text, with the configured prefix in front.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

### `LocalFiles`

Echoes in-process.

```toml
[drivers.files]
use = "skein_drivers_files.local:LocalFiles"
```

Install: `pip install skein-drivers-files`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `prefix` | str | "" | no | Text put in front of every answer. | `prefix` | `SKEIN_DRIVERS__FILES__PREFIX` |

## Example fake script

```yaml
# A fake script for the Files contract: scripted answers, no I/O.
answers:
  echo:
    $sequence:
      - "hello"
      - "again"
```

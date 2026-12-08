# skein-drivers

Driver packages for [Skein](https://github.com/iRavenIO/Skein). A driver is how a step reaches the outside world: a contract (what it can do) and implementations (how).

| Package | Contract | Implementations | Docs |
|---|---|---|---|
| `skein-drivers-files` | `Files`: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text | `LocalFiles` | [docs/files.md](docs/files.md) |
| `skein-drivers-model` | `Model`: text and structured answers from a chat model | `OpenAIModel`, `AnthropicModel` | [docs/model.md](docs/model.md) |

Status: planned. See [tasks/](tasks/README.md).

- One page per driver: [wiki/](wiki/Home.md).
- Adding a driver: [CONTRIBUTING.md](CONTRIBUTING.md). Every package is checked against the core's interface 0 by `skein lint` in CI.

## Using a driver

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"

[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"
```

```yaml
# config/drivers/model.yaml
model: <the model name>
```

```console
export SKEIN_DRIVERS__MODEL__API_KEY=...     # secrets come only from the environment
skein config model                           # where each setting came from
```

How settings and the run log work: [Skein docs/17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md).

## License

Apache 2.0

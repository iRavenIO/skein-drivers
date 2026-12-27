# `skein_drivers_local`

The importable code of [`skein-drivers-local`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [server.py](server.py) | `ModelServer`: the service, its settings, and the list of runners |
| [runner.py](runner.py) | `Runner`: what a runner must do |
| [ollama.py](ollama.py) | `OllamaRunner`: finds or starts an Ollama, pulls and loads the model |
| [relay.py](relay.py) | `Relay`: passes connections on to an Ollama that runs already |
| [transformers.py](transformers.py) | `TransformersRunner`: downloads and loads a model of Hugging Face, and serves the API of `LocalForecast` |
| [timestral.py](timestral.py) | `Timestral`: the words of the `forecast` contract in those of Mistral's package |
| `py.typed` | Says that the package ships type hints |

## Dependencies

It needs the core. It imports no driver: a binding names `LocalModel` of `skein-drivers-model` or `LocalForecast` of `skein-drivers-forecast` as text, and the extras `ollama` and `transformers` bring those packages. A project names it in `skein.toml`. No other package imports it.

## Rules here

- The module of a runner imports nothing heavy at the top. A machine that only plans a run loads it to check the settings.
- The contract follows from the settings alone, because the core asks for it before the service starts.
- A binding holds no secret: the core writes it into the run folder.
- `library = true`: a service is named by `use` in `skein.toml`, so the package registers no entry point.

## Test

```console
uv run pytest packages/local -q
```

See [docs/local.md](../../../../docs/local.md).

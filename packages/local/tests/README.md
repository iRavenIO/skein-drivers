# `packages/local/tests`

The tests of [`skein-drivers-local`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_server.py](test_server.py) | The core's contract suite for services over `ModelServer`, and its settings |
| [test_faults.py](test_faults.py) | Requests and answers that are no use |
| [test_ollama.py](test_ollama.py) | The runner `ollama`: the contract suite with an Ollama that it starts and with one that runs, a flow, the variable `OLLAMA_HOST`, a fake in its place, the model, the revision, failures |
| [test_live_ollama.py](test_live_ollama.py) | Live: a real Ollama and a small model (271 MB) |
| [test_transformers.py](test_transformers.py) | The runner `transformers`: the contract suite, a flow, a token and a proxy for the download, a fake in its place, the server, the download, failures |
| [test_timestral_package.py](test_timestral_package.py) | The real package `timestral` with a tiny model of random weights; skipped where the package is not installed |
| [test_live_timestral.py](test_live_timestral.py) | Live: the real Timestral-5M (21 MB) |
| [fake_ollama.py](fake_ollama.py) | The stand-in for the command `ollama` and its server |
| `stand_ins/` | The stand-in for the package `timestral`, without PyTorch |
| `project/` | The Skein project that the flow tests run |
| [local_runners.py](local_runners.py) | `EchoServer`, a model server with a runner made for the tests. `pythonpath` in the root `pyproject.toml` makes it importable, also for the process of the service |

## Rules here

- No network: every server listens on 127.0.0.1, on a port that is free.
- No model is downloaded and no program is installed, except by a test marked `live`.
- A test gives `ollama_host` or `OLLAMA_HOST`, or puts the stand-in first on the `PATH`, so that it never finds a real Ollama.

## Test

```console
uv run pytest packages/local -q
```

Do not install `timestral` in the development environment: the tests of `test_transformers.py` that start a service then fail. The process of a service looks in the folder where the core is installed first, and finds the real package there and not the stand-in. `uv sync --all-extras` removes it again.

With the real package `timestral`, in an environment of its own (about 600 MB, no weights):

```console
uv venv /tmp/timestral
uv pip install --python /tmp/timestral/bin/python pytest packages/forecast "packages/local[transformers]" "timestral @ git+https://github.com/mistralai/timestral@a534bdbd244d64f3d9d743f46c7bf6fc330ed4ff"
PYTHONPATH=packages/local/tests /tmp/timestral/bin/python -m pytest packages/local/tests/test_timestral_package.py -q
```

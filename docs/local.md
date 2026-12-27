# Models on your own machine

Package `skein-drivers-local`, import `skein_drivers_local`. `ModelServer` is a [service of a run](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md#services-of-a-run): it starts with the run, serves one model, and stops with the run. The lines of the flow reach the model through a driver. A step does not see whether a model is local or outside.

```toml
# skein.toml
[services.assistant]
use = "skein_drivers_local:ModelServer"
ready_timeout = "30 min"     # the first start may download the model
runner = "ollama"
model = "gemma4"
```

```skein
  BACKGROUND:
    SERVE the model of this machine [assistant]

  WHEN the question {input.text} is answered
    WITH the model of this machine [assistant]
    AS [answer]
```

A line that uses the service waits until the model answers, up to `ready_timeout`. The core's default is 120 s.

## Settings

They stand in the table, in `config/services/<name>.yaml`, or in the environment as `SKEIN_SERVICES__<NAME>__<SETTING>`.

| Setting | Default | Meaning |
|---|---|---|
| `runner` | the one that fits `source` | what loads the model. Set `runner` or `source` |
| `model` | required | the name of the model, as its source writes it |
| `revision` | `""` | which version of the model. Empty is the newest one, which can change between two runs. Set it to make a run repeatable |
| `source` | the runner's own | where the model comes from |
| `cache_dir` | the usual folder of the runner | where models are kept: a whole path, or one that starts with `~/`. It must be outside the run store, so that the next run finds the model |
| `port` | `18080` | where the server listens. Two services at the same time need two ports |
| `bind` | `127.0.0.1` | the address it listens on. In a container: `0.0.0.0` |
| `device` | the runner's default | where the model runs |
| `driver` | `{}` | more settings of the driver that talks to the model, such as `max_tokens`. Not `model`, `base_url` or `api_key`: the service gives the first two, and the server wants no key |
| `ollama_host` | `OLLAMA_HOST`, else `127.0.0.1:11434` | for the runner `ollama`: where an Ollama may run already. It wins over the variable, which the service gets only when `env` names it |
| `env` | `[]` | the [variables](#variables-of-the-environment) that the service gets, by name |

Wrong settings are plan problems: nothing starts.

**The server asks nobody for a key.** With `bind = "0.0.0.0"` everybody who reaches the port can use the model.

### Variables of the environment

The core gives a service only a few variables, such as `PATH` and `HOME`. The setting `env` names the others:

```toml
[services.trend]
use = "skein_drivers_local:ModelServer"
runner = "transformers"
model = "mistralai/Timestral-5M"
env = ["HTTPS_PROXY", "HF_TOKEN:secret"]
```

| Variable | For |
|---|---|
| `OLLAMA_HOST` | the runner `ollama`: where an Ollama runs |
| `HTTPS_PROXY`, `NO_PROXY` | a download from behind a proxy: by Hugging Face's package, or by an Ollama that the service starts. One that runs already has its own |
| `HF_TOKEN:secret` | a model that Hugging Face gives only to a known account |
| `HF_HOME` | the runner `transformers`: another folder for the cache of Hugging Face |

- **Write `:secret` after the name of a secret.** The core then masks its value in the log.
- A variable in the list that is not set is a plan problem.
- An `ollama serve` that the service starts gets them too. The settings `port`, `bind` and `cache_dir` win over `OLLAMA_HOST` and `OLLAMA_MODELS` there.

## Runners

A runner loads the model and answers for it.

| Runner | Source | Models | Serves | Install |
|---|---|---|---|---|
| `ollama` | `ollama` | text and vision models of [Ollama](https://ollama.com/library) | `model` | `skein-drivers-local[ollama]`, and [Ollama](https://ollama.com/download) itself |
| `transformers` | `huggingface` | [Timestral](#timestral), for time series | `forecast` | `skein-drivers-local[transformers]`, and the package `timestral` |

### Ollama

1. The service looks for an Ollama that runs: at `ollama_host`, else at the variable `OLLAMA_HOST` when `env` names it, else at `127.0.0.1:11434`. If one answers, the service passes the connections on `port` to it. This Ollama goes on after the run. It must speak plain http.
2. If none answers, the service starts `ollama serve` on `port`. It ends with the service. `cache_dir` is its folder for models. Its cloud features are off (`OLLAMA_NO_CLOUD`), and the model stays in memory for the whole run.
3. If the model is not there, the service pulls it. The log shows how far it is.
4. It loads the model. Then the service is ready.

- **`revision`** is the digest of the model or its first characters: the column `ID` of `ollama list`. The log of each run shows it. Another digest is an error, and nothing is pulled over a model that is there.
- A name without a tag means `:latest`, as in Ollama.
- A model with the tag `cloud` is refused: it runs at Ollama and not on your machine.
- Without the command `ollama`, and without one that runs, the service fails and says so.
- `device` stays empty: Ollama chooses it.
- Lines talk to it with [`LocalModel`](model.md#a-server-without-a-key) and its profile `ollama`. A call has 600 s, because a model without a GPU is slow. Change it with `driver = {timeout_s = 60}`.

The API is the one of [Ollama's documents](https://docs.ollama.com/api) on 24 December 2026. It was tested with a stand-in for Ollama, never with a real one.

### Timestral

The runner `transformers` runs models of Hugging Face that are no chat models. The first are Mistral's [Timestral](https://github.com/mistralai/timestral) models, which say how a series of numbers goes on. They give the driver [`forecast`](forecast.md) its provider.

```console
uv add "skein-drivers-local[transformers] @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/local"
uv add "timestral @ git+https://github.com/mistralai/timestral@a534bdbd244d64f3d9d743f46c7bf6fc330ed4ff"
```

The second line is needed because Mistral's package is not on PyPI. The commit is its version 1.0.0.

```toml
[services.trend]
use = "skein_drivers_local:ModelServer"
ready_timeout = "10 min"
runner = "transformers"
model = "mistralai/Timestral-5M"
revision = "bdd20cfc15a3fea0e4cb5ccef37f8d3ca7aa335f"
```

```skein
  BACKGROUND:
    SERVE the forecasting model [trend]

  WHEN the next 14 days of {input.sales} are predicted
    WITH the forecasting model [trend]
    AS [next]
```

| Model | Download |
|---|---|
| `mistralai/Timestral-5M` | 21 MB |
| `mistralai/Timestral-28M` | 111 MB |
| `mistralai/Timestral-123M` | 490 MB |
| `mistralai/Timestral-209M` | 837 MB |

- All run without a GPU: `device` is `cpu` when it is empty. `cuda` uses a GPU.
- **`revision`** is a commit, a tag or a branch on Hugging Face. The log and `ForecastResult.model` have the commit that was used, also without the setting.
- `cache_dir` is a cache of Hugging Face; empty means its usual one. `model` can also be a whole path to a folder with `config.json` and `model.safetensors`.
- **Quantiles:** the model gives 21 of them, from 0.01 to 0.99. One between two of them is taken from the straight line between the two. One outside is an error.
- **History:** the model reads the last 32,768 values. A horizon of more than 1,024 values is forecast in parts, each from the middle values of the part before.
- A series without a negative value never gets a negative forecast.
- A number above 3.4e38 is an error: the model counts with 32 bits.
- One forecast runs at a time.
- Without the packages, the service fails and says what to install.

### The licence of Timestral

**Skein does not ship the model. The service downloads it from Hugging Face when it first runs, and the licence is then between you and Mistral.**

The package `timestral` is Apache-2.0. The model itself is not: it has a "Modified MIT" licence. In plain words, as read on 24 December 2026:

- You may use, change and pass on the model, also for business, if you keep Mistral's notice with it.
- **You have none of these rights when your company, or your employer, together with its group, had a revenue of more than 20 million US dollars in the month before.** This holds for changed versions too. You then need a commercial licence from Mistral.
- There is no warranty.

This is a summary and no legal advice. Read the [licence](https://huggingface.co/mistralai/Timestral-5M/blob/main/LICENSE) beside the model that you use.

### A runner

A package can bring one more. It subclasses `Runner` and lists it in the settings:

```python
from skein_drivers_local import ModelServer, Runner


class MyRunner(Runner):
    contract = "model"  # the driver contract that the model serves

    @classmethod
    def check(cls, config): ...          # ValueError for settings it cannot use; no I/O
    def serve(self): ...                 # load the model and answer, until the job stops
    def ready(self): ...                 # whether the model answers
    def binding(self, address): ...      # the driver that talks to it: use and settings


class MyServer(ModelServer):
    class Config(ModelServer.Config):
        RUNNERS = {"mine": ("my-source", "my_package:MyRunner")}
```

`use = "my_package:MyServer"` then names it. Test it with `service_contract` of `skein.testing`, as `packages/local/tests/test_server.py` does.

## The log

What a runner prints is in the log of the service: `services/<name>/…/step.log` in the run folder.

## Try a flow without the model

A fake takes the place of the service, with answers from a file. The service does not start, and nothing is downloaded:

```yaml
# fixtures/assistant.yaml
answers:
  complete: {text: "Yes.", data: null, model: fake, input_tokens: 1, output_tokens: 1, stop_reason: stop}
```

```console
skein run flows/ask.skein --input text="Is it warm?" --driver assistant=fake:fixtures/assistant.yaml
```

- The fake has the contract that the service would serve: `model` with the runner `ollama`, `forecast` with `transformers`. So the settings of the service must be right. No variable of `env` needs a value.
- The answers have the form of the contract. The packages have a sample: [`model.yaml`](../packages/model/fixtures/model.yaml) and [`forecast.yaml`](../packages/forecast/fixtures/forecast.yaml).
- A driver of your own does the same: `--driver assistant=drivers.mine:MyDriver`.
- In a test: `run_flow(…, drivers={"assistant": fake(Model, {…})})`.

## What was tried

| Part | Tried |
|---|---|
| the service, both runners, flows | on macOS, with stand-ins for Ollama and for `timestral` |
| the package `timestral` 1.0.0 | by hand, with a tiny model of random weights |
| a real Ollama, a real model, a GPU, Linux | no |

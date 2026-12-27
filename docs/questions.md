# Questions

Answers to what people ask about the drivers. The outputs come from runs with fakes and stand-ins, not from the real services. Long outputs are cut at `...`, and the folder of each project is shown as `/home/ada/project`.

- [Which driver do I need?](#which-driver-do-i-need)
- [How do I install a driver?](#how-do-i-install-a-driver)
- [There is no driver for my service. What now?](#there-is-no-driver-for-my-service-what-now)
- [It says my driver is not bound](#it-says-my-driver-is-not-bound)
- [Where do I put the key?](#where-do-i-put-the-key)
- [Where did this setting come from?](#where-did-this-setting-come-from)
- [I wrote a setting and it is refused](#i-wrote-a-setting-and-it-is-refused)
- [Can I use two models in one project?](#can-i-use-two-models-in-one-project)
- [Can I try a flow without the real service?](#can-i-try-a-flow-without-the-real-service)
- [How do I try a flow when the service fails?](#how-do-i-try-a-flow-when-the-service-fails)
- [Do I have to write the answers of GitHub or Slack myself?](#do-i-have-to-write-the-answers-of-github-or-slack-myself)
- [Which model providers can I use?](#which-model-providers-can-i-use)
- [Can I use a model on my own server?](#can-i-use-a-model-on-my-own-server)
- [What does a model call cost?](#what-does-a-model-call-cost)
- [The model answered something that is not the JSON I asked for](#the-model-answered-something-that-is-not-the-json-i-asked-for)
- [The answer was cut at max_tokens](#the-answer-was-cut-at-max_tokens)
- [It says "no such file"](#it-says-no-such-file)
- [My file is too large to load](#my-file-is-too-large-to-load)
- [Can I use S3 or MinIO instead of local files?](#can-i-use-s3-or-minio-instead-of-local-files)
- [How do I query my database?](#how-do-i-query-my-database)
- [Do I need search or vectors?](#do-i-need-search-or-vectors)
- [Search finds nothing, but the word is there](#search-finds-nothing-but-the-word-is-there)
- [It says the collection has vectors of another length](#it-says-the-collection-has-vectors-of-another-length)
- [The service says I send too many requests](#the-service-says-i-send-too-many-requests)
- [Which calls are never repeated?](#which-calls-are-never-repeated)
- [How do I keep a message from being sent twice?](#how-do-i-keep-a-message-from-being-sent-twice)
- [It says my command is not allowed](#it-says-my-command-is-not-allowed)
- [How do I write a driver of my own?](#how-do-i-write-a-driver-of-my-own)
- [Was this tried with the real service?](#was-this-tried-with-the-real-service)

## Which driver do I need?

Take the package with the name of your service, or of the thing you want to do: `files`, `model`, `search`, `http`, `shell`.

```console
$ skein list drivers
```

```text
name: forecast | contract: skein_drivers_forecast.contract:Forecast | capabilities: ['forecast'] | source: installed
...
```

It lists every driver that is installed, with its capabilities. The [table of packages](../README.md#the-packages) has them all.

## How do I install a driver?

Add its package to your project; it brings `skein-core` with it.

```console
uv add skein-drivers-files
uv add "skein-drivers-model[anthropic]"
```

A provider of models is an extra: `openai`, `anthropic`, `gemini` or `minimax`. [The README](../README.md#install) has the rest.

## There is no driver for my service. What now?

Use `http` for a web API, `mcp` for an MCP server and `shell` for a command line tool. This flow saves a note through `http`, with a fake:

```text
$ skein run flows/note.skein --input text="Buy bread." --driver http=fake:fakes/http.yaml
...
note | the note has the number 8
line 3: ok in 1.5 s
Run passed (exit status 0)
```

[http](../packages/http/README.md), [mcp](../packages/mcp/README.md), [shell](../packages/shell/README.md).

## It says my driver is not bound

Add a `[drivers.<name>]` table to `skein.toml`; the step names the driver, the project chooses the class.

```text
$ skein check
/home/ada/project/flows/copy.skein:3:3: driver files is not bound in skein.toml (P015)
  The step needs a driver, and the project does not say which.
  Add a [drivers.files] table that names its implementation.
```

```toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"
```

If the message is `cannot bind driver files: No module named ...`, the package in `use` is not installed or its name is wrong. [Using a driver](../README.md#using-a-driver).

## Where do I put the key?

In an environment variable, `SKEIN_DRIVERS__<BINDING>__<SETTING>`; a secret is never read from a settings file.

```text
$ skein run flows/label.skein --input text=x
/home/ada/project/skein.toml:1:1: drivers.model.api_key is required and has no value (C003)
  What it belongs to cannot start without it.
  Set SKEIN_DRIVERS__MODEL__API_KEY in the environment.
...
```

```console
export SKEIN_DRIVERS__MODEL__API_KEY=...
```

Other settings go in `config/drivers/<binding>.yaml`. [Settings of the core](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md).

## Where did this setting come from?

`skein config <binding>` shows each value and its source, and hides secrets.

```text
$ skein config model
drivers.model.api_key = *** (env)
drivers.model.model = my-model (env)
drivers.model.max_tokens = 1024 (default)
drivers.model.temperature = null (default)
drivers.model.timeout_s = 60.0 (default)
...
```

Every setting of the model driver is in [its README](../packages/model/README.md#settings).

## I wrote a setting and it is refused

The name is wrong: a setting that no driver reads stops the run.

```text
$ skein check
/home/ada/project/config/drivers/search.yaml:1:1: drivers.search.passage_char is not a setting of this drivers.search (C006)
  A setting that nothing reads is often a typing error.
  Remove the key or correct its name; `skein config` lists the settings.
```

The right name here is `passage_chars`. Each package lists its settings; see [search](../packages/search/README.md#settings).

## Can I use two models in one project?

Yes: bind two names, and each has its own settings file and its own variables.

```toml
[drivers.model_fast]
use = "skein_drivers_model.openai:OpenAIModel"

[drivers.model_smart]
use = "skein_drivers_model.anthropic:AnthropicModel"
```

```text
$ skein config
...
drivers.model_fast.api_key = *** (env)
drivers.model_fast.model = small (file)
...
drivers.model_smart.api_key = *** (env)
drivers.model_smart.model = large (file)
```

[A model per step](model.md#a-model-per-step).

## Can I try a flow without the real service?

Yes: `--driver <name>=fake:<file>` puts scripted answers in place of the driver, so no key is needed and nothing is sent.

```yaml
# fakes/model.yaml
answers:
  structured:
    text: '{"label": "billing"}'
    data: {label: billing}
    model: fake
    input_tokens: 12
    output_tokens: 3
    stop_reason: stop
```

```text
$ skein run flows/label.skein --input text="I was charged twice." --driver model=fake:fakes/model.yaml
...
ticket | the label is billing
line 3: ok in 7.7 s
Run passed (exit status 0)
```

A fake still checks a structured answer against your schema. It does not show what the service would answer. [The flow of this example](../packages/model/README.md).

## How do I try a flow when the service fails?

Script `$raise` in the fake.

```yaml
# fakes/slack.yaml
answers:
  chat_post_message:
    $raise: channel_not_found
```

```text
$ skein run flows/report.skein --input channel=C123ABC456 --driver slack=fake:fakes/slack.yaml
...
message: run attempt 1 failed: unavailable: channel_not_found
line 3: failed in 0.4 s
Run failed (exit status 1)
...
```

The kind of a `$raise` is always `unavailable`. [Fakes of the core](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md).

## Do I have to write the answers of GitHub or Slack myself?

No: a package made from an API description, and several others such as `slack`, have a `Scripted...` class with recorded answers.

```text
$ skein run flows/pulls.skein --input repo=octocat/Hello-World --driver github=skein_drivers_github:ScriptedGitHub
...
open | #1347 Amazing new feature
open | #1346 Update the README with new information
line 3: ok in 2.5 s
Run passed (exit status 0)
```

A capability without a recorded answer fails; write your own in a fake file. [github](../packages/github/README.md), [drivers from a description](openapi.md).

## Which model providers can I use?

OpenAI, Anthropic, Gemini, MiniMax, and any server that speaks the OpenAI API.

```toml
[drivers.model]
use = "skein_drivers_model.gemini:GeminiModel"
```

The classes are `openai:OpenAIModel`, `openai:LocalModel`, `anthropic:AnthropicModel`, `gemini:GeminiModel` and `minimax:MiniMaxModel`. [Providers and profiles](model.md#settings).

## Can I use a model on my own server?

Yes: bind `LocalModel` and give a `profile` (`ollama`, `vllm`, `lmstudio` and others) or a `base_url`.

```toml
[drivers.model]
use = "skein_drivers_model.openai:LocalModel"
```

```yaml
# config/drivers/model.yaml
profile: ollama
model: my-model
base_url: http://127.0.0.1:9/v1   # a port where nothing listens
```

```text
$ skein run flows/label.skein --input text="I was charged twice."
...
ticket | [model] try 1 failed (timeout), again in 0.8 s: openai my-model: connection error: Connection error.
...
  failure: timeout: openai my-model: connection error: Connection error.
```

`connection error` means: check that the server runs and that `base_url` is right. [A server without a key](model.md#a-server-without-a-key).

## What does a model call cost?

Skein counts tokens, not money: multiply them by the price of your provider.

```text
$ skein show last 3
...
  call model.structured · 0.44 s · ok · tokens: 21 in, 7 out
...
```

The run also totals them: `metrics: driver_calls 1, input_tokens 21, output_tokens 7`. Each new try of a call may be billed again. [Log and usage](model.md#log-and-usage).

## The model answered something that is not the JSON I asked for

The call fails, and the step is tried again.

```text
$ skein run flows/label.skein --input text="I was charged twice."
...
ticket: run attempt 1 failed: invalid_request: openai my-model: the answer is not JSON (Expecting value)
ticket: retrying in 2 s
...
```

If it keeps failing on your own server, set `structured_mode` to `json` or `tool`, or choose a larger model. JSON that does not fit the schema fails too. [Errors](model.md#errors), [structured_mode](model.md#structured_mode).

## The answer was cut at max_tokens

Raise `max_tokens`; this error is not tried again.

```text
$ skein run flows/label.skein --input text="I was charged twice."
...
ticket: run attempt 1 failed: invalid_request: openai my-model: the answer was cut at max_tokens, so the JSON is incomplete; raise max_tokens
...
```

```yaml
# config/drivers/model.yaml
max_tokens: 4096
```

[Settings](../packages/model/README.md#settings).

## It says "no such file"

A relative path starts at the setting `root`, which is the project folder unless you change it.

```text
$ skein run flows/copy.skein
...
copied: run attempt 1 failed: invalid_request: data/names.csv: no such file
...
```

Check the path, or set `root`. [files](../packages/files/README.md#when-it-fails).

## My file is too large to load

Use `rows` to read one item at a time, or `index` once and `slice` to read any range.

```python
indexed = ctx.drivers.files.index("data/ids.csv", str(ctx.workdir))
ctx.log.info("%d rows", indexed["count"])
part = ctx.drivers.files.slice(indexed, 5000, 5003)
ctx.log.info("rows 5000 to 5002: %s", list(part))
```

```text
$ skein run flows/i.skein
...
indexed | 10000 rows
...
indexed | rows 5000 to 5002: [{'id': '5001'}, {'id': '5002'}, {'id': '5003'}]
```

`index` reads UTF-8 only. [Large files](../packages/files/README.md#large-files).

## Can I use S3 or MinIO instead of local files?

Yes: bind `S3Files` to the same name `files`; the steps stay as they are.

```toml
[drivers.files]
use = "skein_drivers_s3:S3Files"
```

```yaml
# config/drivers/files.yaml, for a store that is not AWS
endpoint_url: http://127.0.0.1:9000
region: us-east-1
addressing_style: path
```

```console
export SKEIN_DRIVERS__FILES__ACCESS_KEY_ID=...
export SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY=...
```

```text
$ skein run flows/count.skein --driver files=fake:fakes/files.yaml
...
names | s3://<your-bucket>/names.jsonl has 2 rows
```

An address has a bucket and a key; `s3://backup` gives `an address is s3://bucket/key`. [s3](../packages/s3/README.md).

## How do I query my database?

There is no class for a real database yet: the `sql` package has the contract, a fake and a test suite, and you write the class.

```python
found = ctx.drivers.sql.query("SELECT id FROM orders WHERE state = ?", [state])
```

```text
$ skein run flows/orders.skein --input state=open
...
orders | 2 orders are open
```

Values go in the list, never into the text. The same holds for `queue`. [sql](sql.md), [queue](queue.md).

## Do I need search or vectors?

`search` finds text by its words and needs no model; `vectors` finds the nearest vectors, which you get from an embedding model.

```text
$ skein run flows/answer.skein
...
found | refunds.md: A refund takes 14 days. It goes to the card that paid.
```

```text
$ skein run flows/notes.skein
...
near | the nearest note is 'buy bread', at the distance 0.01
```

[search](../packages/search/README.md), [vectors](../packages/vectors/README.md).

## Search finds nothing, but the word is there

`search` compares whole words, with no stemming: `refunds` does not find `refund`.

```python
found = ctx.drivers.search.query(str(index.path.parent), question)
ctx.log.info("%d passages for %r", len(found), question)
```

```text
0 passages for 'money back'
1 passages for 'refund'
0 passages for 'refunds'
```

The list can be empty, so a step must not expect a first passage. [Limits](../packages/search/README.md#limits).

## It says the collection has vectors of another length

One collection holds vectors of one length, so query and fill it with the same embedding model.

```text
$ skein run flows/notes.skein
...
  failure: invalid_request: collection notes has vectors of 2 numbers, not 3
```

After a change of model, make a new collection. [vectors](vectors.md).

## The service says I send too many requests

The call and then the step are tried again; with the defaults that is up to 9 requests.

```text
$ skein run flows/label.skein --input text="I was charged twice."
...
ticket | [model] try 1 failed (rate_limit), again in 1.0 s: openai my-model: status 429: Error code: 429 - Rate limit reached
...
  metrics: driver_calls 3, driver_errors.rate_limit 3, driver_retries 6
  failure: rate_limit: openai my-model: status 429: Error code: 429 - Rate limit reached
```

Set `call_retries: 1` to stop the tries of one call, and `max_concurrent` to limit calls at the same time. [Retries of a call](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call).

## Which calls are never repeated?

A capability without a flag, such as sending a message; only `read_only` and `idempotent` ones are tried again.

```console
uv run python -c 'from skein_drivers_openapi.methods import flags
from skein_drivers_slack.contract import Slack
for name, flag in flags(Slack).items(): print(name, flag or "-")'
```

```text
chat_post_message -
chat_update -
files_upload -
conversations_history read_only
conversations_replies read_only
conversations_list read_only
users_lookup_by_email read_only
api_download idempotent
api_get read_only
api_post -
```

[Flags](openapi.md#flags).

## How do I keep a message from being sent twice?

Add `ONCE` with a value under the line that sends it.

```skein
FLOW: Tell a person that the report is ready

  THEN {input.to} is told that the report is ready
    AS [mail]
    ONCE for the address {input.to}
```

Run it twice. The second run does not send:

```text
$ skein run flows/tell.skein --input to=ann@example.com --driver email=fake:fakes/email.yaml
...
line 3: once in 0.7 s
Run passed (exit status 0)
```

`skein once list` shows the records:

```text
$ skein once list
638cfbb8b2ed | once / Tell a person that the report is ready / mail / ann@example.com | done | 20261227-030626-3d79 | 2026-12-27T02:06:26.713501+00:00
```

 [ONCE](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#once-do-a-thing-once-over-all-runs).

## It says my command is not allowed

`shell` runs only the commands that the binding names.

```text
$ skein run flows/count.skein
...
  failure: invalid_request: 'wc' is not in allow_read of this binding
```

```yaml
# config/drivers/shell.yaml
allow_read: [wc]
env: [PATH]
```

`read` uses `allow_read`; [the README of shell](../packages/shell/README.md) has the other list.

## How do I write a driver of my own?

Start from a template with `scripts/new.py`; with an OpenAPI description it writes the contract, the driver, the fake and the tests.

```text
$ uv run python scripts/new.py driver bookshop --generated templates/generated/vendor/openapi.yaml \
    --url https://api.bookshop.example/openapi.yaml --fetched 2026-12-23
created packages/bookshop; next: CONTRIBUTING.md, step 2

$ skein lint packages/bookshop
packages/bookshop: ok
```

Run these in a clone of this repository. [CONTRIBUTING](../CONTRIBUTING.md), [drivers from a description](openapi.md#a-driver-for-a-service-of-your-own).

## Was this tried with the real service?

Often not: most drivers were tested only without the network or against a server on one machine.

- Tried: `AnthropicModel`, MiniMax, and `S3Files` with a local MinIO.
- Only reading, without a token: `github`, `gitlab`, `jira`.
- Not tried: OpenAI, Gemini, and the model server with Ollama, among others.

Check yours in [the table of what was tried](../README.md#the-packages) before you rely on it.

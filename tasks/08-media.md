# Stage 8 · Images and speech to text

Result: `Model` takes images on `complete` and `structured`, for OpenAI, Anthropic and MiniMax; a new contract `Speech` transcribes audio, for OpenAI and MiniMax. Every implementation says which features it offers, and a call that needs a missing feature fails at once with a clear message.

This stage comes first of the three new ones: the images and the audio are needed before MiniMax's text answers (Stage 9) and the rest (Stage 10).

Read first: [docs/providers.md](../docs/providers.md) (the facts and their sources), [docs/model.md](../docs/model.md) (Features, Images, MiniMax), [docs/speech.md](../docs/speech.md); in the core, docs/08 (Features, added in T8.1).

---

### T8.1 · Features

Read: model.md · Features; speech.md · Features; core docs/08 · Features.

Build:
- **In the core** (its own commit there, with its tests, and a row in its `docs/DECISIONS.md`):
  - `Driver.features: ClassVar[frozenset[str]] = frozenset()`: a contract lists the optional features it knows; an implementation lists the ones it offers. A fake is a subclass of the contract, so it has them all.
  - The capability proxy a step gets (`ctx.drivers.<name>`) answers `features` with the driver's features. It is not a capability and needs no declaration.
  - `skein lint` rule `L027`: an implementation's `features` is a frozenset of text, and a subset of its contract's.
  - The wiki page of a driver lists the features of each implementation, when its contract has any.
  - docs/08 (Features), docs/18 (`L027`), and the rule lists in docs/02, 11 and 13.
- Here: `Model.features = frozenset({"structured", "images", "temperature"})`; each implementation its own (OpenAI and Anthropic: all three).
- `ProviderModel._require(feature, what)`: raises `DriverError(f"{provider} does not take {what}", retryable=False)` when `feature` is not in `self.features`.

Tests: in the core, a fake has its contract's features, the proxy gives them without a declaration, `L027` finds an unknown feature and a non-frozenset, and the wiki page lists them. Here, every implementation's features are a subset of the contract's (the core's lint covers it, and a unit test states the table of model.md).

Done when:
```console
make -C ../Core check
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

### T8.2 · Images in the contract, `media.py`

Read: model.md · The contract, Images.

Build:
- `images: list[str] | None = None` as the last parameter of `complete` and `structured` in `Model`, and in every implementation.
- `media.py`:
  - `image_type(data: bytes) -> str | None`: the media type from the first bytes (`image/jpeg`, `image/png`, `image/gif`, `image/webp`), else `None`.
  - `ImageLimits(per_image, per_image_encoded, count, total_encoded)` (bytes; `0` means no limit), one per provider.
  - `load_images(paths, limits, provider) -> list[Image]` with `Image(path, media_type, data_b64)`: reads each file, checks type and limits, raises `DriverError(retryable=False)` naming the file and the limit.
- `fixtures/model.yaml` unchanged: a fake ignores `images`.

Tests: each type from its bytes, a text file and an empty file are refused, each limit at its edge (exactly at the limit passes, one byte over fails), a missing file, the order of images kept.

Done when:
```console
uv run pytest packages/model -q
make check
```

### T8.3 · Images for OpenAI and Anthropic

Read: model.md · Images; providers.md · OpenAI, Anthropic.

Build:
- OpenAI: the new user turn becomes a content list, the images first (`{"type": "image_url", "image_url": {"url": "data:<type>;base64,<data>"}}`), then `{"type": "text", "text": prompt}`. Without images the turn stays a string, as before.
- Anthropic: the same with `{"type": "image", "source": {"type": "base64", "media_type": ..., "data": ...}}`.
- The log record gets `images` (the number).

Tests: in the shared provider tests, a call with two images sends them in order before the text, for both providers, on `complete` and `structured`; a call without images sends what it sent before (the existing tests stay as they are); a limit broken sends no request.

Done when:
```console
uv run pytest packages/model -q
make check
```

### T8.4 · `MiniMaxModel`: text and images

Read: model.md · Settings · MiniMax; providers.md · MiniMax.

Build:
- `minimax.py`: `MiniMaxModel(ProviderModel)` with its `Config` (model.md), the OpenAI SDK with `base_url`, `max_completion_tokens`, `extra_body = {"reasoning_split": True}` and `reasoning_effort` when set.
- `features = {"images"}`: `structured` raises "minimax does not take structured answers yet" until Stage 9, `temperature` (call or setting) raises "minimax does not take a temperature".
- Images as for OpenAI, with MiniMax's limits.
- Errors: `base_resp.status_code` other than 0 as model.md says; blocked content as a refusal.
- The `minimax` extra in `pyproject.toml`: `openai>=1.40` and `httpx2`.

Tests: MiniMax joins the `provider` fixture of conftest.py with its recorded response shapes. The shared tests that need `structured` or `temperature` run only for providers with the feature; MiniMax gets tests that those calls fail before any request. Its own tests: `base_resp` errors (retryable and not), a blocked answer, `reasoning_content` left out, the body it sends.

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

### T8.5 · The `Speech` contract and its fake

Read: speech.md · The contract, Fakes.

Build: `speech.py` (`Transcript`, `Speech`), the entry point `speech`, `fixtures/speech.yaml`, exports in `__init__.py`. `common.py`: `SpeechConfig(Settings)` and `ProviderSpeech(Speech)` with the feature check, the log record and the metrics.

Tests: the core's `contract_suite` on a fake; the fake answers a `Transcript` from the script; `skein lint` finds the fixture.

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

### T8.6 · `OpenAISpeech`

Read: speech.md · Settings · OpenAI, Errors.

Build: `OpenAISpeech(ProviderSpeech)` in `openai.py`; `media.load_audio(path, formats, limit, provider)` checks the extension and the size.

Tests (mocked transport): the multipart body (model, file, `languages[]` or `language` by model name, `prompt`); the answer with and without `languages` and `usage`; each check before the request; status errors; the log record and metrics.

Done when:
```console
uv run pytest packages/model -q
make check
```

### T8.7 · `MiniMaxSpeech`

Read: speech.md · Settings · MiniMax, Errors.

Build: `MiniMaxSpeech(ProviderSpeech)` in `minimax.py`, plain HTTPS with `httpx2.Client` (a `_http()` method that tests replace), `features = {"transcribe"}`.

Tests (mocked transport): the request (URL, `Authorization`, the `language` header only when given, the multipart fields); the answer; a prompt fails before any request; each status error, with MiniMax's error body; the checks of format and size.

Done when:
```console
uv run pytest packages/model -q
make check
```

### T8.8 · A feature, live tests, docs

Build:
- In the test project of the model package: a feature with a project step that sends an image to `model` and one that transcribes with `speech`, run on fakes.
- Live tests, marked `live`, skipped without their variables, never run by `make check`: images for each provider (`SKEIN_DRIVERS__MODEL__…`, `SKEIN_DRIVERS__CLAUDE__…`, `SKEIN_DRIVERS__MINIMAX__…`), transcription for OpenAI and MiniMax (`SKEIN_DRIVERS__SPEECH__…`, `SKEIN_DRIVERS__MINIMAX_SPEECH__…`). Small test files (a 1x1 PNG, a short WAV of silence and a spoken sample) live in `tests/media/`.
- `skein docs` (the new `driver-speech.md` wiki page), README of the package, CHANGELOG under "Unreleased".

Done when:
```console
uv run pytest packages/model -q
uv run skein docs packages/* --out wiki/ --check
make check
make -C .. check-all
```

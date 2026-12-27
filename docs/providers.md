# What the providers offer

The facts the `model` and `speech` drivers rely on, taken from each provider's official API documentation. Every fact has its source; all pages were read on **12 December 2026**. A feature that is not on this page is not built. When a provider changes its API, change this page first, then the code.

## Summary

| Feature | OpenAI | Anthropic | MiniMax |
|---|---|---|---|
| Text answers (`complete`) | yes | yes | yes |
| Structured answers (`structured`) | yes: `response_format` `json_schema`, strict | yes: `output_config.format` `json_schema` (no forced tool) | no `response_format`; tool calls with `tool_choice` `auto` only |
| Images as input | yes | yes | yes |
| Speech to text | yes | not offered | yes |
| Text to speech | yes | not offered | yes |
| Tool calling | yes | yes | yes |
| Embeddings | yes | not offered (it names Voyage AI) | not offered |
| `temperature` | yes | yes | ignored (fixed at 1) |

## OpenAI

### Images as input

Source: <https://developers.openai.com/api/docs/guides/images-vision> ("Analyze images", "Image input requirements", "Choose an image detail level").

- Chat Completions takes an image as a content part `{"type": "image_url", "image_url": {"url": ...}}`; the URL can be a Base64 data URL (`data:image/png;base64,...`). Several images go in one `content` array.
- File types: PNG, JPEG, WEBP, and non-animated GIF.
- Up to 512 MB total payload and up to 1,500 images per request. The guide names no limit per image; an image above 30,000 patches after resizing is rejected.
- `detail`: `low`, `high`, `original` or `auto`; it defaults to `auto` when left out.

### Speech to text

Source: <https://developers.openai.com/api/docs/guides/speech-to-text> ("File transcription", "Add transcription context", "Longer inputs").

- `POST /v1/audio/transcriptions`, multipart, with `file` and `model`. The recommended model is `gpt-transcribe`; `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and `gpt-4o-transcribe-diarize` are deprecated and shut down on 26 February 2027.
- Files up to 25 MB. Formats: `flac`, `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `ogg`, `wav`, `webm`.
- The answer is JSON: `{"text": ..., "languages": [{"code": "fr"}]}`; `languages` is empty when the model cannot tell.
- `prompt` gives context. For `gpt-transcribe`, `languages` (a list) replaces the singular `language` of the older models: "Don't send both fields."
- Timed segments: `response_format` `verbose_json` with `timestamp_granularities[]` `segment`, "only supported for `whisper-1`" (read on 22 December 2026). `gpt-4o-transcribe-diarize` gives segments with speakers in a format of its own, which the driver does not use.

### Tool calling

Source: <https://developers.openai.com/api/docs/guides/function-calling> (Chat Completions examples).

- `tools: [{"type": "function", "function": {"name", "description", "parameters"}}]`; `strict` is optional and Chat Completions requests are non-strict by default. `tool_choice` can force behaviour; by default the model decides.
- The answer's `message.tool_calls[]` has `function.name` and `function.arguments` (a JSON text); `finish_reason` is `tool_calls`.

### Embeddings

Sources: <https://developers.openai.com/api/docs/guides/embeddings> and the API specification <https://github.com/openai/openai-openapi> (`CreateEmbeddingRequest`).

- `POST /v1/embeddings` with `model` (for example `text-embedding-3-small`, 1536 dimensions, or `text-embedding-3-large`, 3072) and `input`, a list of texts.
- At most 2048 inputs per request; no input may be empty; each at most the model's input limit (8192 tokens for the models listed).
- The answer: `data[].embedding` in input order (`index`), `usage.prompt_tokens`.

### Text to speech

Sources: <https://developers.openai.com/api/docs/guides/text-to-speech> and the API specification (`CreateSpeechRequest`).

- `POST /v1/audio/speech` with `model`, `input`, `voice`; optional `response_format` and `instructions`. The answer is the audio itself.
- **Deprecated:** `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` shut down on **6 January 2027**. Their replacement, `gpt-realtime-2.1-mini`, works only through the Realtime API, not `/v1/audio/speech`.
- `input`: at most 4096 characters. Voices: `alloy`, `ash`, `ballad`, `coral`, `echo`, `fable`, `nova`, `onyx`, `sage`, `shimmer`, `verse`, `marin`, `cedar` (`tts-1` and `tts-1-hd` take fewer). Formats: `mp3` (the default), `opus`, `aac`, `flac`, `wav`, `pcm`.

## Anthropic

### Structured answers

Source: <https://platform.claude.com/docs/en/build-with-claude/structured-outputs> ("JSON outputs", "JSON Schema limitations", "Invalid outputs", "Schema complexity limits").

- The request carries `output_config: {"format": {"type": "json_schema", "schema": ...}}`. It is generally available: no beta header. The older `output_format` parameter is deprecated.
- The answer is valid JSON in the response's text content block. With thinking, thinking blocks come first; the grammar applies only to the final output.
- Every object must have `additionalProperties: false`. Optional properties are allowed (not every property must be in `required`). `enum`, `description` and the types of the driver's subset are supported; numerical and string constraints (`minimum`, `maxLength`, ...) are not.
- Limits per request: 24 optional parameters in total and 16 parameters with union types; a schema over the internal limit gets a `400` "Schema is too complex for compilation".
- `stop_reason` `refusal` (status 200): the output may not match the schema. `stop_reason` `max_tokens`: the output may be cut and not match.
- Forced tool use is gone on the newest models: Claude Sonnet 5.5, Claude Opus 5.5 and Claude Fable 5.1 and 5.2 answer `tool_choice` `{"type": "tool"}` or `{"type": "any"}` with `400` "tool_choice: type "tool" and "any" are not supported for this model." (the API's answer to `claude-sonnet-5-5` on 12 December 2026; Anthropic's migration notes for these models say the same). `auto` and `none` still work.

### Images as input

Source: <https://platform.claude.com/docs/en/build-with-claude/vision> ("Send images to Claude", "Image limits and costs").

- An image is a content block `{"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": ...}}` in a user message.
- Formats: JPEG, PNG, GIF and WebP (`image/jpeg`, `image/png`, `image/gif`, `image/webp`). Of an animation only the first frame is used.
- Up to 100 images per request for models with a 200k-token context window, 600 for all other models. At most 8000x8000 px per image; above 20 images in one request a stricter dimension limit applies.
- At most 10 MB per image, Base64-encoded, on the Claude API. The whole request is limited to 128 MB.
- Larger images are scaled down by the API, not rejected (unless asked to).

### What Anthropic does not offer

- No speech to text and no text to speech: the documentation index (<https://platform.claude.com/docs/llms.txt>) has no audio API.
- No embeddings: "Anthropic does not offer its own embedding model" (<https://platform.claude.com/docs/en/build-with-claude/embeddings>).

## Gemini

Read on 22 December 2026: <https://ai.google.dev/gemini-api/docs/structured-output>, `/troubleshooting`, `/safety-settings`, `/embeddings`, `/function-calling` and `/image-understanding` (they now redirect to `aistudio.google.com/docs/`), and the field descriptions of the SDK `google-genai` 3.12.0.

- The pages show the newer Interactions API. The driver uses `generate_content`, which the SDK still offers and describes; the pages do not say that it goes away.
- `response_json_schema` takes JSON Schema and needs `response_mime_type`. Supported: `type`, `enum` (texts and numbers), `items`, `minItems`, `maxItems`, `minimum`, `maximum`, `anyOf`, `properties`, `additionalProperties`, `required`, `$ref`, `$defs`. A schema that is too large is a 400, without numbers.
- 429 and 503 are worth a retry; 400 and 403 are not.
- `temperature` is from 0.0 to 2.0. Gemini 3.5 Flash and later "silently ignore in-range values".
- Images: PNG, JPEG, WebP, HEIC and HEIF, up to 3,600 in a request; 20 MB for the whole request with inline images.
- Embeddings: `gemini-embedding-001` and `gemini-embedding-2`. The second one joins several parts of one content into one vector. No limit on the number of texts is given.

## MiniMax

MiniMax publishes no Python SDK of its own. Its documentation tells you to call its OpenAI-compatible and Anthropic-compatible endpoints with the OpenAI or the Anthropic SDK; its other APIs (speech) are plain HTTPS.

### Text and images

Sources: <https://platform.minimax.io/docs/api-reference/text-openai-api> ("Multimodal Input", "Important Notes") and <https://platform.minimax.io/docs/api-reference/text-chat-openai> (the request and response schema).

- Base URL `https://api.minimax.io/v1`, the OpenAI SDK, `chat.completions.create`. Models: `MiniMax-M4`, `MiniMax-M3.1-Flash`, `MiniMax-M3`.
- Images as `image_url` content parts, by URL or Base64 data URL. Formats JPEG, PNG, GIF, WEBP. Up to 10 MB per image, up to 200 images per request (earlier turns included), request body up to 128 MB, aspect ratio at most 200:1. `detail`: `low`, `default` or `high`, default `default`.
- Audio input is not supported on this endpoint.
- `temperature` and `top_p` are fixed (1 and 0.95): "any value passed has no effect". `n` only takes 1.
- Token limit: `max_completion_tokens` (`max_tokens` is deprecated). `MiniMax-M4` and `MiniMax-M3.1-Flash` always think; the thinking comes back in `reasoning_content`, apart from `content`, and counts toward the limit.
- `finish_reason`: `stop` or `length`.
- No `response_format`. Tools: `tools` with `type: function`. The Anthropic-compatible endpoint states that `tool_choice` takes only `auto` (<https://platform.minimax.io/docs/api-reference/text-anthropic-api>).
- Errors: an HTTP status, or a body with `base_resp.status_code` other than 0: `1000` unknown, `1001` timeout, `1002` rate limit, `1004` authentication, `1008` insufficient balance, `1013` internal error, `1027` output content error, `1039` token limit, `2013` parameter error. `input_sensitive` or `output_sensitive` set means the content was blocked and the reply is empty.

### Speech to text

Source: <https://platform.minimax.io/docs/api-reference/speech-to-text>.

- `POST https://api.minimax.io/v1/speech_to_text`, `Authorization: Bearer <key>`, multipart with `model` (`asr-1.0`) and `file`. An optional `language` header (a BCP-47 tag: `zh`, `yue`, `en`, `ja`, `ko`, `th`, `vi`, `id`, `ms`, `fil`, `ar`, `tr`, `fr`, `de`, `es`, `it`, `pt`, `pl`, `ru`, `uk`); without it the language is detected.
- Formats `wav`, `aiff`, `flac`, `alac` (`m4a`), `mp3`, `aac`, `opus`, `ogg`. Raw PCM is not supported. At most 500 seconds (400 above) and 50 MB (413 above).
- `response_format` `json` gives `{"text": ..., "duration": <seconds>, "trace_id": ...}`. `verbose_json` adds `n_speakers` and `segments`: `id`, `start` and `end` in seconds, `speaker`, `text` (read on 22 December 2026).
- No prompt or context field.
- Errors: `{"type": "error", "error": {"type": ..., "message": "... (<code>)", "http_code": "400"}}` with status 400, 401, 402 (balance), 413, 422 (sensitive content), 429 or 500.

### Tool calling

Source: <https://platform.minimax.io/docs/guides/text-m3-function-call> (OpenAI SDK).

- The OpenAI format: `tools` with `type: function`; the answer's `tool_calls[].function.name` and `.arguments` (a JSON text), `finish_reason` `tool_calls`. In a conversation that goes on, the whole assistant message (with `reasoning_content`) must go back into the history.

### Text to speech

Source: <https://platform.minimax.io/docs/api-reference/speech-t2a-http>.

- `POST https://api.minimax.io/v1/t2a_v2`, JSON: `model` (`speech-2.8-hd`, `speech-2.8-turbo`, `speech-2.6-hd`, `speech-2.6-turbo`, `speech-02-hd`, `speech-02-turbo`, `speech-01-hd`, `speech-01-turbo`), `text` (less than 10,000 characters), `stream`, `output_format` (`hex`, the default, or `url`), `voice_setting.voice_id` (required; a system voice such as `English_expressive_narrator`, or a cloned one), `audio_setting.format` (`mp3`, the default, `pcm`, `flac`, `wav`, `pcmu_raw`, `pcmu_wav`, `opus`).
- The answer: `data.audio` (the audio in hexadecimal; `data` may be null), `extra_info.usage_characters`, `base_resp.status_code` (0 is success).

### What MiniMax does not offer

No embeddings: neither the API overview (<https://platform.minimax.io/docs/api-reference/api-overview>) nor the documentation index (<https://platform.minimax.io/docs/llms.txt>) has an embeddings API.

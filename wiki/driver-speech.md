# Driver `speech`

Turn speech into text.

Package `skein-drivers-model` · interface 0

## Capabilities

### `transcribe(audio: 'str', language: 'str' = '', prompt: 'str' = '') -> 'Transcript'`

The text of the speech in an audio file. `audio`: the path of the file; `language`:
a hint such as `en`, empty to let the provider find it; `prompt`: context for the
provider (names, terms), where it takes one.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

Features this contract knows: `prompt`, `transcribe`

None in this package.

## Example fake script

```yaml
# A fake script for the Speech contract: scripted answers, no I/O.
answers:
  transcribe: {text: "Hello, I cannot log in.", language: en, duration_s: 3.2, model: fake}
```

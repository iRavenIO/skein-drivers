# Driver `speech`

Turn speech into text, and text into speech.

Package `skein-drivers-model` · interface 1

## Capabilities

### `transcribe(audio: 'str', language: 'str' = '', prompt: 'str' = '', segments: 'bool' = False) -> 'Transcript'`

The text of the speech in an audio file. `audio`: the path of the file; `language`:
a hint such as `en`, empty to let the provider find it; `prompt`: context for the
provider (names, terms), where it takes one; `segments`: also give the parts of the
speech with their times, where the provider and the model offer them.

- Flags: idempotent
- A step that uses it is safe: yes

### `speak(text: 'str', target: 'str', voice: 'str' = '', format: 'str' = 'mp3') -> 'Spoken'`

Say a text and write the audio to `target` (its folder must exist). `voice`: empty
means the binding's setting; `format`: the audio format, such as mp3 or wav.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

Features this contract knows: `prompt`, `segments`, `speak`, `transcribe`

None in this package.

## Example fake script

```yaml
# A fake script for the Speech contract: scripted answers, no I/O.
answers:
  transcribe: {text: "Hello, I cannot log in.", language: en, duration_s: 3.2, model: fake}
  speak: {path: speech.mp3, bytes: 1024, format: mp3, model: fake}
```

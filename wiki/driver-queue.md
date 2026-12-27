# Driver `queue`

Send messages to a queue, take those that are there, and confirm them.

Package `skein-drivers-queue` · interface 1

## Capabilities

### `send(to: 'str', messages: 'list[Any]') -> 'list[str]'`

Send the messages to a queue or topic that is there. A message is a text, bytes, or a
dict with `body` and, if wanted, `headers` and `key`. Gives the ids of the server.

- Flags: neither
- A step that uses it is safe: no

### `receive(source: 'str', limit: 'int' = 10, wait: 'float' = 0) -> 'list[Message]'`

Take at most `limit` messages that are there, and wait up to `wait` seconds for one.
Others do not see them for a time. They come again unless `ack` confirms them.

- Flags: neither
- A step that uses it is safe: no

### `ack(source: 'str', receipts: 'list[str]') -> 'None'`

Confirm messages by their receipts, so that they do not come again. Do it in the
same step as `receive`. When some receipts are old, the others are confirmed, and the
error names the old ones in `data.old`.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

None in this package.

## Example fake script

```yaml
# A fake script for the Queue contract: scripted answers, no server.
answers:
  send: [m-3]
  receive:
    - id: m-1
      body: order 7 is paid
      headers: {source: shop}
      key: "7"
      time: "2026-12-25T08:30:00+00:00"
      redelivered: false
      receipt: r-1
    - id: m-2
      body: order 9 is paid
      headers: {}
      key: null
      time: null
      redelivered: true
      receipt: r-2
  ack: null
samples:
  send: {messages: [hello]}
  ack: {receipts: [r-1]}
```

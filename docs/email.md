# The `email` driver

Package `skein-drivers-email`, import `skein_drivers_email`. It sends a message over SMTP. Reading a mailbox is not there yet; it is a task of the backlog.

## Use it

```toml
# skein.toml
[drivers.email]
use = "skein_drivers_email:SmtpEmail"
```

```yaml
# config/drivers/email.yaml
host: smtp.example.com
username: support
from_address: Support <support@example.com>
```

The password comes from the environment: `SKEIN_DRIVERS__EMAIL__PASSWORD`.

```python
from skein import Result, then


@then(
    "the answer {text} is sent to {address}",
    drivers={"email": ["send"]},
    outputs={"id": str},
)
def send_answer(ctx, text, address):
    """Send an answer by email."""
    sent = ctx.drivers.email.send(address, "Your question", text)
    return Result(0, outputs={"id": sent["id"]})
```

## Sending

`send(to, subject, body, cc, bcc, html, attachments, reply_to)` gives `{"id": …}`, the `Message-ID` of the message. It has no flag: the core never repeats it.

| Argument | Meaning |
|---|---|
| `to`, `cc`, `bcc` | one address, or a list. `ann@example.com` or `Ann Lee <ann@example.com>` |
| `subject` | one line |
| `body` | the text of the message |
| `html` | the same message as HTML, for programs that show it |
| `attachments` | paths of files; a relative one starts at the root of the project |
| `reply_to` | the address for an answer |

- **One text is one address.** `"ann@example.com, ben@example.com"` is refused, and so is a line break in an address or a subject. So the address of a ticket cannot add a recipient. For several people, give a list.
- An address has ASCII letters only. A name before it and the subject may have any letters.
- Nobody sees the addresses of `bcc`.
- **To everybody or to nobody.** When the server refuses one recipient, the message goes to no one.
- `id` says that the server took the message, not that it was delivered. A server can take a message and send a report of failure later.

The addresses and the subject are checked before the call, in a fake too.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `host` | The mail server | none, needed |
| `port` | Its port | 587 for `starttls`, 465 for `tls`, 25 for `none` |
| `username` | The name for the login | empty: no login |
| `password` | A secret, from the environment | none; needed with a `username` |
| `from_address` | The sender | none, needed |
| `security` | `starttls`, `tls` (from the first byte) or `none` | `starttls` |
| `timeout` | Seconds without an answer before the driver gives up | 30 |

- The certificate of the server is checked. A server that does not offer STARTTLS gets neither a password nor a message.
- `security: none` with a `username` is refused: the password would go over the network in the clear. Use `none` for a server on the same machine that wants no login.
- Without a `username` there is no login, and no password is needed. With a `username` and no password, the step stops before a connection.

## Errors

A message that fails is a `DriverError` of the core, with facts in `data`. **`sent: False` in `data` means that the message has not gone out**, so sending it again is safe. Without it, nobody knows: a line with `ONCE` and a value then fails with `interrupted`, and no later run sends the message ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#a-lost-answer)).

| What happened | Kind | `data` |
|---|---|---|
| an address or a subject that is refused before the call | `invalid_request` | `sent: False` |
| an attachment that cannot be read | `invalid_request` | `sent: False` |
| no connection | `unavailable` | `sent: False` |
| the certificate is wrong, or there is no STARTTLS or no login | `invalid_request` | `sent: False` |
| the server refuses the login (530, 534, 535, 538) | `auth` | `sent: False`, `status` |
| the server refuses for now (4xx) | `unavailable` | `sent: False`, `status` |
| the server refuses (any other 5xx) | `invalid_request` | `sent: False`, `status` |
| it refuses a recipient | as above | also `refused`: the addresses |
| no answer in time, or the connection drops, before the text of the message | `timeout`, `unavailable` | `sent: False` |
| the same after the text began | `timeout`, `unavailable` | empty: the message may have been sent |
| the server read the text, and its answer is neither a yes nor a no | `unavailable` | empty: the message may have been sent |

The password never appears in a message of an error.

## ONCE

Under a line with `ONCE`, the id of the message is made from the key of that line: `<key@domain>`. A second delivery of the same message then has the same id, so the receiver can recognise it. A second message of the same step gets `<key-2@domain>`. The key is a hash that the core makes, the same one in every run for the same value. Every other message gets a new id.

## The record of a call

Each call record holds `message_id` and the number of `recipients`, and no address.

## Tests

The driver was tested against an SMTP server on this machine, with TLS, not against a real service. A step's test uses the fake: `fake(Email, answers={"send": {"id": "<1@example.com>"}})`.

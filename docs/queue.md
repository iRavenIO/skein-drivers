# The contract `Queue`

The package `skein-drivers-queue` holds what every queue of messages does. It has no product yet: each one will be a module with an extra of the same name.

A Skein run begins, works and ends. It does not listen. So the contract takes the messages that are there now. A flow that wants them regularly has a schedule.

## Capabilities

| Capability | Flag | Gives |
|---|---|---|
| `send(to, messages)` | none | the ids that the server gave |
| `receive(source, limit=10, wait=0)` | none | a list of messages |
| `ack(source, receipts)` | `idempotent` | nothing: the messages do not come again |

- A message has `id`, `body`, `headers`, `key`, `time`, `redelivered` and `receipt`.
- A message to send is a text, `bytes`, or a dict with `body` and, if wanted, `headers` and `key`. JSON is the step's own business: make the text first.
- A received body that is not UTF-8 is `bytes`.
- `receive` has no flag, although it sounds like reading. It hides the messages from others for a time, and a second call gives other messages.
- An empty queue gives an empty list after `wait` seconds.
- The driver makes no queue and no topic. A missing one is `not_found`.

## A message is lost only by `ack`

Without `ack` a message comes again. So a step does its work first and confirms then, and a message can come twice. With some products a receipt is good only in the job that got it. So receive, work and `ack` in one step, or store the messages in a file first and then confirm.

To keep the work from being done twice, use `ONCE` with the id of the message:

```skein
THEN the order is booked ONCE for the message {message.id}
```

## Errors and repeats

- `send` of several messages: the error has `data.stored` and `data.not_stored` and `data.unknown`, the indexes of the messages, and `data.ids` of the stored ones. Only when none went out, it has `sent: False`.
- `ack` with an old receipt is `invalid_request`. The message will come again. When only some receipts are old, the good ones are confirmed, and `data.old` names the old ones.
- Nothing is sent and nothing is confirmed when one message or receipt has the wrong form.
- Where the product knows a key against a second message, the driver sends the `ONCE` key, with `-2` for the second message of a step. The page of the product says for how long that helps.
- The client's own repeats are turned off where they could send twice.

## Tests of an implementation

`skein_drivers_queue.testing.queue_contract` gives the suite. It needs `pytest`.

```python
TestScripted = queue_contract(scripted=lambda: fake(Queue, from_yaml=FIXTURE))
TestMine = queue_contract(make=broker)  # broker(folder) -> Broker(driver, source, to, ...)
```

A `Broker` says how to make the driver of a new job, the names of the queue, how to end a job, and how to break a `send` in the middle (or why that cannot be done). An implementation uses `outgoing`, `body`, `not_found`, `old_receipt`, `send_failed` and `message_key`, so the rules above are written once.

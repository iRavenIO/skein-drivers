# Driver `decide`

Ask a decision model typed questions about a state, and get probabilities.

Package `skein-drivers-decide` · interface 1

## How to use

```toml
# skein.toml
[drivers.decide]
use = "skein_drivers_decide.typesafe:TypeSafeDecide"
```

```yaml
# config/drivers/decide.yaml
model: jev-latest
```

The key comes from the environment: `SKEIN_DRIVERS__DECIDE__API_KEY`. Questions, answers and providers: [docs/decide.md](../docs/decide.md).

## Capabilities

### `decide(state: 'str | dict[str, Any]', questions: 'Mapping[str, Question | Mapping[str, Any]]') -> 'Decision'`

The answer to every question about the state, by the question's name. A mapping with
the fields of a `Question` is a question too.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

None in this package.

## Example fake script

```yaml
# A fake script for the Decide contract: scripted answers, no I/O.
samples:
  decide:
    state: "I was charged twice."
    questions:
      kind: {type: choice, options: [bug, billing]}
answers:
  decide:
    kind: {answer: billing, probs: {bug: 0.1, billing: 0.9}, confidence: 0.9, calibrated: true}
```

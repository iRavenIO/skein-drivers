# skein_drivers_queue

| File | What it is |
|---|---|
| [contract.py](contract.py) | `Queue`, `Message`, what is refused, and what every product shares |
| [testing.py](testing.py) | `queue_contract`, the test suite of an implementation |
| [__init__.py](__init__.py) | what the package gives |

With the fake, no server is needed: `skein run ... --driver queue=fake:fakes/queue.yaml`.

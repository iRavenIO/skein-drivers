# skein_drivers_sql

| File | What it is |
|---|---|
| [contract.py](contract.py) | `Sql`, `Table`, what is refused, and the rule for the types of values |
| [testing.py](testing.py) | `sql_contract`, the test suite of an implementation |
| [__init__.py](__init__.py) | what the package gives |

With the fake, no database is needed: `skein run ... --driver sql=fake:fakes/sql.yaml`.

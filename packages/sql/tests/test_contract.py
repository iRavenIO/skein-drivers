from __future__ import annotations

from pathlib import Path
from typing import cast

from skein.testing import fake
from sqlite_sql import database

from skein_drivers_sql import Sql
from skein_drivers_sql.testing import sql_contract

FIXTURE = Path(__file__).parent.parent / "fixtures" / "sql.yaml"

TestScripted = sql_contract(scripted=lambda: cast(Sql, fake(Sql, from_yaml=FIXTURE)))
TestSqlite = sql_contract(make=database)

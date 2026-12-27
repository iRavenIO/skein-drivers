from typing import Any

from skein import File, Result, Rows, given, then


@given("{data:file} is indexed", drivers={"files": ["index"]}, outputs={"rows": Rows})
def index(ctx: Any, data: File) -> Result:
    """Index an object in place."""
    rows = ctx.drivers.files.index(str(data.path), str(ctx.workdir))
    return Result(0, outputs={"rows": Rows.from_json({"$type": "Rows", **rows})})


@then(
    "the last name of {rows:rows} is written to {out}",
    drivers={"files": ["slice", "write"]},
    outputs={"name": "required", "source": "required"},
)
def last(ctx: Any, rows: Rows, out: str) -> Result:
    """Read one row and write one object."""
    [row] = ctx.drivers.files.slice(rows.to_json(), rows.count - 1, rows.count)
    ctx.drivers.files.write(out, row["name"], "text")
    return Result(0, outputs={"name": row["name"], "source": rows.source})

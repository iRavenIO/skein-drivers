from typing import Any

from skein import Result, then


@then(
    "copy the rows of {source} to {target}",
    params={"source": "the file to read", "target": "the file to write"},
    examples=["THEN copy the rows of data/in.csv to out/rows.jsonl"],
    drivers={"files": ["rows", "writer"]},
    outputs={"count": int},
)
def copy_rows(ctx: Any, source: str, target: str) -> Result:
    """Stream the rows of a file into a JSONL file, and give their number."""
    with ctx.drivers.files.writer(target) as out:
        for row in ctx.drivers.files.rows(source):
            out.write(row)
    return Result(0, outputs={"count": out.count})

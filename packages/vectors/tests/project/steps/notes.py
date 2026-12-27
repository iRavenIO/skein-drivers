from typing import Any

from skein import File, Result, given, then


@given("three notes are kept", drivers={"vectors": ["upsert"]}, outputs={"db": File})
def keep(ctx: Any) -> Result:
    """Put three vectors into a new file."""
    db = ctx.workdir / "notes.db"
    ctx.drivers.vectors.upsert(
        str(db), "notes", ["a", "b", "c"], [[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0]]
    )
    return Result(0, outputs={"db": File(db)})


@then(
    "the note nearest to {vector:json} is found in {db:file}",
    drivers={"vectors": ["query"]},
    outputs={"id": "required"},
)
def find(ctx: Any, vector: list[float], db: File) -> Result:
    """The id of the nearest vector."""
    [hit] = ctx.drivers.vectors.query(str(db.path), "notes", vector, 1)
    return Result(0, outputs={"id": hit.id})

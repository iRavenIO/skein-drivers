import hashlib
from typing import Any

from skein import Chunk, File, Result, Rows, Slice, then


@then(
    "index the data of {path} at {at}",
    params={"path": "the JSON file", "at": "the ijson prefix of its array"},
    examples=["THEN index the data of data/big.json at data.item"],
    drivers={"files": ["index"]},
    outputs={"rows": Rows},
)
def index_the_data(ctx: Any, path: str, at: str) -> Result:
    """Index the items of a JSON array into rows, without loading the file."""
    found = ctx.drivers.files.index(path, str(ctx.workdir), at=at)
    return Result(0, outputs={"rows": Rows.from_json({"$type": "Rows", **found})})


@then(
    "count the rows of {part:slice}",
    examples=["THEN count the rows of {part}"],
    drivers={"files": ["slice"]},
    outputs={"count": int, "span": str, "file": File},
)
def count_the_rows(ctx: Any, part: Slice) -> Result:
    """Read the rows of a slice, and write how many there are."""
    ids = [row["id"] for row in ctx.drivers.files.slice(part.rows.to_json(), part.start, part.stop)]
    path = ctx.workdir / f"count-{part.start}.txt"
    path.write_text(f"{len(ids)}\n")
    return Result(0, outputs={"count": len(ids), "span": f"{ids[0]}-{ids[-1]}", "file": File(path)})


@then(
    "hash the bytes of {piece:chunk}",
    examples=["THEN hash the bytes of {piece}"],
    drivers={"files": ["read_range"]},
    outputs={"hash": str, "length": int},
)
def hash_the_bytes(ctx: Any, piece: Chunk) -> Result:
    """Read the bytes of a chunk and hash them."""
    data = ctx.drivers.files.read_range(piece.to_json())
    return Result(0, outputs={"hash": hashlib.sha256(data).hexdigest(), "length": len(data)})

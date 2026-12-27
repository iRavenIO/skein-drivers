from pathlib import Path
from typing import Any

from skein import File, Result, given


@given(
    "the documents {docs:files}",
    params={"docs": "the documents to index"},
    examples=["GIVEN the documents {input.docs}"],
    drivers={"search": ["build"]},
    outputs={"index": File, "passages": File, "documents": int},
    dry_outputs={"documents": 0},
    cache=True,
)
def index_documents(ctx: Any, docs: list[File]) -> Result:
    """Index documents into the work directory; the file `search/terms.json` stands for the
    index. The result cache keeps files, not folders, so the other file of the index is an
    output too: both come back together, side by side, on a cache hit."""
    folder = Path(ctx.drivers.search.build([str(doc.path) for doc in docs], str(ctx.workdir)))
    outputs = {
        "index": File(folder / "terms.json"),
        "passages": File(folder / "passages.jsonl"),
        "documents": len(docs),
    }
    return Result(0, outputs=outputs)


@given(
    "the {k:int} passages about {text} from {index:file}",
    params={"k": "how many passages", "text": "what to look for", "index": "the index file"},
    examples=["GIVEN the 3 passages about refunds from {indexed.index}"],
    drivers={"search": ["query"]},
    outputs={"best": str, "sources": list},
    dry_outputs={"best": "", "sources": []},
    cache=True,
)
def retrieve(ctx: Any, k: int, text: str, index: File) -> Result:
    """Query an index: the source of the best passage and the sources in order."""
    passages = ctx.drivers.search.query(str(index.path.parent), text, k)
    sources = [passage.source for passage in passages]
    return Result(0, outputs={"best": sources[0] if sources else "", "sources": sources})

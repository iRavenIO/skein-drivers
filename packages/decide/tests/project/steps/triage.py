from typing import Any

from skein import Result, then


@then(
    "decide what {text} is about",
    drivers={"decide": ["decide"]},
    outputs={"kind": "required|in:bug,billing", "confidence": "required|number"},
)
def triage(ctx: Any, text: str) -> Result:
    """Decide between a bug and billing."""
    question = {
        "type": "choice",
        "options": ["bug", "billing"],
        "instructions": "What is the ticket about?",
    }
    kind = ctx.drivers.decide.decide(text, {"kind": question})["kind"]
    return Result(0, outputs={"kind": kind.answer, "confidence": kind.confidence})

from typing import Any

from skein import Result, when


@when(
    "the question {text} is answered",
    drivers={"model": ["complete"]},
    outputs={"text": "required"},
)
def answer_question(ctx: Any, text: str) -> Result:
    """The answer of the model."""
    answer = ctx.drivers.model.complete(text, max_tokens=77)
    return Result(0, outputs={"text": answer.text})

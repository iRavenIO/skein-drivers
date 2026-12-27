from typing import Any

from skein import Result, Retry, then

# The model may answer any text for the label: the check against the list is the core's, in the
# `outputs` rule below, so that a wrong answer is rejected whatever the provider promised.
SCHEMA = {
    "type": "object",
    "properties": {"label": {"type": "string", "description": "bug, billing or other"}},
    "required": ["label"],
}


@then(
    "classify the text {text}",
    params={"text": "the text to classify"},
    examples=["THEN classify the text {input.text}"],
    drivers={"model": ["structured"]},
    outputs={"label": "required|in:bug,billing,other"},
    dry_outputs={"label": "other"},
    retry=Retry(attempts=2, delay="1s"),
)
def classify(ctx: Any, text: str) -> Result:
    """Classify a text as bug, billing or other with a model."""
    answer = ctx.drivers.model.structured(
        f"Classify this support text as bug, billing or other: {text}",
        SCHEMA,
        system="You label support tickets.",
        name="classification",
    )
    return Result(0, outputs={"label": answer.data["label"]})

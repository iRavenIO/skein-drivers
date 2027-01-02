"""The form of a result: a JSON schema, and what does not fit it."""

from __future__ import annotations

import json
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from referencing import Registry
from referencing.exceptions import Unresolvable

from skein_drivers_agent.contract import AgentFailure, AgentState, refuse

MOST = 5  # mistakes in one message

# The value that an agent hands in when it has no result.
CANNOT: dict[str, Any] = {
    "type": "object",
    "properties": {
        "reason": {"type": "string", "minLength": 1},
        "missing": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["reason", "missing"],
}


def check_form(form: dict[str, Any]) -> None:
    """Refuse a form that is no JSON schema."""
    try:
        json.dumps(form, allow_nan=False)
        Draft202012Validator.check_schema(form)
    except (TypeError, ValueError) as error:
        raise refuse(f"form is no JSON: {error}") from None
    except SchemaError as error:
        raise refuse(f"form is no JSON schema: {error.json_path}: {error.message}") from None


def mistakes(form: dict[str, Any], value: Any) -> list[str]:
    """What does not fit, each with its place. Nothing outside the form is loaded."""
    validator = Draft202012Validator(form, registry=Registry())
    try:
        found = sorted(validator.iter_errors(value), key=lambda error: error.json_path)
    except Unresolvable as error:
        return [f"the form names something outside itself: {error.ref}"]
    return [f"{error.json_path}: {error.message}" for error in found[:MOST]]


def checked(state: AgentState, form: dict[str, Any] | None) -> AgentState:
    """The state, or a failed one if a run is done with a result that does not fit."""
    if state.status != "done":
        return state
    if form is None and state.outcome is None:
        return state
    wrong: list[str]
    if state.outcome == "cannot":
        wrong = mistakes(CANNOT, state.result)
    elif state.outcome not in (None, "form") or form is None:
        wrong = [f"the outcome {state.outcome!r} is not known here"]
    else:
        wrong = mistakes(form, state.result)
    if not wrong:
        return AgentState(**{**vars(state), "outcome": state.outcome or "form"})
    return AgentState(
        status="failed",
        cost=state.cost,
        unit=state.unit,
        read=state.read,
        failure=AgentFailure("form_not_met", "; ".join(wrong)),
    )

from typing import Any

from skein import Result, wait, when

FORM = {
    "type": "object",
    "properties": {"verdict": {"type": "string"}, "notes": {"type": "integer"}},
    "required": ["verdict", "notes"],
}


@when(
    "an agent is asked to {task}",
    drivers={"agent": ["start"]},
    outputs={"id": "required"},
)
def start_agent(ctx: Any, task: str) -> Result:
    """Start the agent and go on at once."""
    run = ctx.drivers.agent.start(task, ctx.idempotency_key, form=FORM)
    return Result(0, outputs={"id": run.id})


@wait(
    "for the agent {id}",
    drivers={"agent": ["state"]},
    outputs={"outcome": "required", "result": "required|dict", "cost": "float"},
    poll="1s",
    timeout="2h",
)
def wait_for_agent(ctx: Any, id: str) -> Result | bool:
    """Look how the agent stands, until it has ended."""
    state = ctx.drivers.agent.state(id)
    if not state.ended:
        return False
    if state.status != "done":
        reason = state.failure.message if state.failure else "the agent was stopped"
        return Result.fail(reason)
    return Result(0, outputs={"outcome": state.outcome, "result": state.result, "cost": state.cost})

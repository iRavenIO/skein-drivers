from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake, run_flow

from skein_drivers_agent import Agent, AgentState, ScriptedAgent

HERE = Path(__file__).parent
FIXTURES = HERE.parent / "fixtures"
PROJECT = HERE / "project"
FORM = {
    "type": "object",
    "properties": {"verdict": {"type": "string"}, "notes": {"type": "integer"}},
    "required": ["verdict"],
}

# contract_suite returns a test class; pytest collects it by its name.
TestFakeAgent = contract_suite(
    Agent, lambda: fake(Agent, from_yaml=FIXTURES / "agent.yaml"), samples=FIXTURES / "agent.yaml"
)


def scripted() -> ScriptedAgent:
    return ScriptedAgent.from_yaml(FIXTURES / "runs.yaml")


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"task": " "}, "task is a text that is not empty"),
        ({"key": ""}, "key is a text that is not empty"),
        ({"key": "k" * 201}, "key has 201 characters, and 200 are allowed"),
        ({"profile": ""}, "profile is a text"),
        ({"form": {"type": "string"}}, 'form is a JSON schema of the type "object"'),
        ({"form": {"type": "object", "required": "a"}}, "form is no JSON schema"),
        ({"form": {"type": "object", "default": math.nan}}, "form is no JSON"),
        ({"tools": "git"}, "tools is a list of names"),
        ({"tools": [1]}, "tools is a list of names"),
        ({"ceiling": 0}, "ceiling is a number above 0, not 0"),
        ({"ceiling": math.nan}, "ceiling is a number above 0, not nan"),
        ({"ceiling": True}, "ceiling is a number above 0, not True"),
        ({"place": {}}, "place has the lists read and write"),
        ({"place": {"run": []}}, "place has the lists read and write"),
        ({"place": {"read": "src"}}, "place.read is a list of names"),
    ],
)
def test_a_wrong_start_is_refused(change: dict[str, Any], message: str) -> None:
    agent = scripted()
    with pytest.raises(DriverError, match=message) as error:
        agent.start(**{"task": "Look.", "key": "k", **change})
    assert error.value.kind == "invalid_request"
    assert agent.started == 0


@pytest.mark.parametrize("name", ["form", "tools", "ceiling", "place"])
def test_a_feature_that_an_implementation_lacks_is_refused_by_name(name: str) -> None:
    class Plain(ScriptedAgent):
        features = frozenset({"form", "tools", "ceiling", "place"} - {name})

    given: dict[str, Any] = {"form": FORM, "tools": ["git"], "ceiling": 5, "place": {"read": ["."]}}
    agent = Plain([[{"status": "done"}]])
    with pytest.raises(DriverError, match=f"Plain has no {name}"):
        agent.start("Look.", "k", **{name: given[name]})
    with pytest.raises(DriverError, match="Plain has no answer"):
        agent.answer("run-1", "yes")
    assert agent.started == 0


def test_a_script_goes_on_with_each_ask() -> None:
    agent = scripted()
    run = agent.start("Look.", "k", form=FORM)
    states = [agent.state(run.id) for _ in range(4)]
    assert [state.status for state in states] == ["running", "running", "done", "done"]
    assert (states[-1].outcome, states[-1].result) == ("form", {"verdict": "good", "notes": 2})
    assert [state.cost for state in states] == [1, 2, 2, 2]
    assert states[-1].read.places == ["src/"]


def test_one_key_gives_one_run() -> None:
    agent = scripted()
    first, second = agent.start("Look.", "k"), agent.start("Another task.", "k")
    assert first == second
    assert agent.start("Look.", "another").id != first.id
    assert agent.started == 2


def test_a_run_waits_for_its_answer() -> None:
    agent = scripted()
    agent.start("Look.", "first")
    id = agent.start("Look.", "k", form=FORM).id
    for _ in range(3):
        state = agent.state(id)
        assert (state.status, state.ended) == ("waiting", False)
        assert state.question is not None and state.question.link == "https://agents.test/q1"
    agent.answer(id, "main")
    assert agent.answers(id) == ["main"]
    done = agent.state(id)
    assert (done.status, done.outcome) == ("done", "cannot")
    assert done.result["missing"] == ["the branch"]
    with pytest.raises(DriverError, match="waits for nothing"):
        agent.answer(id, "main")


def test_a_stop_ends_a_run_and_changes_none_that_has_ended() -> None:
    agent = scripted()
    first = agent.start("Look.", "a").id
    agent.stop(first)
    agent.stop(first)
    assert agent.state(first).status == "stopped"
    agent.start("Look.", "b")
    failed = agent.start("Look.", "c").id
    agent.stop(failed)
    state = agent.state(failed)
    assert state.failure is not None
    assert (state.status, state.failure.reason) == ("failed", "ceiling")
    with pytest.raises(DriverError) as error:
        agent.state("run-9")
    assert error.value.kind == "not_found"


def test_a_result_that_does_not_fit_its_form_has_failed() -> None:
    agent = ScriptedAgent([[{"status": "done", "result": {"notes": "two"}}]])
    state = agent.state(agent.start("Look.", "k", form=FORM).id)
    assert state.failure is not None
    assert (state.status, state.result, state.failure.reason) == ("failed", None, "form_not_met")
    assert "'verdict' is a required property" in state.failure.message
    assert "$.notes: 'two' is not of type 'integer'" in state.failure.message


def test_a_form_loads_nothing() -> None:
    form = {"type": "object", "properties": {"a": {"$ref": "https://forms.test/a.json"}}}
    agent = ScriptedAgent([[{"status": "done", "result": {"a": 1}}]])
    state = agent.state(agent.start("Look.", "k", form=form).id)
    assert state.failure is not None
    assert "names something outside itself" in state.failure.message


def test_a_flow_starts_an_agent_pauses_and_goes_on() -> None:
    agent = scripted()
    result = run_flow(
        PROJECT / "flows" / "review.skein", {}, drivers={"agent": agent}, root=PROJECT
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("review") == {
        "outcome": "form",
        "result": {"verdict": "good", "notes": 2},
        "cost": 2.0,
    }
    assert agent.started == 1


def test_a_flow_ends_with_the_reason_of_the_agent() -> None:
    agent = ScriptedAgent([[{"status": "failed", "failure": {"reason": "x", "message": "No."}}]])
    result = run_flow(
        PROJECT / "flows" / "review.skein", {}, drivers={"agent": agent}, root=PROJECT
    )
    assert result.status == "failed"
    assert "No." in result.explain()


def test_an_empty_script_is_refused() -> None:
    empty: list[Any] = [[], [[]]]
    for runs in empty:
        with pytest.raises(ValueError, match="one run or more"):
            ScriptedAgent(runs)
    assert AgentState("done").ended

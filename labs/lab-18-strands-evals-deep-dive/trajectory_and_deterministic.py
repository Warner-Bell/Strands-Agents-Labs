#!/usr/bin/env python3
"""
Lab 18: Strands Evals Deep Dive - Trajectory + Deterministic Evaluators
============================================================================
Lab 7's `strands_evals_intro.py` covered the basics: Case, Experiment, and
OutputEvaluator (LLM-as-a-judge scoring against a rubric). This lab goes
deeper into two more evaluator families:

1. TrajectoryEvaluator - did the agent call the RIGHT TOOLS in the RIGHT
   ORDER? Judged by an LLM against a rubric, using extractors to keep the
   trajectory description small so it doesn't blow up the judge's context.
2. Deterministic evaluators (Equals, Contains, ToolCalled, ...) - fast,
   free, code-based checks with no LLM judge at all, ideal for CI/CD
   regression gates.

Install:
    pip install strands-agents-evals

Run from the /labs root directory:
    python lab-18-strands-evals-deep-dive/trajectory_and_deterministic.py
"""

from strands import Agent
from strands_evals import Case, Experiment
from strands_evals.evaluators import Contains, ToolCalled, TrajectoryEvaluator
from strands_evals.extractors import tools_use_extractor
from strands_tools import calculator, current_time


def run_deterministic_demo() -> None:
    print("=== Part 1: Deterministic Evaluators (no LLM judge) ===\n")

    cases = [
        Case[str, str](
            name="capital-check",
            input="What is the capital of France? Answer in one short sentence.",
            expected_output="Paris",
        ),
    ]

    # Fast, free, code-based checks - no LLM call, no judge, deterministic
    # output for the same input every time. Great as a first-pass CI gate
    # before spending money on LLM-judge evaluators.
    #
    # Note: Experiment requires unique evaluator names when using more
    # than one instance of the same Evaluator subclass - pass `name=...`
    # explicitly to each (verified: omitting this raises
    # "Evaluator names must be unique within an experiment").
    evaluators = [
        Contains(value="Paris", case_sensitive=False, name="contains_paris"),
        Contains(value="France", case_sensitive=False, name="contains_france"),
    ]

    def get_response(case: Case) -> str:
        agent = Agent(callback_handler=None)
        return str(agent(case.input))

    experiment = Experiment[str, str](cases=cases, evaluators=evaluators)
    report = experiment.run_evaluations(get_response)
    report.run_display()
    print()


def run_trajectory_demo() -> None:
    print("=== Part 2: Trajectory Evaluation (tool usage) ===\n")

    def get_response_with_tools(case: Case) -> dict:
        agent = Agent(
            tools=[calculator, current_time],
            system_prompt="You are a helpful assistant. Use tools when appropriate.",
            callback_handler=None,
        )
        response = agent(case.input)
        # Extract just the tool names used, not the full raw message
        # history - keeps the judge's context small and cheap.
        trajectory = tools_use_extractor.extract_agent_tools_used_from_messages(agent.messages)
        return {"output": str(response), "trajectory": trajectory}

    cases = [
        Case[str, str](
            name="calculation-1",
            input="What is 15% of 230?",
            expected_trajectory=["calculator"],
            metadata={"category": "math"},
        ),
        Case[str, str](
            name="time-1",
            input="What time is it right now?",
            expected_trajectory=["current_time"],
            metadata={"category": "time"},
        ),
        Case[str, str](
            name="multi-tool-1",
            input="What time is it and what is 25 * 48?",
            expected_trajectory=["current_time", "calculator"],
            metadata={"category": "multi_tool"},
        ),
    ]

    evaluator = TrajectoryEvaluator(
        rubric="""
        Evaluate the tool usage trajectory:
        1. Correct tool selection - Were the right tools chosen for the task?
        2. Proper sequence - Were tools used in a logical order?
        3. Efficiency - Were unnecessary tools avoided?

        Score 1.0 if optimal tools used correctly.
        Score 0.5 if correct tools used but suboptimal sequence.
        Score 0.0 if wrong tools used or major inefficiencies.
        """,
        include_inputs=True,
    )

    # Give the evaluator a compact tool description so the judge doesn't
    # need the full tool schemas to reason about trajectories.
    sample_agent = Agent(tools=[calculator, current_time])
    tool_descriptions = tools_use_extractor.extract_tools_description(sample_agent, is_short=True)
    evaluator.update_trajectory_description(tool_descriptions)

    # Also demonstrate a deterministic trajectory check alongside the
    # LLM-judged one - the same "combine deterministic + LLM" pattern
    # shown in the OutputEvaluator demo above.
    evaluators = [evaluator, ToolCalled(tool_name="calculator")]

    experiment = Experiment[str, str](cases=cases, evaluators=evaluators)
    report = experiment.run_evaluations(get_response_with_tools)
    report.run_display()

    print(f"\nOverall pass rate: {sum(report.test_passes) / len(report.test_passes):.2%}")


def main() -> None:
    print("=== Lab 18: Strands Evals Deep Dive ===\n")

    run_deterministic_demo()
    run_trajectory_demo()

    print("""
    💡 KEY TAKEAWAYS:
    - Deterministic evaluators (Equals, Contains, StartsWith, ToolCalled,
      StateEquals) run in-process, cost nothing, and are perfectly
      reproducible - ideal as a fast CI gate BEFORE running expensive
      LLM-judge evaluators on cases that pass the cheap checks.
    - TrajectoryEvaluator judges the SEQUENCE of tool calls, not just the
      final text output - critical for agents where "used the wrong tool
      but got a lucky right answer anyway" should count as a failure.
    - `tools_use_extractor` keeps trajectories and tool descriptions
      compact so the judge's own context window doesn't balloon on
      agents with many tools or long conversations.
    - Mixing deterministic + LLM evaluators in one Experiment (as shown
      in Part 2) is a common, supported pattern - not either/or.

    Next: see red_teaming_intro.py in this lab for adversarial safety
    testing with the same Evals SDK.
    """)


if __name__ == "__main__":
    main()

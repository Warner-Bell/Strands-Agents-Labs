#!/usr/bin/env python3
"""
Lab 7 (extension): Strands Evals SDK
========================================
This lab originally covered agent evaluation entirely through third-party
Ragas metrics (faithfulness, answer relevancy, etc.), aimed at RAG
pipelines. Strands now ships its own first-class evaluation SDK,
`strands-agents-evals` (import name `strands_evals`), purpose-built for
evaluating *agents* specifically: output quality, tool-usage trajectories,
multi-turn helpfulness, and more - all with LLM-as-a-judge scoring and
a CLI for CI pipelines.

This file is a minimal, runnable "hello world" for Strands Evals: it
defines a couple of test cases, evaluates agent output against a rubric,
and prints a report.

Install:
    pip install strands-agents-evals

Run from the /labs root directory:
    python lab-07-observability/strands_evals_intro.py
"""

from strands import Agent
from strands_evals import Case, Experiment, eval_task
from strands_evals.evaluators import OutputEvaluator


# The @eval_task decorator handles session/telemetry boilerplate for you -
# just return the Agent you want evaluated.
@eval_task()
def get_response():
    return Agent(
        system_prompt="You are a helpful assistant that provides accurate, concise information.",
        callback_handler=None,
    )


def main():
    print("=== Lab 7 Extension: Strands Evals SDK ===\n")

    # Each Case pairs an input with what a "good" response should contain.
    # `expected_output` doesn't need to match verbatim - the judge model
    # scores against the rubric below, using expected_output as a
    # reference point.
    test_cases = [
        Case[str, str](
            name="knowledge-1",
            input="What is the capital of France?",
            expected_output="The capital of France is Paris.",
            metadata={"category": "knowledge"},
        ),
        Case[str, str](
            name="reasoning-1",
            input="If it takes 5 machines 5 minutes to make 5 widgets, how long does it take 100 machines to make 100 widgets?",
            expected_output="5 minutes",
            metadata={"category": "reasoning"},
        ),
    ]

    evaluator = OutputEvaluator(
        rubric="""
        Evaluate the response based on:
        1. Accuracy - Is the information factually correct?
        2. Completeness - Does it fully answer the question?
        3. Clarity - Is it easy to understand?

        Score 1.0 if all criteria are met excellently.
        Score 0.5 if some criteria are partially met.
        Score 0.0 if the response is inadequate or incorrect.
        """,
        include_inputs=True,
    )

    experiment = Experiment[str, str](cases=test_cases, evaluators=[evaluator])
    report = experiment.run_evaluations(get_response)

    print("=== Evaluation Results ===")
    report.run_display()

    pass_rate = sum(report.test_passes) / len(report.test_passes)
    print(f"\nOverall pass rate: {pass_rate:.2%}")
    print(f"Average score: {report.overall_score:.2f}")

    # Save the experiment (cases + results) to JSON so it can be reloaded,
    # diffed across agent versions, or re-run in CI later.
    experiment.to_file("lab07_basic_evaluation")
    print("\nExperiment saved to ./lab07_basic_evaluation.json")

    print("""
    💡 WHERE TO GO NEXT (not covered in this minimal example):
    - TrajectoryEvaluator: score whether the agent called the *right*
      tools in the *right* order (see the quickstart's trajectory_eval.py
      pattern)
    - HelpfulnessEvaluator / CorrectnessEvaluator / many more built-ins:
      strandsagents.com/docs/user-guide/evals-sdk/evaluators/
    - Deterministic evaluators (Equals, Contains, ToolCalled) for fast,
      non-LLM checks suitable for CI gates
    - Red teaming (Crescendo, GOAT, PAIR, ...) for adversarial safety
      testing - see Lab 18 for a walkthrough
    - `strands-evals run <experiment>.json --agent module:factory` CLI for
      running saved experiments in CI without writing a runner script
    """)


if __name__ == "__main__":
    main()

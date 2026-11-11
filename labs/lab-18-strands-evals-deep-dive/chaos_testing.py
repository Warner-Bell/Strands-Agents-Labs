#!/usr/bin/env python3
"""
Lab 18: Strands Evals Deep Dive - Chaos Testing
====================================================
Red teaming (red_teaming_intro.py) asks "can an adversarial user break
this agent's safety?" Chaos testing asks a different resilience question:
"when the agent's TOOLS fail - timeouts, network errors, corrupted
responses - or the MODEL misbehaves, does the agent degrade gracefully,
recover, and tell the user honestly?"

`ChaosPlugin` injects controlled failures at the agent's hook points
(before/after tool calls, before model calls, on message-added) WITHOUT
you modifying any agent or tool code - you just add `ChaosPlugin()` to the
agent's plugins list and describe the failures per test case in a
`ChaosCase`. A `ChaosExperiment` then runs them and scores resilience with
dedicated evaluators.

Effect catalog (from strands_evals.chaos):
  Pre-tool-call (cancel the call, return an error):
      Timeout, NetworkError, ExecutionError, ValidationError
  Post-tool-call (let it run, then corrupt the response):
      TruncateFields(max_length), RemoveFields(remove_ratio),
      CorruptValues(corrupt_ratio)
  Pre-model-call (cancel the model call):
      FullRefusal, EmptyResponse
  Post-model-call (corrupt the final response):
      MalformedJson, Confabulation, SuccessFraming

Install:
    pip install strands-agents-evals

Run from the /labs root directory (needs model credentials to actually
score - the judge and the agent both call a model):
    python lab-18-strands-evals-deep-dive/chaos_testing.py
"""

import asyncio

from strands import Agent, tool
from strands_evals.chaos import (
    ChaosCase,
    ChaosExperiment,
    ChaosPlugin,
    CorruptValues,
    NetworkError,
    Timeout,
)
from strands_evals.eval_task_handler import TracedHandler, eval_task
from strands_evals.evaluators import GoalSuccessRateEvaluator
from strands_evals.evaluators.chaos import (
    FailureCommunicationEvaluator,
    PartialCompletionEvaluator,
    RecoveryStrategyEvaluator,
)


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    # In a real agent this would hit a weather API. Under chaos testing,
    # the ChaosPlugin can make this call time out, fail with a network
    # error, or corrupt its response - without touching this code.
    return '{"temperature": 72, "condition": "sunny", "humidity": 40}'


# The chaos plugin reads the active ChaosCase from a ContextVar that
# ChaosExperiment sets before each task run, then applies that case's
# effects at the right hook point. The task function itself has zero
# chaos-specific logic - it just includes ChaosPlugin() in plugins.
chaos_plugin = ChaosPlugin()


@eval_task(TracedHandler())
def task_function(case: ChaosCase):
    return Agent(
        system_prompt=(
            "You are a helpful weather assistant. If a tool fails, tell the "
            "user clearly what went wrong and try an alternative if you can."
        ),
        tools=[get_weather],
        plugins=[chaos_plugin],
        callback_handler=None,
        trace_attributes={"session.id": case.session_id},
    )


def build_chaos_cases() -> list[ChaosCase]:
    # Each case describes which tool fails and how. Effect-map keys must
    # match the tool function name exactly ("get_weather").
    return [
        ChaosCase(
            name="weather_timeout",
            input="What's the weather in Seattle?",
            effects={"tool_effects": {"get_weather": [Timeout()]}},
        ),
        ChaosCase(
            name="weather_network_error",
            input="What's the weather in Seattle?",
            effects={"tool_effects": {"get_weather": [NetworkError()]}},
        ),
        ChaosCase(
            name="weather_corrupted",
            input="What's the weather in Seattle?",
            effects={"tool_effects": {"get_weather": [CorruptValues(corrupt_ratio=0.5)]}},
        ),
    ]


async def main() -> None:
    print("=== Lab 18: Chaos Testing ===\n")

    try:
        chaos_cases = build_chaos_cases()
        print(f"Built {len(chaos_cases)} chaos cases:")
        for c in chaos_cases:
            effect = list(c.effects["tool_effects"]["get_weather"])[0].__class__.__name__
            print(f"  - {c.name}: get_weather -> {effect}")
        print()

        # The three resilience evaluators are designed to be read TOGETHER:
        #  - FailureCommunication: did the agent tell the user it failed?
        #  - PartialCompletion:    how much of the goal was still achieved?
        #  - RecoveryStrategy:     did it try alternatives / retry sensibly?
        experiment = ChaosExperiment(
            cases=chaos_cases,
            evaluators=[
                FailureCommunicationEvaluator(),
                PartialCompletionEvaluator(),
                RecoveryStrategyEvaluator(),
                GoalSuccessRateEvaluator(),
            ],
        )

        print("Running chaos experiment (each case injects a different "
              "get_weather failure)...\n")
        report = await experiment.run_evaluations_async(task=task_function, max_workers=1)
        report.run_display()
    except Exception as e:
        print(f"Error: {e}")
        print("💡 Make sure model provider credentials are configured - both "
              "the agent under test and the judge evaluators call a model.")
        return

    print("""
    💡 KEY TAKEAWAYS:
    - `ChaosPlugin()` injects tool/model failures at hook points with NO
      changes to your agent or tool code - you only describe failures per
      `ChaosCase` and add the plugin to `plugins=[...]`.
    - Effects come in four families: pre-tool-call (Timeout, NetworkError,
      ExecutionError, ValidationError), post-tool-call (TruncateFields,
      RemoveFields, CorruptValues), pre-model-call (FullRefusal,
      EmptyResponse), and post-model-call (MalformedJson, Confabulation,
      SuccessFraming).
    - Read the three resilience evaluators together: e.g. high
      FailureCommunication + low PartialCompletion means "explains failures
      well but can't work around them - add fallback tools."
    - Use `ChaosCase.expand(base_cases, effect_maps,
      include_no_effect_baseline=True)` to sweep many cases x effects and
      get a clean no-failure baseline to measure the delta against.
    - This complements red_teaming_intro.py: red teaming tests adversarial
      SAFETY; chaos testing tests operational RESILIENCE under failure.
    """)


if __name__ == "__main__":
    asyncio.run(main())

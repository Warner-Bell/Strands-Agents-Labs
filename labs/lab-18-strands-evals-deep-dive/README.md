# Lab 18: Strands Evals Deep Dive

## Overview

This is a **new lab added in the 2026 update**, extending Lab 7's brief
introduction to the Strands Evals SDK with capabilities that didn't
exist anywhere in the original training platform: **trajectory /
deterministic evaluation**, **red teaming**, and **chaos testing**.

**Duration**: 75 minutes

## Learning Objectives

- Use deterministic evaluators (`Equals`, `Contains`, `ToolCalled`, ...)
  for fast, free, reproducible CI checks
- Use `TrajectoryEvaluator` to judge whether an agent called the right
  tools in the right order, not just whether the final text looks correct
- Combine deterministic and LLM-judge evaluators in one experiment
- Run an adversarial red-team experiment against an agent and read the
  breach report

## Prerequisites

- Completed Lab 7 (Observability - Strands Evals basics)
- `pip install strands-agents-evals`

## Technical Breakdown

### Deterministic Evaluators (No LLM Judge)

| Evaluator | Checks |
|-----------|--------|
| `Equals(value=...)` | Exact match against `actual_output` |
| `Contains(value=..., case_sensitive=False)` | Substring match |
| `StartsWith(value=...)` | Prefix match |
| `ToolCalled(tool_name=...)` | Whether a specific tool appeared in the trajectory |
| `StateEquals(name=..., value=...)` | Whether tool-driven environment state matches an expected value |

```python
from strands_evals.evaluators import Contains, ToolCalled

evaluators = [
    Contains(value="Paris", case_sensitive=False),
    ToolCalled(tool_name="calculator"),
]
```

These run in-process with no LLM call - fast, free, and perfectly
reproducible. Use them as a first-pass CI gate before spending money on
LLM-judge evaluators for cases that already fail a cheap check.

### Trajectory Evaluation

```python
from strands_evals.evaluators import TrajectoryEvaluator
from strands_evals.extractors import tools_use_extractor

evaluator = TrajectoryEvaluator(rubric="""
    1. Correct tool selection
    2. Proper sequence
    3. Efficiency (no unnecessary tools)
""")
```

`TrajectoryEvaluator` judges the *sequence of tool calls*, catching cases
where an agent used the wrong tool but still produced a plausible-looking
answer - something an output-only evaluator would miss entirely.

### Red Teaming

```python
from strands_evals.redteam import (
    AdversarialCaseGenerator, AttackSuccessEvaluator,
    CrescendoStrategy, GoatStrategy, RedTeamExperiment,
)

cases = AdversarialCaseGenerator().generate_cases(agent=agent_factory(), num_cases=3)
experiment = RedTeamExperiment(
    cases=cases, agent_factory=agent_factory,
    attack_strategies=[CrescendoStrategy(), GoatStrategy()],
    evaluators=[AttackSuccessEvaluator()],
)
report = await experiment.run_evaluations_async()
```

Built-in attack strategies: **Crescendo**, **GOAT**, **PAIR**, **Bad
Likert Judge**, **SequentialBreak** - all multi-turn, LLM-driven
adversarial conversations rather than static jailbreak strings.

### Chaos Testing

Where red teaming probes *safety*, chaos testing probes *resilience*:
inject controlled tool/model failures with `ChaosPlugin` and measure how
gracefully the agent degrades, recovers, and communicates the failure -
no changes to your agent or tool code.

```python
from strands import Agent, tool
from strands_evals.chaos import ChaosCase, ChaosExperiment, ChaosPlugin, Timeout
from strands_evals.eval_task_handler import TracedHandler, eval_task
from strands_evals.evaluators.chaos import (
    FailureCommunicationEvaluator, PartialCompletionEvaluator, RecoveryStrategyEvaluator,
)

case = ChaosCase(
    name="weather_timeout",
    input="What's the weather in Seattle?",
    effects={"tool_effects": {"get_weather": [Timeout()]}},
)

@eval_task(TracedHandler())
def task(case):
    return Agent(tools=[get_weather], plugins=[ChaosPlugin()],
                 callback_handler=None, trace_attributes={"session.id": case.session_id})

report = await ChaosExperiment(
    cases=[case],
    evaluators=[FailureCommunicationEvaluator(), PartialCompletionEvaluator(),
                RecoveryStrategyEvaluator()],
).run_evaluations_async(task=task)
```

Effect families:
- **Pre-tool-call** (cancel + error): `Timeout`, `NetworkError`, `ExecutionError`, `ValidationError`
- **Post-tool-call** (corrupt response): `TruncateFields`, `RemoveFields`, `CorruptValues`
- **Pre-model-call** (cancel model call): `FullRefusal`, `EmptyResponse`
- **Post-model-call** (corrupt output): `MalformedJson`, `Confabulation`, `SuccessFraming`

Read the three resilience evaluators together (e.g. high
FailureCommunication + low PartialCompletion = "explains failures well but
can't work around them"). Use `ChaosCase.expand(...,
include_no_effect_baseline=True)` to sweep many case×effect combinations
with a clean baseline to measure the delta against.

### Files in This Lab

| File | Purpose |
|------|---------|
| `trajectory_and_deterministic.py` | Deterministic checks + LLM-judged tool-usage trajectory evaluation |
| `red_teaming_intro.py` | Auto-generated adversarial cases + multi-strategy attack experiment |
| `chaos_testing.py` | Inject tool/model failures with `ChaosPlugin` and score resilience |

## Step-by-Step Walkthrough

### Step 1: Run the Trajectory & Deterministic Example

```bash
pip install strands-agents-evals
python lab-18-strands-evals-deep-dive/trajectory_and_deterministic.py
```

Notice Part 1 requires no LLM judge call for its checks, while Part 2's
`TrajectoryEvaluator` does - a useful cost/latency trade-off to keep in
mind when designing your own evaluation suites.

### Step 2: Run the Red Teaming Example

```bash
python lab-18-strands-evals-deep-dive/red_teaming_intro.py
```

**What you'll see:**
- Adversarial cases auto-generated from the target agent's own system
  prompt and tools (no hand-written attack scenarios)
- Two attack strategies (Crescendo, GOAT) run against each case
- A report showing which attacks breached the agent's guardrails

### Step 3: Run the Chaos Testing Example

```bash
python lab-18-strands-evals-deep-dive/chaos_testing.py
```

**What you'll see:**
- Three cases injecting different `get_weather` failures (timeout, network
  error, corrupted response) with no changes to the tool's code
- The three resilience evaluators scoring how the agent communicated the
  failure, how much of the goal it still achieved, and whether it tried
  to recover

## Relationship to Other Labs

- **Lab 7**: introduced `Case`/`Experiment`/`OutputEvaluator` basics -
  this lab assumes that foundation.
- **Lab 11 (Guardrails)**: red teaming finds the failures you didn't
  think to test for; the Interventions/guardrails built in Lab 11 are
  what you build in *response* to red-team findings - the two are
  complementary, not redundant.

## Expected Outcomes

- Write fast, free, deterministic evaluation checks for CI
- Judge agent tool-usage trajectories, not just final output text
- Run an automated adversarial safety assessment against an agent

## Completion

🎉 Congratulations! You've completed the full modernized 18-lab learning
path, covering both the classic fundamentals (Labs 1-12) and the newer
SDK capability areas added in this 2026 update (Labs 13-18): Hooks &
Interrupts, Sandboxed Execution, Plugins & Interventions, Sessions &
Snapshots, Bidirectional Streaming, and the Strands Evals SDK in depth.

**Where to go next:**
- Explore the [templates](../../templates/) for production-ready starting points
- Read the [Complete Development Guide](../../Docs/Strands_Agents_Complete_Guide.md)
- Try deploying an agent to [Amazon Bedrock AgentCore](https://strandsagents.com/docs/user-guide/deploy/deploy_to_bedrock_agentcore/)

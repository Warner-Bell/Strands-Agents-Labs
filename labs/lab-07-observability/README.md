# Lab 7: Observability and Evaluation

> **2026 update:** this lab originally covered observability and
> evaluation entirely through third-party tools (hand-rolled metrics +
> Langfuse for tracing, Ragas for RAG evaluation). The SDK now emits
> native OpenTelemetry traces/metrics out of the box, and Strands ships
> its own dedicated evaluation SDK (`strands-agents-evals`) purpose-built
> for agents. This lab now covers all four: hand-rolled metrics (for
> understanding fundamentals), native OTEL, Langfuse/Ragas (still fully
> supported, especially for RAG-specific metrics), and Strands Evals.

## Technical Breakdown

This lab covers monitoring, tracing, and evaluating agent performance - starting with hand-rolled instrumentation, then native OpenTelemetry, then the dedicated Strands Evals SDK, with Langfuse/Ragas retained as a third-party option.

### Why Observability Matters

Without observability, agents are black boxes:
- You can't see why an agent made a decision
- You can't measure response quality
- You can't identify performance bottlenecks
- You can't debug production issues

### Observability Stack

```
┌─────────────────────────────────────────────────────┐
│                    Your Agent                        │
└─────────────────────┬───────────────────────────────┘
                      │ traces, metrics, logs
                      ↓
┌─────────────────────────────────────────────────────┐
│                   Langfuse                           │
│  - Trace every LLM call                             │
│  - Track token usage and costs                      │
│  - Monitor latency                                  │
│  - Debug conversation flows                         │
└─────────────────────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────┐
│                    Ragas                             │
│  - Evaluate response quality                        │
│  - Measure faithfulness                             │
│  - Check answer relevancy                           │
│  - Score context precision                          │
└─────────────────────────────────────────────────────┘
```

### Langfuse Integration

Langfuse provides tracing for LLM applications:

```python
from langfuse import Langfuse
from strands import Agent

# Initialize Langfuse client
langfuse = Langfuse(
    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
    secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
    host=os.getenv("LANGFUSE_HOST")
)

# Create traced agent
agent = Agent()

# Traces are automatically captured
response = agent("What is machine learning?")
```

### What Gets Traced

- **Input/Output**: Every prompt and response
- **Token Usage**: Input tokens, output tokens, total
- **Latency**: Time for each LLM call
- **Tool Calls**: Which tools were invoked
- **Errors**: Any failures with stack traces

### RAG Evaluation with Ragas

For RAG (Retrieval-Augmented Generation) systems:

```python
# Ragas metrics
- Faithfulness: Does the answer match the retrieved context?
- Answer Relevancy: Is the answer relevant to the question?
- Context Precision: Is the retrieved context relevant?
- Context Recall: Did we retrieve all necessary information?
```

### Key Metrics to Track

| Metric | What It Measures | Target |
|--------|------------------|--------|
| Latency | Response time | < 3 seconds |
| Token Usage | Cost per query | Minimize |
| Faithfulness | Accuracy to sources | > 0.8 |
| Relevancy | Answer quality | > 0.8 |
| Error Rate | Failed queries | < 1% |

### Native OpenTelemetry (no third-party account required)

Every model call and tool call is already an OTEL span with `gen_ai.*`
attributes (system prompt, model id, token usage, tool inputs/outputs,
timing) - you don't have to instrument anything by hand:

```python
from strands import Agent
from strands.telemetry import StrandsTelemetry

telemetry = StrandsTelemetry()
telemetry.setup_console_exporter()   # print spans to stdout, zero setup

agent = Agent(trace_attributes={"session.id": "abc123"})
result = agent("What is 25 * 4?")

# Real, SDK-sourced metrics - not a character-count token estimate:
print(result.metrics.accumulated_usage)   # {'inputTokens': ..., 'outputTokens': ..., ...}
```

Swap `setup_console_exporter()` for `setup_otlp_exporter()` (reads
`OTEL_EXPORTER_OTLP_*` env vars) to ship the same spans to Langfuse,
an OpenTelemetry Collector, CloudWatch, or any other OTEL-compatible
backend - a one-line change, not a rewrite.

### Strands Evals SDK (native agent evaluation)

```bash
pip install strands-agents-evals
```

```python
from strands import Agent
from strands_evals import Case, Experiment, eval_task
from strands_evals.evaluators import OutputEvaluator

@eval_task()
def get_response():
    return Agent(system_prompt="You are a helpful assistant.", callback_handler=None)

cases = [Case[str, str](name="knowledge-1", input="Capital of France?", expected_output="Paris")]
evaluator = OutputEvaluator(rubric="Score 1.0 if accurate and complete, else lower.")

report = Experiment[str, str](cases=cases, evaluators=[evaluator]).run_evaluations(get_response)
report.run_display()
```

Strands Evals ships 20+ built-in evaluators (output quality, tool-call
trajectories, helpfulness, correctness, harmfulness, and more), plus a
`strands-evals` CLI for CI pipelines, red-teaming attack strategies, and
tool/user simulators. This is now the recommended path for evaluating
*agent* behavior specifically - Ragas remains a solid choice for
classic RAG-retrieval metrics (faithfulness to retrieved context,
context precision/recall).

### Files in This Lab

| File | Purpose |
|------|---------|
| `observable_agent.py` | Hand-rolled metrics tracking and structured logging (fundamentals) |
| `otel_observability.py` | Native OpenTelemetry tracing + real `AgentResult.metrics` |
| `strands_evals_intro.py` | Minimal working example of the native Strands Evals SDK |
| `challenge_observability.py` | Fill-in-the-blank exercise for implementing observability |
| `challenge_observability_solution.py` | Complete solution for the challenge exercise |

---

## Overview
Learn to monitor, trace, and evaluate Strands agents using Langfuse for observability and Ragas for performance evaluation.

## Learning Objectives
- Implement agent observability with Langfuse
- Build RAG systems with vector databases
- Evaluate agent performance with Ragas metrics
- Create comprehensive monitoring dashboards

## Prerequisites
- Completed Labs 1-6
- Langfuse account and API keys
- Understanding of RAG architecture
- Vector database concepts

## Step-by-Step Walkthrough

### Step 1: Run the Observable Agent Example

**What this demonstrates:** Adding observability to agents with metrics tracking, structured logging, and performance monitoring. Shows how to measure agent behavior in production.

**First, open and review the file:** `lab-07-observability/observable_agent.py`

Study the metrics tracking class and how callbacks capture agent events.

**Run from the /labs root directory:**
```bash
python lab-07-observability/observable_agent.py
```

**What you'll see:**
- Request count and timing metrics
- Token usage tracking
- Structured JSON logs
- Performance data for each query
- Real-time monitoring output

**Try asking multiple questions to see metrics accumulate:**
- "What is machine learning?"
- "Explain neural networks"
- "How does AI training work?"

### Step 2: Langfuse Setup (Optional - Cloud Observability)
1. **Create Account**: https://langfuse.com
2. **Get API Keys**: Public key, secret key, host URL
3. **Configure Environment**:
   ```bash
   # Add to .env
   LANGFUSE_PUBLIC_KEY=your_public_key
   LANGFUSE_SECRET_KEY=your_secret_key
   LANGFUSE_HOST=https://cloud.langfuse.com
   ```

### Step 2: Enable Tracing
```python
from langfuse import Langfuse

langfuse = Langfuse()

# Your agent calls are now traced
agent = Agent()
response = agent("Your query here")

# View traces in Langfuse dashboard
```

### Step 3: Evaluate with Ragas (RAG-specific metrics)

Ragas is not in the shared `labs/requirements.txt` (its dependency chain does not
install cleanly on Python 3.14). Add it for this step: `pip install ragas`.

```python
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy

# Evaluate your RAG system
results = evaluate(
    dataset,
    metrics=[faithfulness, answer_relevancy]
)
```

### Step 4: Run the Native OTEL Example

**What this demonstrates:** Real OpenTelemetry spans and SDK-sourced
metrics, with zero manual instrumentation.

**Run from the /labs root directory:**
```bash
python lab-07-observability/otel_observability.py
```

Compare the printed spans and `AgentResult.metrics` values against the
hand-rolled `AgentMetrics`/`StructuredLogger` classes in
`observable_agent.py` - notice the token counts here come from the model
provider's real usage response, not a character-count estimate.

### Step 5: Run the Strands Evals Example

**What this demonstrates:** Evaluating agent *output quality* against a
rubric using the dedicated Strands Evals SDK, instead of Ragas's
RAG-focused metrics.

```bash
pip install strands-agents-evals
python lab-07-observability/strands_evals_intro.py
```

## Key Concepts
- **Observability**: Seeing inside agent operations
- **Tracing**: Following execution paths across calls
- **Evaluation Metrics**: Quantifying agent quality
- **Performance Monitoring**: Tracking improvements over time

## Langfuse Dashboard Features

- **Trace View**: See every LLM call in sequence
- **Cost Tracking**: Monitor spending by model
- **Latency Analysis**: Identify slow queries
- **Error Debugging**: Stack traces for failures
- **User Analytics**: Track usage patterns

## Expected Outcomes
- Monitor agent behavior in real-time
- Evaluate agent response quality
- Identify performance bottlenecks
- Build production-ready monitoring

## Step 4: Learn to Build Observable Agents

Add basic observability to your agents using the Python interactive shell.

### Part A: Interactive Python Shell Practice

**Start the Python shell:**
```bash
python3
```

**Add logging and metrics:**
```python
# Import Agent and logging
>>> from strands import Agent
>>> import time
>>> import json

# Create agent with timing
>>> agent = Agent()

# Track metrics
>>> start_time = time.time()
>>> print("Agent: ", end="")
>>> _ = agent("What is machine learning?")
>>> print()
>>> end_time = time.time()

>>> print(f"Response time: {end_time - start_time:.2f} seconds")

# Exit
>>> exit()
```

### Part B: Save Your Observable Agent

```bash
nano lab-07-observability/my_observable_agent.py
```

**Type this:**
```python
from strands import Agent
import time
import json

class ObservableAgent:
    def __init__(self):
        self.agent = Agent()
        self.metrics = {
            "total_requests": 0,
            "total_time": 0,
            "errors": 0
        }
    
    def query(self, user_input):
        self.metrics["total_requests"] += 1
        start_time = time.time()
        
        try:
            response = self.agent(user_input)
            elapsed = time.time() - start_time
            self.metrics["total_time"] += elapsed
            
            print(f"\n[Metrics] Time: {elapsed:.2f}s | Total requests: {self.metrics['total_requests']}")
            return response
        except Exception as e:
            self.metrics["errors"] += 1
            print(f"Error: {e}")
            return None

# Create observable agent
obs_agent = ObservableAgent()

print("Observable Agent Ready!\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = obs_agent.query(user_input)
    if response:
        print(f"Agent: {response}\n")

print(f"\nFinal Metrics: {json.dumps(obs_agent.metrics, indent=2)}")
```

**Run it:**
```bash
python lab-07-observability/my_observable_agent.py
```

**What You Just Learned:**
- How to track agent performance metrics
- How to measure response times
- How to log agent interactions
- Basic observability patterns

---

## 🏆 Challenge Exercise

**Objective**: Implement logging, metrics, and tracing for agents

**Skills Tested**:
- Implementing custom callback handlers for logging
- Tracking agent metrics (tokens, latency, tool usage)
- Creating structured logs for debugging
- Building observability dashboards

**Instructions**:
1. Open `lab-07-observability/challenge_observability.py` in your editor
2. Implement the AgentMetrics class
3. Create the ObservabilityCallback handler
4. Replace all `_____` blanks with correct code
5. Save the file
6. Run to see metrics and logs in action:
   ```bash
   python lab-07-observability/challenge_observability.py
   ```

## Next Steps
Proceed to Lab 8 to learn about production best practices.

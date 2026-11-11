#!/usr/bin/env python3
"""
Lab 7 (extension): Native OpenTelemetry Observability
========================================================
`observable_agent.py` in this lab hand-rolls metrics (character-count
token estimates, manual latency timers) and structured logs entirely in
user code, driven off a `callback_handler`. The SDK actually emits real
OpenTelemetry traces and metrics natively - every model call and tool call
is already a span with `gen_ai.*` attributes (system prompt, token usage,
tool inputs/outputs, latency) - you just need to point an exporter at it.

This file shows the native path: `StrandsTelemetry` wired to a console
exporter (so you can see spans locally with no backend to set up), plus
`AgentResult.metrics` for the same latency/token/tool-call numbers
`observable_agent.py` computed by hand - but sourced from the SDK itself
instead of estimated from string length.

For a production backend, swap the console exporter for an OTLP exporter
pointed at Langfuse, an OpenTelemetry Collector, CloudWatch, or any other
OTEL-compatible backend (see the commented block near the bottom).

Run from the /labs root directory:
    python lab-07-observability/otel_observability.py
"""

from dotenv import load_dotenv
from strands import Agent
from strands.telemetry import StrandsTelemetry
from strands_tools import calculator


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    DIM = '\033[2m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def main():
    load_dotenv()

    print("=== Lab 7 Extension: Native OpenTelemetry Observability ===\n")

    # StrandsTelemetry wires up a tracer provider for the whole process.
    # setup_console_exporter() prints spans to stdout - swap for
    # setup_otlp_exporter() to send them to a real backend instead (see
    # bottom of file).
    telemetry = StrandsTelemetry()
    telemetry.setup_console_exporter()
    print(f"{Colors.BLUE}OTEL console exporter enabled - spans will print below as they're created.{Colors.RESET}\n")

    system_prompt = """
    You are a helpful assistant. Provide concise, accurate answers.
    When asked about calculations, use the calculator tool.
    """

    agent = Agent(
        system_prompt=system_prompt,
        tools=[calculator],
        trace_attributes={
            "session.id": "lab-07-demo-session",
            "user.id": "lab-07-demo-user",
        },
    )
    print(f"{Colors.GREEN}✅ Agent ready (traced automatically){Colors.RESET}\n")

    test_queries = [
        "What is 25 * 4?",
        "Explain photosynthesis in one sentence.",
    ]

    print("=== Running Traced Queries ===\n")
    for i, query in enumerate(test_queries, 1):
        print(f"\n{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)

        try:
            result = agent(query)

            # AgentResult.metrics carries real, SDK-sourced numbers - not
            # a character-count estimate like observable_agent.py's
            # `len(response) // 4`.
            metrics = result.metrics
            usage = metrics.accumulated_usage
            print(f"\n{Colors.BLUE}📊 Real metrics from AgentResult.metrics:{Colors.RESET}")
            print(f"  Input tokens:  {usage.get('inputTokens', 'n/a')}")
            print(f"  Output tokens: {usage.get('outputTokens', 'n/a')}")
            print(f"  Total tokens:  {usage.get('totalTokens', 'n/a')}")
            print(f"  Cycles:        {metrics.cycle_count}")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")

    print(f"\n{Colors.MAGENTA}{'='*60}{Colors.RESET}")
    print(f"{Colors.MAGENTA}{Colors.BOLD}Look above for OTEL spans emitted by the console exporter.{Colors.RESET}")
    print(f"{Colors.MAGENTA}Each span carries gen_ai.* attributes: system prompt,{Colors.RESET}")
    print(f"{Colors.MAGENTA}model id, token usage, tool inputs/outputs, and timing -{Colors.RESET}")
    print(f"{Colors.MAGENTA}all captured automatically, with no manual instrumentation.{Colors.RESET}")
    print(f"{Colors.MAGENTA}{'='*60}{Colors.RESET}\n")

    print("""
    💡 NATIVE OBSERVABILITY VS. HAND-ROLLED (observable_agent.py):
    - Token usage comes from the model provider's actual usage response,
      not a `len(text) // 4` heuristic
    - Every model call and tool call is already a structured OTEL span -
      no manual StructuredLogger class required
    - Swapping backends (console -> Langfuse -> CloudWatch -> any OTEL
      collector) is a one-line exporter change, not a rewrite

    🔌 SENDING TO A REAL BACKEND INSTEAD OF THE CONSOLE:

        telemetry = StrandsTelemetry()
        telemetry.setup_otlp_exporter()  # reads OTEL_EXPORTER_OTLP_* env vars

        # .env for Langfuse, for example:
        #   OTEL_EXPORTER_OTLP_ENDPOINT=https://cloud.langfuse.com/api/public/otel
        #   OTEL_EXPORTER_OTLP_HEADERS=Authorization=Basic <base64 public:secret>

    See lab-07-observability/README.md for the Langfuse + Ragas setup this
    lab originally covered - that third-party stack is still fully
    supported and complementary to native OTEL tracing, not a replacement
    for it.
    """)


if __name__ == "__main__":
    main()

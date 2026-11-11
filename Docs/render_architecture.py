#!/usr/bin/env python3
"""Render the learning-path architecture diagram (Docs/architecture.png).

Requires the `diagrams` package and Graphviz (`dot` on PATH):
    pip install diagrams
    python3 Docs/render_architecture.py

The node set is a rendering of what the labs actually import and teach (see
labs/LAB_OVERVIEW.md and each lab's README); nothing appears here that the labs do not
already cover. Icon honesty: AWS services use their official glyphs. Strands SDK
components, third-party providers (Anthropic API, OpenAI via LiteLLM, Ollama), Langfuse,
mem0, and MCP servers have no official AWS icon, so they use neutral glyphs with explicit
labels rather than a look-alike service icon that would name the wrong product.
"""
import os

from diagrams import Cluster, Diagram, Edge
from diagrams.aws.database import Dynamodb
from diagrams.aws.general import General, Users
from diagrams.aws.ml import Bedrock
from diagrams.aws.security import IAM
from diagrams.aws.storage import S3
from diagrams.onprem.container import Docker
from diagrams.programming.framework import Fastapi
from diagrams.programming.language import Python, TypeScript

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "architecture")  # diagrams appends .png

GRAPH = {
    "fontsize": "24",
    "fontname": "Helvetica-Bold",
    "bgcolor": "white",
    "pad": "0.8",
    "nodesep": "0.5",
    "ranksep": "0.9",
    "splines": "spline",
    "newrank": "true",
}
NODE = {"fontsize": "12", "fontname": "Helvetica"}
EDGE = {"fontsize": "11", "fontname": "Helvetica", "fontcolor": "#333333"}

CORE = dict(color="#1a7f37", penwidth="1.6")      # agent loop to model / tools
OPTIONAL = dict(style="dashed", color="#888888")  # provider or integration you choose
CONTROL = dict(color="#0b5fff", penwidth="1.4")   # control-plane: safety, state, eval

with Diagram(
    "Strands Agents Labs: what the 18 labs build",
    filename=OUT,
    outformat="png",
    show=False,
    direction="TB",
    graph_attr=GRAPH,
    node_attr=NODE,
    edge_attr=EDGE,
):
    learner = Users("Learner\n(Labs 1-12 fundamentals,\n13-18 advanced)")

    with Cluster("Interfaces (Labs 1, 12, 17)"):
        cli = Python("Python scripts\n+ interactive shell")
        ui = Fastapi("Streamlit / FastAPI\nweb UI (Lab 12)")
        voice = General("Bidirectional voice\nNova Sonic (Lab 17)")

    with Cluster("Strands Agent (the agent loop, Labs 1-2, 13)"):
        agent = General("Agent\nsystem prompt + tools\nhooks & interrupts")

    with Cluster("Model providers (Lab 3 + templates)", graph_attr={"rank": "same"}):
        bedrock = Bedrock("Amazon Bedrock\nClaude, Nova")
        anthropic = General("Anthropic API")
        openai = General("OpenAI / others\nvia LiteLLM")
        ollama = General("Ollama\n(local models)")

    with Cluster("Tools (Labs 4, 5, 10, 14)"):
        custom = Python("Custom @tool\nfunctions")
        with Cluster("strands_tools: use_aws"):
            s3 = S3("S3")
            ddb = Dynamodb("DynamoDB")
        mcp = General("MCP servers\n(Model Context Protocol)")
        sandbox = Docker("Sandboxed execution\nDocker / SSH")

    with Cluster("Multi-agent (Lab 6)", graph_attr={"rank": "same"}):
        graph = General("Graph")
        swarm = General("Swarm")
        a2a = General("A2A protocol")

    with Cluster(
        "Safety, state, and evaluation (Labs 7-9, 11, 15, 16, 18)",
        graph_attr={"rank": "same"},
    ):
        safety = IAM("Interventions, Cedar\nauthorization, guardrails")
        memory = General("Memory & sessions\nmem0, snapshots")
        obs = General("OpenTelemetry traces\n(Langfuse exporter)")
        evals = General("Strands Evals\ntrajectory, red team,\nchaos testing")

    with Cluster("Parallel track", graph_attr={"style": "dashed", "color": "#999999"}):
        ts = TypeScript("TypeScript\nseed lab (ts-labs/)")

    learner >> [cli, ui, voice]
    [cli, ui, voice] >> agent

    agent >> Edge(**CORE) >> bedrock
    agent >> Edge(**OPTIONAL) >> anthropic
    agent >> Edge(**OPTIONAL) >> openai
    agent >> Edge(**OPTIONAL) >> ollama

    agent >> Edge(**CORE) >> custom
    agent >> Edge(**CORE) >> s3
    agent >> Edge(**CORE) >> ddb
    agent >> Edge(**CORE) >> mcp
    agent >> Edge(**OPTIONAL) >> sandbox

    agent - Edge(style="dotted", color="#555555", label="orchestrates peers") - graph
    graph - Edge(style="dotted", color="#555555") - swarm
    swarm - Edge(style="dotted", color="#555555") - a2a

    agent >> Edge(**CONTROL, label="guarded by") >> safety
    agent >> Edge(**CONTROL) >> memory
    agent >> Edge(**CONTROL) >> obs
    obs >> Edge(**CONTROL, label="traces feed") >> evals

    learner >> Edge(**OPTIONAL) >> ts

print(OUT + ".png")

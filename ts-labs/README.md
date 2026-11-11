# Strands Agents — TypeScript Track (seed)

> **Status: seed / proof-of-viability.** The main learning path in
> [`../labs/`](../labs/) is Python (18 labs). This directory seeds a
> parallel **TypeScript** track built on the stable `@strands-agents/sdk`
> 1.x. It currently contains a single, fully-working quickstart lab
> (`ts-lab-01-getting-started`) that has been verified against
> `@strands-agents/sdk` v1.15.0 on Node 22. It is a starting point for a
> full TS track, not a complete one — see
> [`../MAINTAINERS.md`](../MAINTAINERS.md) for how this fits the roadmap.

## Why a TypeScript track

Strands ships two first-class SDKs from the same monorepo:

- **Python** — `strands-agents` (what the `labs/` track uses)
- **TypeScript** — `@strands-agents/sdk`, now a stable 1.x, with parity for
  tools, hooks, plugins, multi-agent orchestration (Graph/Swarm/A2A),
  sessions, and bidirectional streaming. Runs in Node.js and the browser.

The model-driven concepts you learn in the Python labs transfer directly;
only the language surface changes (e.g. Zod schemas for tool inputs,
`agent.invoke()` returning a promise).

## Prerequisites

- **Node.js 20+** and npm (the SDK requires Node 20 or newer)
- Model provider credentials — by default the SDK uses Amazon Bedrock with
  Claude Sonnet 4.6, so configure AWS credentials with Bedrock access
  (env vars `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY`, an `aws
  configure` profile, an IAM role, or a Bedrock API key via
  `AWS_BEARER_TOKEN_BEDROCK`)

## Labs

| Lab | Focus | Status |
|-----|-------|--------|
| [`ts-lab-01-getting-started`](./ts-lab-01-getting-started/) | First agent + a custom Zod-typed tool | ✅ verified against SDK v1.15.0 |

Additional TS labs (model providers, tools/MCP, hooks, multi-agent,
sessions, bidi, evals) would mirror the Python `labs/` structure — this is
the seed that proves the track is viable and gives contributors a working
template to copy.

## Running Lab 1

```bash
cd ts-lab-01-getting-started
npm install
# configure AWS credentials for Bedrock (see Prerequisites), then:
npm start
```

`npm start` runs `src/agent.ts` via `tsx`. Without credentials the agent
still constructs; only `agent.invoke(...)` needs a reachable model.

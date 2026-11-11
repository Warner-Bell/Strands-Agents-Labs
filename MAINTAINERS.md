# Maintainer Notes

This file captures decisions, known limitations, and follow-up
opportunities for the Strands-Agents training platform, so they don't get
lost in PR threads. Read this before assuming the labs are "done" or fully
current.

## Currency & the "latest SDK" caveat (read this first)

The labs and docs were last verified against:

- **`strands-agents` v1.64.0** (November 2026)
- **`strands-agents-evals` v1.9.0**
- **`strands-agents-tools` v0.8.12** (the 0.8.x line; see the pin note below)
- **`strands-shell` v0.6.0**
- **`@strands-agents/sdk`** (TypeScript seed lab, Node 22)
- Python **3.13 and 3.14** (3.14 required dropping `ragas` from the default install,
  see `labs/requirements.txt`)

### `strands-agents-tools` is pinned to the 0.8.x line (important)

`strands-agents-tools` **v0.9.0** (November 2026) removed the entire legacy tool
set these labs import - `calculator`, `current_time`, `http_request`, `use_aws`,
`mem0_memory`, `shell`, `python_repl`, `file_read`, `editor`, and more. Each now
raises an `ImportError` with a migration path: most moved into core
`strands.vended_tools` (for example `from strands.vended_tools import http_request`),
while others point elsewhere (`current_time` to `ContextInjector`, `use_aws` to the
AWS MCP Server, `mem0_memory` to `Mem0MemoryStore` from the `mem0-strands` package).
Several of those are behavior changes, not drop-in renames.

`labs/requirements.txt` therefore pins `strands-agents-tools>=0.8.0,<0.9.0` so every
lab keeps working as written against the current `strands-agents` 1.64 core. Migrating
each lab to the 0.9.x tool homes (and teaching the new `strands.vended_tools` surface)
is a deliberate, separate follow-up - it is a real rewrite with new dependencies, not a
version bump. Until then, do not loosen that pin without migrating the lab code.

**The SDK ships roughly weekly.** "Current" is a moving target, and this
platform has already been observed drifting between one work session and
the next. Treat any snapshot as accurate *as of the versions above*, not
as permanently exhaustive.

Before a workshop or a fresh cohort, do a quick re-check:

1. Compare the pinned versions in `labs/requirements.txt` against the
   [changelog](https://strandsagents.com/changelog/).
2. Skim the live site map at <https://strandsagents.com/llms.txt> (or
   `https://strandsagents.com/latest/llms.txt`) for new concept pages that
   have no corresponding lab.
3. Re-run the smoke test below with real credentials.

The `Docs/Strands_Agents_Complete_Guide.md` conclusion carries a matching
dated "last verified against" marker for the same reason.

## Pre-merge / pre-workshop smoke test (requires real credentials)

Last full pass: **2026-11-08**, from fresh clones against Amazon Bedrock with real
credentials, on **Python 3.14.4 and 3.13.13**, `strands-agents` 1.64.0,
`strands-agents-tools` 0.8.12, `strands-agents-evals` 1.9.0. One or more files per lab
produced real model output: Labs 1, 2, 3 (Claude Haiku 4.5 and Amazon Nova Micro live;
the flagship slot uses Claude Sonnet 4.6), 4, 6, 7, 9, 10 (MCP server via `uvx`), 11,
13, 15, 16, and 18 (deterministic + trajectory evaluators, chaos testing, and red teaming).
Lab 8's `context_management.py` runs live; `security_best_practices.py` intentionally
requires a populated `.env` and exits early without one. Lab 5's `s3_agent.py` reaches S3
and Bedrock live (read-only; it creates no resources), but its broad "list every bucket with
details" queries overflowed the model context window on the large test account and the run
did not complete there - expected to finish on an account with few buckets. Lab 12's Streamlit
apps boot headless (HTTP 200) with their model IDs now resolving live. Lab 14 runs against a
live Docker container and the in-process Strands Shell. Lab 17's `BidiAgent` constructs and
connects to Nova 2 Sonic (`amazon.nova-2-sonic-v1:0`) and reports ready; a full text turn
needs an interactive terminal (see the Nova Sonic caveat in that lab's README). The Lab 18
and Lab 7 evals report viewer (`report.run_display()`) is interactive and needs a TTY; it
raises `EOFError` under piped/non-interactive stdin after the evaluation has already produced
its scores. The TypeScript seed lab installed, type-checked, and ran (`@strands-agents/sdk`
1.24.0, TypeScript 5.9.3). Not exercised in this pass: Lab 3's Anthropic and
OpenAI direct-API files (no provider keys in the test account), Lab 12's Streamlit UI
beyond a headless boot (no scripted in-browser message), Lab 17's microphone path (no
audio device), and Lab 6's A2A example (needs two live terminals).

**What this pass changed (service-update corrections):** (1) `strands-agents-tools` 0.9.0
removed every legacy tool the labs import, so `labs/requirements.txt` is now pinned to the
0.8.x line (see the pin note above). (2) The red-team API graduated out of
`experimental`: `from strands_evals.experimental.redteam import ...` is now
`from strands_evals.redteam import ...` (Lab 18). (3) Several Bedrock model IDs reached
end-of-life or Legacy on Amazon Bedrock and were replaced with active IDs across the labs,
docs, and templates: Claude 3.5 Sonnet v2 (`...claude-3-5-sonnet-20241022-v2:0`), Claude 3
Haiku, and Claude 3 Sonnet are all EOL, and Claude Sonnet 4.5
(`us.anthropic.claude-sonnet-4-5-20250929-v1:0`) is now Legacy and unavailable to accounts
without recent usage. The flagship Sonnet slot now uses `global.anthropic.claude-sonnet-4-6`
(the SDK 1.64 default), and the fast/cheap slot uses
`us.anthropic.claude-haiku-4-5-20251001-v1:0`; Amazon Nova Micro is unchanged. The Anthropic
direct-API and OpenAI/LiteLLM model IDs in Lab 3 and the templates were **not** changed this
pass (provider-specific, not Bedrock, and not exercised without keys); auditing those against
each provider's own lifecycle is a separate follow-up.

Before relying on the labs in front of students, repeat the pass with the current
SDK release. Run **one credential-requiring file per lab** and confirm it produces
real model output (not just a graceful "no credentials" message):

```bash
cd labs
python -m venv strands-venv && source strands-venv/bin/activate
pip install -r requirements.txt
# configure AWS credentials (default provider) or another provider's key
python lab-01-getting-started/basic_agent.py
python lab-06-agent-communication/multi_agent_team.py
python lab-07-observability/otel_observability.py
# ...at least one runnable file from each lab
```

Labs with extra prerequisites (documented in each lab's README and in
`labs/requirements.txt`):

- **Lab 6** A2A example: `pip install 'strands-agents[a2a]'` (two terminals)
- **Lab 9** mem0 example: `pip install mem0ai`
- **Lab 14** Docker sandbox: a running container; Strands Shell: `pip install strands-shell`
- **Lab 15** Cedar authorization: `pip install 'strands-agents[cedar]'`
- **Lab 17** voice: `pip install 'strands-agents[bidi,bidi-pyaudio]'` + PortAudio + a realtime model (Nova Sonic needs Python 3.12+)
- **Lab 18** evals/red-team/chaos: `pip install strands-agents-evals` (these make many judge-model calls — watch cost)

## Known follow-up opportunities (deliberately out of scope)

These are intentionally *not* addressed in the modernization work, with
reasons. They're candidates for separate, focused PRs.

### TypeScript track — SEEDED (one verified lab; expansion is optional)

The main learning path is Python-only. The Strands SDK also has a stable
TypeScript SDK (`@strands-agents/sdk`) with parity for tools, plugins,
hooks, multi-agent orchestration, sessions, and bidirectional streaming.

A **seed** TS track now lives in [`ts-labs/`](ts-labs/): a single,
fully-working quickstart lab (`ts-lab-01-getting-started`) verified against
`@strands-agents/sdk` **v1.15.0** on Node 22 — clean `npm install`,
`tsc --noEmit` passes under strict mode, and `npm start` runs (agent
constructs; only `invoke()` needs credentials). It's a working template
contributors can copy to build out the rest of the track.

Building the full TS track (mirroring the 18 Python labs) is a genuine
expansion, not a hole in the existing labs — scope it as its own
initiative if there's demand. Note: the sandbox that built this resolved
bleeding-edge `typescript@7` / `@types/node@26` as "latest"; the lab's
package.json deliberately pins to stable, widely-available ranges
(`typescript ^5.6`, `@types/node ^24`), which is what actually resolves
and typechecks.

### 14-lesson official "Learning" series parity

The official series at <https://strandsagents.com/docs/learning/> covers
similar ground (agent loop, model providers, MCP, callbacks/streaming,
hooks, plugins/skills, steering, context engineering, session managers,
agents-as-tools, graph, swarm, evaluating agents, deploying to AgentCore).
The 18 labs here cover all of those concepts, but are **not** a
lesson-for-lesson mirror. If you want the labs to track that series
exactly (e.g. for a co-branded course), a mapping/renumbering pass would
be needed. Current coverage is considered sufficient without it.

### Lab 1 challenge solution file — RESOLVED

Historically Lab 1 was the only lab (of 1-12) whose challenge had no
matching `challenge_*_solution.py`. This has been added
(`labs/lab-01-getting-started/challenge_agent_solution.py`) for parity.

## Lab structure at a glance

- **Labs 1-12**: fundamentals, each with a fill-in-the-blank
  `challenge_*.py` and a `challenge_*_solution.py`.
- **Labs 13-18** (2026 update): newer-capability walkthroughs (Hooks &
  Interrupts, Sandbox, Plugins & Interventions, Sessions & Snapshots,
  Bidirectional Streaming, Strands Evals deep dive). These are
  demonstration-style, not fill-in-the-blank, so they intentionally have
  no challenge files.

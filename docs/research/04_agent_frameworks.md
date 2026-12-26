# 04 — Agent framework and orchestration design

Research track 04 for the Namesmith design plan. Checked 2026-11-24 from vendor docs, release pages, Context7 and GitHub. Star counts were read live from GitHub on 2026-11-24. Anything not confirmed on a vendor's own page is marked *unverified*.

## What this means for the design

1. Most of Namesmith is a **data pipeline, not an agent**. Ingest, dedupe, availability checks, bulk scoring, purchase, listing and monitoring should be plain code plus single model calls. Only the shortlist evaluator (and possibly a market-research step) needs a real tool-calling agent loop.
2. The hard requirements (resume after crash, a human approval gate that can wait days, cron jobs, rate-limited fan-out over thousands of names) are **durable-workflow** problems first and agent-framework problems second.
3. Recommended stack: **Pydantic AI v2 for the agent loop + DBOS (Postgres) for durable workflows, queues, cron and the approval wait + FastAPI + Next.js + Logfire or Langfuse for traces and evals.** One Postgres holds app data and workflow state.
4. Runner-up: **LangGraph 1.x + Postgres checkpointer + LangSmith/Langfuse**, which is the strongest hiring keyword and the owner's 2025 stack, but costs more abstraction for a mostly linear pipeline.
5. Every major framework now has tool-approval interrupts with serialisable resume state. HITL is no longer a differentiator; where the paused state lives is.
6. The purchase step must be an idempotent, deterministic function behind the approval, never a tool the LLM can call directly. Several frameworks re-run code on resume (LangGraph re-runs the interrupted node; ADK can re-run on resume).
7. Cost control lives in routing code: Jev and cheap models for volume, a strong model only for the shortlist. Multi-provider support is table stakes (Pydantic AI, LangGraph, Agno, ADK all have it; the Claude Agent SDK is Claude-only).
8. Hiring signal: LangChain/LangGraph are the most-named frameworks, but postings increasingly say "framework-agnostic", and MCP, evals and production durability are named more often than any single framework. The showcase should foreground evals, traces, durability and HITL, not the framework logo.
9. The Claude Agent SDK is the wrong runtime for this backend (Claude-only, spawns the Claude Code binary, coding-agent oriented) but is a good tool for building the project and for an optional "research assistant" feature.
10. Avoid TypeScript-only (Mastra, Inngest AgentKit) for the backend, given a Python data pipeline and Python evals.

---

## 1. The workload, mapped to what kind of code each step needs

| Step | Volume | Should it be an agent? | Recommended implementation |
|---|---|---|---|
| Ingest drop lists, expiring lists, aftermarket listings | 10k–1M rows/day | **No** | Scheduled DBOS workflow (cron) + HTTP/CSV parsing + Postgres upsert |
| Dedupe, normalise, rule filters (length, hyphens, TLD, dictionary words, banned terms) | All rows | **No** | Plain Python/SQL |
| Generate candidate names (for the founder mode) | 100s per request | **No** (single structured call) | One model call with a Pydantic `output_type` list; maybe two calls (generate, then self-critique) |
| Cheap bulk filtering / scoring | 1k–100k names | **No** | Batched single calls to Jev (yes/no or rubric) or a small model; plain code fan-out on a rate-limited queue |
| Availability (RDAP/WHOIS/registrar API) | Shortlist + candidates | **No** | Deterministic API client step, retried by the workflow engine |
| Deep evaluation of a shortlist with tools (sales comps, trademark search, usage on web, pricing) | 10s–100s | **Yes** | Tool-calling agent with a strong model, structured verdict output |
| Market research / theme discovery | Occasional | **Maybe** | Agent with web search tools, or a fixed chain of calls |
| Human approval before purchase | Per purchase | **No** | Workflow suspends on a message (`DBOS.recv`) until the UI sends approve/reject |
| Purchase | Rare, real money | **No — never an LLM tool** | Idempotent registrar API call keyed by workflow ID, only after approval, with a hard budget check |
| Listing for resale, monitoring offers/expiry | Scheduled | **No** (maybe one model call to write a listing description) | Cron workflow + marketplace APIs |

This split follows the "workflows vs agents" guidance most of the owner's bookmarks echo (see §6) and Anthropic's own "Building effective agents" essay (https://www.anthropic.com/engineering/building-effective-agents, Dec 2024 — older than this window but still the canonical reference). A job post in the sample explicitly asks candidates to "decide when a deterministic workflow is the right answer instead of an autonomous agent" (Level, Applied AI Engineer, https://jobs.ashbyhq.com/level/473dba32-2fe2-43ca-8bd4-9aa41c249760).

---

## 2. Agent frameworks compared (state as of November 2026)

### 2.1 Summary table

| Framework | Latest status | HITL interrupt + resume | Durable state | Multi-model | Sub-agents / handoffs | Structured output | MCP | Observability / evals | UI streaming | Stars (2026-11-24) |
|---|---|---|---|---|---|---|---|---|---|---|
| **LangGraph** (Python/JS) | 1.0 Oct 2025, "no breaking changes until 2.0" | `interrupt()` + `Command(resume=…)`; `HumanInTheLoopMiddleware` (approve/edit/reject) | Built-in checkpointers (SQLite/Postgres) after every super-step | Yes, provider-agnostic | Graph nodes, subgraphs, supervisor patterns | Yes | Yes (adapters) | LangSmith native; Langfuse via callback/OTel | Token/state streaming; CopilotKit/AG-UI | 45,345 |
| **Pydantic AI** (Python) | v2.0.0 stable 2026-06-23 | `requires_approval` / `ApprovalRequired` → `DeferredToolRequests`, resume with `DeferredToolResults` | Via integrations: Temporal, DBOS, Prefect, (Restate, Azure Durable Task) | Yes (OpenAI, Anthropic, Google default; others opt-in) | Agent-as-tool delegation, graphs; Harness sub-agents | Core strength (Pydantic `output_type`) | Yes (`MCPToolset`) | Logfire native, OTel; `pydantic_evals` | AG-UI adapter, Vercel AI UI | 21,360 |
| **OpenAI Agents SDK** (Python/TS) | v0.26.0 released 2026-11-24 (still 0.x) | `needs_approval` → `interruptions`; `RunState.to_json()` / `from_json()` | Sessions (SQLite etc.); Temporal integration GA (Python, Mar 2026) | Yes via model providers (LiteLLM etc.), OpenAI-first | Handoffs, `Agent.as_tool()` | Yes | Yes (stdio/SSE/HTTP + hosted) | Built-in OpenAI tracing; OTel processor | Streamed runs | 30,850 |
| **Claude Agent SDK** (Python/TS) | Active; Claude Code as a library | Permission modes + `PreToolUse`/`PermissionRequest` hooks | Sessions written to disk; resume/fork | **Claude only** | Subagents (context isolation, parallel) | Via tools/hooks | Yes | Hooks for audit; no built-in eval suite | Message streaming | 8,635 |
| **Agno** (Python) | Active; AgentOS runtime | `requires_confirmation`, user input, external execution; `continue_run` | DB-backed sessions, runs, approvals, schedules, evals (Postgres etc.) | Yes | Teams, workflows | Yes | Yes | Built-in traces/evals in DB; OTel | AgentOS REST/SSE, AG-UI | 43,278 |
| **Google ADK** (Python/Go/TS/Java) | 2.15.0 on 2026-11-19 (fast cadence) | `RequestInput`, `LongRunningFunctionTool`, tool confirmation (2.11) | `DatabaseSessionService` + `ResumabilityConfig` | Gemini-first; others via LiteLLM | Multi-agent, workflow graphs (ADK 2.0) | Yes | Yes (MCP SDK 2.x opt-in) | ADK eval CLI; Cloud Trace | SSE, live/voice | 22,338 |
| **CrewAI** (Python) | 1.x (docs show 1.15.x) | `@human_feedback`, async provider raises `HumanFeedbackPending`, `from_pending().resume()` | `@persist` (SQLite default) | Yes | Crews of role agents; Flows | Yes | Yes | Enterprise platform, third-party | Limited | 61,220 |
| **Mastra** (TypeScript) | 1.0 on 2026-01-20; core 1.56 Aug 2026 | Workflow `suspend()` / `resume()` with schemas | Workflow snapshots in configured storage | Yes | Agent networks | Zod schemas | Yes | Built-in evals, OTel | Strong (TS-native) | 29,779 |

Sources for the table, per row:
- LangGraph 1.0 and its durability/HITL claims: https://www.langchain.com/blog/langchain-langgraph-1dot0 ; checkpoint design: https://www.langchain.com/blog/building-langgraph ; node re-run caveat and `HumanInTheLoopMiddleware`: https://it-blue.com/blog/langchain-langgraph-1x ; LangGraph Platform renamed LangSmith Deployment / Agent Server (third-party summary, *unverified on vendor page*): https://www.putthrough.com/blog/langgraph
- Pydantic AI v2: https://github.com/pydantic/pydantic-ai/releases/tag/v2.0.0 and https://pydantic.dev/articles/pydantic-ai-v2 ; deferred tools / approvals and Temporal, DBOS, Prefect wrappers: Context7 `/pydantic/pydantic-ai/v2.0.0` (docs/deferred-tools.md, docs/durable_execution/*.md); DBOS page: https://ai.pydantic.dev/durable_execution/dbos/
- OpenAI Agents SDK HITL and RunState: https://openai.github.io/openai-agents-python/human_in_the_loop/ , https://openai.github.io/openai-agents-python/ref/run_state/ ; v0.26.0: https://github.com/openai/openai-agents-python/releases ; sessions/state strategies: https://openai.github.io/openai-agents-python/running_agents/
- Claude Agent SDK: https://code.claude.com/docs/en/agent-sdk/overview , https://code.claude.com/docs/en/agent-sdk/subagents , https://code.claude.com/docs/en/agent-sdk/sessions , https://code.claude.com/docs/en/agent-sdk/hooks
- Agno: https://docs.agno.com/hitl/overview , https://docs.agno.com/agent-os/introduction , https://docs.agno.com/features/storage
- Google ADK: https://github.com/google/adk-python/releases/tag/v2.15.0 , https://github.com/google/adk-python/blob/v2.11.0/CHANGELOG.md , https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk/ , https://towardsdatascience.com/google-adk-agents-that-pause-resume-and-wait-hours-for-a-human/
- CrewAI: https://docs.crewai.com/edge/en/learn/human-feedback-in-flows , https://docs.crewai.com/v1.15.41/en/concepts/flows
- Mastra: https://mastra.ai/blog/announcing-mastra-1 , https://mastra.ai/docs/workflows/human-in-the-loop , https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.56.0
- Stars: GitHub search API via the github MCP, 2026-11-24.

### 2.2 Notes per framework, as they bear on Namesmith

**LangGraph.** The most mature "durable agent runtime" in Python: checkpoints after every super-step, interrupts that survive process restarts and can wait for months (https://www.langchain.com/blog/building-langgraph). Two caveats matter for a purchase gate: the interrupted node re-runs from its top on resume, so code before `interrupt()` runs twice, and checkpointing does not deduplicate side effects (https://it-blue.com/blog/langchain-langgraph-1x). It is strongest when the control flow is a real graph with cycles; Namesmith's pipeline is mostly linear fan-out, so much of the graph machinery would be ceremony. Managed hosting (LangSmith Deployment) is $39/seat/month Plus plus metered compute (https://www.putthrough.com/blog/langgraph, third party, *unverified on vendor page*); not needed, since it self-hosts on Postgres.

**Pydantic AI v2.** Typed, FastAPI-like, structured output is its core. v2 (June 2026) is "harness-first": a *capability* bundles tools, hooks, instructions and model settings; durable execution is moving onto the same capability layer (https://pydantic.dev/articles/pydantic-ai-v2). It does not own durability itself; it plugs into Temporal, DBOS, Prefect (Context7 docs) and Restate (https://www.reactify-solutions.com/articles/durable-ai-agents-2026). HITL is by deferred tools: the run ends with `DeferredToolRequests`, and you resume with message history plus `DeferredToolResults`. Main risk: the no-breaking-changes window between majors is now **three months** (https://pydantic.dev/articles/pydantic-ai-v2), so expect upgrade work during a 2–3 month build.

**OpenAI Agents SDK.** Clean HITL: approvals surface as `interruptions` across handoffs and nested agent-tools, and `RunState` serialises to JSON for long waits; the docs warn that the snapshot must be kept in trusted server storage because deserialising does not authenticate it (https://openai.github.io/openai-agents-python/human_in_the_loop/). Still 0.x with breaking minor releases (0.26.0 on 2026-11-24 had breaking changes; https://github.com/openai/openai-agents-python/releases). OpenAI-managed conversation state only works with OpenAI models (https://openai.github.io/openai-agents-python/running_agents/). Temporal's Python integration went GA on 2026-03-23 (https://temporal.io/blog/announcing-openai-agents-sdk-integration).

**Claude Agent SDK.** Claude Code's loop, tools, hooks, subagents and sessions as a library; it "runs the Claude Code binary" (https://code.claude.com/docs/en/agent-sdk/overview). Anthropic does not allow third-party products to use claude.ai login, only API keys (same page). It is Claude-only, file-system and coding oriented, and sessions are written to local disk (https://code.claude.com/docs/en/agent-sdk/sessions). Good fit for an optional "deep research a name" feature or for internal tooling; poor fit as the backbone of a multi-model, cost-routed pipeline. Bookmark 3101 (@jasonzhou1993, 2025-06) reports high API cost and sandbox/key-exposure issues shipping a product on the earlier Claude Code SDK.

**Agno.** The most batteries-included Python option: AgentOS is "the FastAPI for agents" with DB-backed sessions, approvals table, schedules, traces, evals, RBAC, background execution and AG-UI/MCP/A2A interfaces, plus adapters for LangGraph and the Claude Agent SDK (https://docs.agno.com/agent-os/introduction, https://docs.agno.com/features/storage). HITL is `requires_confirmation` + `continue_run` with the same DB and session (https://docs.agno.com/hitl/overview). Strong solo-dev productivity; weak hiring signal (2.4% usage in the Stack Overflow 2026 survey, below). Risk: it is a full platform you buy into, and 1,912 open issues on GitHub (live count) suggests a large surface.

**Google ADK.** Moving fast (2.11 on 2026-10-01 added tool confirmation in workflows and a `ModelConsultTool` with per-turn and per-session budgets; 2.15 on 2026-11-19) (https://github.com/google/adk-python/blob/v2.11.0/CHANGELOG.md, https://github.com/google/adk-python/releases/tag/v2.15.0). Resume needs `DatabaseSessionService` + `ResumabilityConfig` (https://towardsdatascience.com/google-adk-agents-that-pause-resume-and-wait-hours-for-a-human/). Gemini-first. Respectable hiring signal (14% usage in the SO survey). Churn risk is high: the release cadence implies frequent API change.

**CrewAI.** Most stars, but the role-play "crew" abstraction fits Namesmith poorly; Flows add `@persist` and an async `@human_feedback` that pauses and resumes from a webhook (https://docs.crewai.com/edge/en/learn/human-feedback-in-flows). Under 5 postings in one job-ad count and ~4% in another (§4). Not recommended.

**Mastra.** Solid TypeScript framework, 1.0 in January 2026 (https://mastra.ai/blog/announcing-mastra-1), with typed suspend/resume workflows (https://mastra.ai/docs/workflows/human-in-the-loop). A third-party comparison notes there is no approvals inbox, RBAC or audit log: the review UI is yours to build (https://www.brahmalabs.io/compare/langgraph-vs-crewai-vs-mastra/). Only worth it if the backend were TypeScript end to end; it is not.

---

## 3. Durable-execution layer (pairs with a thin agent loop)

| Engine | Model | Runs on | Python | Agent integrations | Free / entry price | Fit for a solo Python app |
|---|---|---|---|---|---|---|
| **DBOS Transact** | Library in your process; checkpoints workflow inputs and step outputs to Postgres or SQLite | Your existing Postgres | Yes (first-class) | Native Pydantic AI integration (`DBOSDurability` / `DBOSAgent`) | Open source library; no server | **Best**: no new infra, queues + cron + messaging included |
| **Temporal** | Workflows (deterministic) + Activities (side effects), event-history replay | Temporal server cluster or Temporal Cloud | Yes | GA integrations Oct 2026: OpenAI Agents SDK, Google ADK, LangGraph, LangSmith, Strands, Vercel AI SDK, Gemini SDK; partner: Pydantic AI, Mastra, Braintrust | Cloud paid floor ~$100/mo, $1,000 trial credits (*third-party, unverified*) | Strongest résumé signal, heaviest ops; payload/history limits need a claim-check pattern for LLM context |
| **Restate** | Journaled durable functions, virtual objects; single Rust binary | Restate server (BSL runtime, MIT SDKs) | Yes | Pydantic AI and Vercel AI SDK integrations (Nov 2025) | 50k actions/mo free, $75/mo (*third-party*) | Good, but another server and a BSL licence |
| **Hatchet** | Durable tasks with checkpoints, on Postgres | Hatchet engine + Postgres (MIT) | Yes | Durable tasks + HITL | 100k runs/mo free, then $10/1M (*third-party*) | Good, but a separate engine service |
| **Inngest** | Event-driven step functions; managed state | Inngest Cloud (self-host second-class) | Yes, but TS-first | AgentKit (TS), `step.ai` | 50k executions/mo free, $99/mo Pro (*third-party*) | Better for serverless TS |

Sources: DBOS architecture, Postgres/SQLite, queues with concurrency/rate limits, cron and the Pydantic AI capability: https://ai.pydantic.dev/durable_execution/dbos/ ; DBOS queues: https://docs.dbos.dev/python/tutorials/queue-tutorial ; DBOS `recv(..., suspend=True)` waiting up to a week for an approval, `send` from a FastAPI handler, events and streams to clients: https://docs.dbos.dev/python/tutorials/workflow-communication . Temporal GA integrations: https://temporal.click/blog/ai-framework-integrations (Temporal blog, 2026-10-30); OpenAI Agents SDK Python GA 2026-03-23: https://temporal.io/blog/announcing-openai-agents-sdk-integration ; `activity_as_tool`: https://docs.temporal.io/ai/cookbook/openai-agents-sdk-python . Temporal payload limits, Restate/Hatchet/Inngest pricing and licences: https://turion.ai/blog/temporal-vs-restate-vs-hatchet-vs-inngest-durable-execution-agents-2026/ (third party, prices *unverified on vendor pages*). Restate and DBOS Pydantic AI integrations: https://www.reactify-solutions.com/articles/durable-ai-agents-2026 . Stars: DBOS 1,700; Hatchet 8,338; Inngest 6,073; Restate 4,738; Temporal 24,580 (GitHub, 2026-11-24).

**Why DBOS for Namesmith specifically.** The approval gate becomes ordinary code: the purchase workflow computes a quote, publishes it with `set_event`, then `recv("approval", timeout_seconds=7*24*3600, suspend=True)`; the Next.js console posts to a FastAPI endpoint that calls `DBOS.send(workflow_id, decision, "approval")`; on approval the next step calls the registrar exactly once (workflow ID as idempotency key). Bulk scoring becomes `enqueue_workflow` onto a queue with a concurrency and rate limit sized to each API's limits. Ingest becomes a scheduled workflow. All state is in the same Postgres as the app, which keeps a solo developer's ops to one database. Main risk: small community (1.7k stars) and a determinism rule (workflow bodies must not do I/O; steps do).

**The "no framework" option** (provider SDKs + DBOS or a plain queue). Viable: the shortlist agent is one tool loop, and the Anthropic/OpenAI SDKs both have tool runners. Cost: you hand-roll multi-provider abstraction, structured-output validation and tracing. Pydantic AI is thin enough that it mostly replaces exactly that boilerplate, so it is the better trade. Bookmarks 2511 (@ashpreetbedi) and 646 (@pauliusztin_) both argue that the loop itself is small and the engineering is around it (§6).

---

## 4. Observability and evals

| Tool | Licence / self-host | OTel | Evals | Free tier | Paid entry | Best when |
|---|---|---|---|---|---|---|
| Pydantic Logfire | Proprietary platform, MIT SDKs; self-host Enterprise only | Traces, logs, metrics | Hosted judges + `pydantic_evals` | 10M records/month | $49/mo Team | Pydantic AI app, want app + LLM traces in one place, SQL over traces |
| Langfuse | MIT core (`ee/` separate); free self-host | Traces (OTLP) | LLM-as-judge, datasets, experiments, annotation queues | Cloud Hobby 50k units/mo | $29/mo Core | Want open-source and self-hostable; framework-agnostic |
| LangSmith | Proprietary; self-host Enterprise only | Accepts OTLP | Yes; pytest/Vitest integration | 5k base traces/mo, 1 seat | $39/seat/mo Plus | LangGraph app |
| Braintrust | Proprietary; hybrid on Enterprise | OTLP | Eval-first, CI gates | 1 GB, 10k scores, 14 days | $249/mo Pro | Regression-testing gate in CI |
| Arize Phoenix | Elastic License 2.0 (source-available); self-host free | OpenInference/OTel | Yes | Phoenix free | AX Pro $50/mo | Local-first sandbox; note Dynatrace agreed to acquire Arize (2026-08-13) |

Sources: https://pydantic.dev/articles/best-langfuse-alternatives (Pydantic-authored, so biased toward Logfire, but prices "read from each vendor's own pages" on 2026-08-26); https://www.ajayk.sh/blog/llm-observability-tools-compared-2026/ (prices checked 2026-10-31; notes Langfuse self-host needs Postgres, ClickHouse, Redis and S3, minimum 4 cores / 16 GiB); https://dev.to/shubhampalriwala/langsmith-vs-langfuse-vs-braintrust-vs-arize-2026-which-to-use-for-a-production-agent-and-what-4jg (pricing checked 2026-11-21). Langfuse stars 37,783 (GitHub, 2026-11-24).

Recommendation: start on **Logfire's free tier** (zero setup with Pydantic AI, covers FastAPI and Postgres spans too) and write evals with **`pydantic_evals`** in the repo, run in CI. If an open-source, self-hosted trace store matters for the showcase, use **Langfuse Cloud Hobby** instead; self-hosting Langfuse on the shared Hetzner box is heavy (ClickHouse + Redis + S3). Because everything is OTel, switching later is cheap.

Eval design that will read well to employers: a golden set of names with human labels (good buy / pass, fair price band), per-stage metrics (filter recall on known-good names, evaluator agreement with labels, cost per evaluated name), and trajectory checks on the shortlist agent (did it call the comps and trademark tools before concluding). Bookmark 7804 (LinkedIn, 2026-08-25) makes the point that ten 95%-reliable steps succeed about 60% of the time, so path correctness must be measured, not just the final answer.

---

## 5. Hiring-market signal

| Evidence | What it says | Source |
|---|---|---|
| Stack Overflow 2026 survey, agent orchestration tools used (n=4,400) | LangChain 30.2%, OpenAI Agents SDK 23.8%, "Terminal use" 18.9%, LangGraph 18.8%, Google ADK 14.0%, Pydantic AI 8.9%, CrewAI 5.5%, Mastra 3.0%, Agno 2.4% | https://survey.stackoverflow.co/2026/ai/data/ai-orch |
| Agentic AI Jobs Index, 2,585 open roles (2026-11-23) | MCP 28%, LangChain 15%, LangGraph 13%, multi-agent 16%, evals 10%, CrewAI 4% | https://www.getreadyforagents.com/jobs/skills/ |
| Tokn, ~770 AI jobs at 79 companies (2026-10-12) | LangChain 42 jobs / 16 companies; LangGraph 19 jobs / 9 companies; CrewAI, AutoGen <5 each; frameworks named mostly by companies building on models, rarely by AI-native firms | https://www.toknjobs.com/blog/ai-tools-employers-ask-for |
| Presenc AI snapshot (via CareerML, May 2026) | LangChain 34.3%, LangGraph ~22%, framework-agnostic ~21% with a higher pay top-end, MCP 18%, OpenAI Agents SDK ~12% | https://careerml.com/blog/2026-11-12-ai-agent-engineer-job-postings-skills-employers-list-in-2026/ (secondary source; *methodology unverified*) |
| 119 postings from 32 AI-native employers (July 2026) | 81.5% name a framework or agentic pattern; 35.3% mention evals/guardrails; 37.8% autonomy/HITL | https://adam-boudjemaa.com/state-of-agent-engineering (small convenience sample) |
| Example postings | PwC lists LangGraph, OpenAI Agents SDK, CrewAI "or equivalent" plus HITL, retries and tracing; Level lists LangGraph, Claude Agent SDK, OpenAI Agents SDK, Pydantic-AI, Mastra "or homegrown" and says the framework does not matter | https://pwc.wd3.myworkdayjobs.com/en-US/Global_Experienced_Careers/job/AI-Engineer_763974WD , https://jobs.ashbyhq.com/level/473dba32-2fe2-43ca-8bd4-9aa41c249760 |

Reading: LangGraph is the single most valuable framework keyword, but the stronger signals are MCP, evals, HITL and production durability. A Pydantic AI + DBOS project can still name LangGraph experience from the 2025 Namesmith, and the README can explain the choice, which is itself a signal of judgement.

---

## 6. What the owner's bookmarks (Kosha) recommend

Searched with free hybrid search plus one Voyage rerank ($0.0006 total).

| Theme | What people the owner follows say | Item ids |
|---|---|---|
| The loop is small; the harness is the product | The agent loop is reason-act-observe; real work is context control, tool access, approvals, persistence, sandboxes, tracing and evals. | 646 (@pauliusztin_, 2026-09), 2511 (@ashpreetbedi, Agno founder, 2025-10), 624 (@mem0ai, "open harness: own the loop"), 1669 (@mfpiccolo, build vs adopt a harness), 1265 (loop vs graph vs harness), 618 (harness from scratch, no frameworks) |
| Harness quality matters more than model | YC deep dive: same weights 30% vs 95% on ARC-AGI with a better harness. Counterpoint: "the model swallows the harness". | 726 (@ycombinator, 2026-09), 387 (@pmddomingos, 2026-10) |
| Treat agents as software engineering | Persistence, a database, fault tolerance, isolated state; distrust frameworks that only demo in notebooks. | 2511, 7995 (LinkedIn, "90% software engineering") |
| Don't build agents where a workflow will do | Workflows before agents; McKinsey-style failure factors; "please stop building AI agents". | 2934 (@MaryamMiradi, Anthropic lessons), 2720 (@Hesamation), 7959 (LinkedIn), 6743 (@RLanceMartin, "do you really need an agent?") |
| Evals first, and on the path | "Start ugly, write evals anyway"; eval engineering as a discipline; path reliability compounds. | 629, 602 (@Vtrivedy10, Eval Engineering skill), 601, 627, 7804 |
| Model routing for cost | Ranking models per workflow/subagent by cost; small models for repetitive agent steps. | 1582 (@jonnyboy, 2026-07), 2810 (@Hesamation, NVIDIA on SLMs), 670 (@Voxyz_ai, cost-efficient agent tree) |
| LangGraph advocates | LangGraph saved "weeks" wiring a multi-agent hedge fund; Uber's Genie on LangGraph. | 2809 (@virattt, 2025-09), 3616 (@hwchase17), 2655 |
| Claude Agent SDK, for and against | "Destroyed every agent framework startup"; "most slept-on product"; vs cost and security problems in a real product. Anthropic's dynamic-workflows cookbook (up to 1,000 subagents). | 2771 (@swyx), 2602, 3101 (@jasonzhou1993), 1093 (@dani_avila7) |
| Product recipe | Memory, context engineering, skills, tools/MCP, a runtime that checkpoints and runs for hours, triggers (cron + events). | 1038 (@nicbstme, 2026-08) |

Net: the owner's feed leans toward "own a thin loop, invest in harness, durability and evals, prefer workflows", which matches the recommended stack. No bookmarks were found on Pydantic AI v2, DBOS, Hatchet or Restate specifically (one older Pydantic FastA2A item, 3246).

---

## 7. Recommendation

### Recommended: Pydantic AI v2 + DBOS + FastAPI/Next.js + Logfire (or Langfuse)

- **Shape:** FastAPI app with DBOS in-process, one Postgres. DBOS scheduled workflows for ingest and monitoring; DBOS queues (concurrency + rate limits) for bulk Jev/cheap-model scoring and availability checks; a Pydantic AI agent (strong model, typed `Verdict` output, tools for comps, trademark, availability, web search, possibly via MCP) made durable with DBOS for the shortlist; a purchase workflow that suspends on `DBOS.recv` until the console approves, then calls the registrar once with the workflow ID as idempotency key and a hard budget check in code. Next.js console reads workflow status/events (DBOS events/streams, or Pydantic AI's AG-UI adapter for live agent output).
- **Why:** fits a mostly deterministic pipeline; one database to run; first-class structured output; multi-provider routing (Claude, OpenAI, Gemini; Jev called as a plain HTTP step); durability, queues, cron and HITL from one small library; OTel tracing out of the box; Python evals in-repo.
- **Main risk:** youth and churn. Pydantic AI's breaking-change window is three months and durability is mid-migration onto capabilities; DBOS has a small community. Mitigation: pin versions, keep agent code behind a thin internal interface, and keep the purchase path free of framework code.

### Runner-up: LangGraph 1.x + Postgres checkpointer + LangSmith (or Langfuse)

- **Why:** strongest hiring keyword after LangChain; stable 1.x with a no-breaking-changes promise until 2.0; durable checkpoints and interrupts built in; the owner already used it in 2025; Temporal now ships a LangGraph integration if heavier durability is wanted later.
- **Main risk:** abstraction overhead and side-effect semantics. A linear pipeline expressed as a graph adds ceremony; interrupted nodes re-run on resume, so the purchase must sit in its own idempotent node after the interrupt; cron and rate-limited fan-out still need a separate scheduler/queue; LangSmith is closed-source and seat-priced.

### Not recommended as the backbone
- Claude Agent SDK (Claude-only, coding-agent runtime; good for an optional research feature).
- OpenAI Agents SDK (good HITL, but 0.x with breaking minors and OpenAI-first state; reasonable third choice, especially with Temporal).
- Agno (most productive single package, weakest hiring signal, platform lock-in).
- Google ADK (fast churn, Gemini-first), CrewAI (abstraction mismatch), Mastra/Inngest (TypeScript).
- Temporal as the first durability layer (best résumé word, but a cluster or paid cloud for a solo build).

---

## 8. Could not find or verify

- Vendor-page pricing for Temporal Cloud, Restate, Hatchet and Inngest (only third-party figures, marked above).
- LangSmith Deployment pricing on LangChain's own page (third-party summary only).
- Exact current Claude Agent SDK version number, and whether it supports non-Anthropic models through any gateway (docs mention only Claude via API key).
- Any first-hand benchmark of Pydantic AI + DBOS at Namesmith-like volume (thousands of queued scoring calls); this should be spiked in week one.
- Kosha items 1669, 1265 and 602 have truncated bodies on the server; summaries above use only the visible text.
- Exa's main MCP hit its free rate limit mid-research; the remaining searches used the second Exa connector.

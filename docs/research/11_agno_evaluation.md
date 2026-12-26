# 11 — Agno, a second look (vs Pydantic AI v2 + DBOS and LangGraph 1.x)

Checked 2026-11-24 with free tools only: Context7 (`/agno-agi/docs`, `/websites/agno`, `/websites/agno_agent-os`), docs.agno.com, agno.com/pricing, the GitHub MCP (releases, issues, PRs, repo tree of `agno-agi/agno`) and Exa. Nothing was run locally. *Unverified* marks anything I could not confirm on a vendor page or in the repo.

## Verdict (10 lines)

1. **Agno alone: no.** Its agent layer is excellent, but three pipeline needs are weak: Agno Workflows have no step checkpoints (a crash restarts the whole run or fails it), bulk fan-out has a concurrency cap but no rate limiter, and the built-in scheduler's claim goes stale after 300 s, so a long nightly job can be picked up twice.
2. **Agno for the agents + DBOS (or plain Postgres jobs) for the pipeline: viable, and a close second.** Put ingest, scoring, RDAP, cron, the approval wait and the purchase in DBOS. Agno then does the parts it is good at: the shortlist agent, structured output, MCP, AG-UI streaming, traces and evals in Postgres.
3. **First choice is unchanged: Pydantic AI v2 + DBOS, by a narrow margin.** It has an official DBOS capability that checkpoints each model call and MCP call. Agno's DBOS integration PR (#8820) was closed unmerged, so with Agno you write that glue yourself and get one checkpoint per agent run.
4. Churn is the other deciding fact. Agno has had three majors in about 20 months (v1 Jan 2025, v2.0.0 2025-09-09, v3.0.0 2026-08-24). v3 needed a database migration, and v3.2.0, a minor release, still shipped breaking changes. LangGraph 1.x promises no breaking changes until 2.0.
5. LangGraph stays third for this workload. It has the best built-in crash durability (a checkpoint per super-step), but cron, queues and rate limits have to come from somewhere else, and a linear pipeline gains little from the graph.
6. Agno beats Pydantic AI on batteries: a free, Apache-2.0 FastAPI runtime with sessions, approvals, a durable queue, a scheduler, traces, evals, metrics and AG-UI, all in the same Postgres.
7. Its hosted control plane (os.agno.com) is free only for `localhost` runtimes. Connecting a live VPS costs $150/month, and a self-hosted control plane is Enterprise only. Namesmith has its own Next.js console and an OTel backend, so this cost can be skipped.
8. HITL is solid: a durable-queue pause has no retention limit, survives a redeploy, and its continuation runs exactly once. Workflow HITL timeouts are only checked when `continue_run` is called, so a 7-day expiry needs your own cron.
9. Open issues touch exactly Namesmith's paths: a failed non-streamed agent step does not fail its workflow (#11116), workflow HITL resume drops `session_state` writes (#8901), and continuing a failed run bypasses the durable queue (#10716).
10. The half-day spike in §6 compares the two viable stacks directly (Agno+DBOS vs Pydantic AI+DBOS) on lines of code, kill -9 recovery and pause-across-redeploy. If Agno wins clearly on code size and its gaps can be contained, choose it.

---

## 1. Version, cadence, breaking changes

| Fact | Evidence |
|---|---|
| Current version **3.2.1** (2026-11-17); 3.2.0 on 2026-11-12 | GitHub releases, `agno-agi/agno` |
| Cadence: 16 releases from 3.0.0 (2026-08-24) to 3.2.1, about 1.3 a week; 3.1.x patch releases came almost daily in October | GitHub releases |
| Majors: v1 (Jan 2025, after the Phidata rename), **v2.0.0 2025-09-09**, **v3.0.0 2026-08-24** | GitHub releases; v1 date from https://faun.dev/toolbox/agno/review/ (*third party*) |
| v3.0.0 breaking changes: **DB migration required before serving** (runs move to `agno_runs`, plus new `agno_jobs` and `agno_tool_results` tables), JWT `secret_key` removed, `continue_run(updated_tools=…)` became `requirements=[RunRequirement]`, workflow HITL kwargs collapsed into `HumanReview(...)`, the `Workflow` constructor became keyword-only, `MultiMCPTools` deleted, eval `eval_id`→`run_id`, the culture feature removed, many renamed params | https://github.com/agno-agi/agno/releases/tag/v3.0.0 |
| v3.2.0 (a **minor**) also shipped breaking changes: A2A v1.0 routes removed, Slack moved to Bolt with approver rules, OS Manager default changes | https://github.com/agno-agi/agno/releases/tag/v3.2.0 |
| Migration bug: the v3 Postgres migration loads the whole legacy runs column into memory and commits once at the end (open) | issue #10570 |
| Repo health: Apache-2.0, 43,278 stars, 1,912 open issues, pushed 2026-11-24 | GitHub repo search |

Reading: the team ships fast and documents breaking changes well (each major has a migration guide and a paste-into-your-agent prompt). For a 2–3 month build, though, expect at least one migration and some breaking changes in minor releases. Pin exact versions.

## 2. Capability by capability

### AgentOS, licensing, control plane
- The runtime is a FastAPI app (`AgentOS(...).get_app()`) that serves agents, teams and workflows over REST/SSE, MCP, A2A, AG-UI and Slack. State lives in your own database (Postgres recommended). The runtime is Apache-2.0 and free at any scale (https://docs.agno.com/agent-os/introduction, https://www.agno.com/pricing).
- The **Control Plane** (os.agno.com) is a hosted web app that talks from your browser straight to your runtime. Agno never holds the data. **Free** covers local runtimes only. **Pro is $150/month** for one live connection and three seats (+$30 per seat, +$95 per connection, SAML +$300). A **self-hosted control plane is Enterprise only** (https://www.agno.com/pricing). A homelab tester dropped Agno for exactly this reason: the only self-hosted UI, `agent-ui`, is chat only, with no traces (https://gelse.net/posts/ai-setup/agentic-onprem-backends.html, 2026-10-10).
- Fully self-hostable? **Runtime yes; operator UI no** unless you pay or build your own. Namesmith builds its own console anyway, so it would see Agno's traces and evals through the AgentOS REST API or an OTel backend. Pointing the free plan at the VPS through an SSH tunnel to `localhost` might technically work: *unverified*, and possibly against the plan's intent.
- Auth: JWT verification with your own keys is supported (self-hosted issuance mode). Dev mode is unauthenticated.

### Workflows and crash durability (the key gap)
- Steps, `Parallel`, `Loop` (`end_condition`, `max_iterations`), `Condition`, `Router` and nested workflows. A step's executor can be an agent, a team, a function or a workflow (https://docs.agno.com/workflows/overview).
- **Agno Workflows are not crash-durable.** Agno's own comparison page says workflows "have no `checkpoint` setting and do not recover from a crash" (https://www.agno.com/kb/guide/durable-execution-agno-vs-pydantic-ai, 2026-10-22, vendor-authored, "checked against the library source").
- What does exist:
  - Agents and teams: `checkpoint="tool-batch"` saves after each tool batch. You find the RUNNING row and call `acontinue_run(run_id, session_id)` yourself; nothing does it automatically. The docs warn that a RUNNING row may belong to a run that is still alive on another worker.
  - Durable queue: `QueueConfig(durable=True)` commits accepted runs to `agno_jobs`, claims them with `SELECT … FOR UPDATE SKIP LOCKED` under heartbeat leases, supports idempotency keys and returns 429 on backpressure. With `max_attempts=1` (the default), a crashed run is **failed visibly**. With `max_attempts≥2`, it is **re-run from the start**. The docs say: "A queue attempt repeats every tool call the previous attempt already made", and "Agno does not keep a side-effect ledger" (https://docs.agno.com/agent-os/background-execution/durable-queue).
  - Step errors (exceptions, not crashes): `on_error=OnError.pause` plus `retry()`/`skip()` on the paused requirement, or `max_retries` per step. Bug #11116 (open): when not streamed, a failed agent or team step returns `success=False` without raising, so retries and `skip_on_failure` never apply, `Loop` and `Steps` carry on, and the run reports COMPLETED.
- Without the durable queue, `background=True` is just an asyncio task. If the process exits, the run does not resume (https://docs.agno.com/use-cases/document-processing/batch-and-durability).
- Impact for Namesmith: a 100k-name scoring workflow killed at 80k either fails or starts over. That is survivable only if each item's result is upserted to your own table and the step skips names already done. At that point the durability is your code, not the framework's.

### Human in the loop
- Tools: `@tool(requires_confirmation=True)`, user-input and external-execution pauses. The run pauses, and you resume with `continue_run(..., requirements=[...])` (v3 API). Workflows: `HumanReview(requires_confirmation | requires_user_input | requires_output_review, on_reject, timeout, on_timeout)`.
- **Survives days and redeploys? Yes, on the durable queue.** A paused job is "exempt from retention… never removed on age". A continue with `background=true` flips the same job back to queued, and any replica runs it. The continuation gets **exactly one execution**. If it crashes it is marked failed, and a requeue replays the same confirmations, so the purchase call itself must be idempotent. Inline continues on queue-owned runs are refused with 409, which prevents a double approval (https://docs.agno.com/agent-os/background-execution/hitl-continuations).
- Workflow `timeout` is checked lazily at `continue_run()`, with no background timer (Context7: hitl-timeout and confirmation-timeout examples). A "reject after 7 days" rule needs a cron job that calls continue.
- The Control Plane has an Approvals view (paid for live runtimes). The `approvals` table and endpoints are in the open-source runtime. Mapping Approvals to the paused-run API in detail: *unverified*.
- Open issues: #8901 (workflow executor-HITL resume drops `session_state` writes), #10928 (files disappear from completed workflows after HITL resume), #10716 (continuing a failed run does not use the durable queue).

### Scheduling
- `AgentOS(scheduler=True, scheduler_poll_interval=15)`. The poller runs inside the AgentOS process and reads `agno_schedules`. Schedules fire **HTTP endpoints** on the runtime (`/workflows/{id}/runs`), with cron, timezone, retries and a history table (`agno_schedule_runs`) (https://docs.agno.com/features/scheduling).
- **Caveat from the docs:** "A scheduler claim becomes stale after 300 seconds and the executor does not refresh the lock. A schedule that runs longer than five minutes can be claimed again… use an external scheduler or queue for long-running jobs" (batch-and-durability page). Daily drop-list ingest and bulk scoring will run longer than 5 minutes. Whether firing the endpoint with `background=true` releases the claim early: *unverified*. Also open: #8498 (the scheduler busy-loops when run-status requests fail transiently).

### Background runs, concurrency, rate limits
- Background concurrency is a per-process or per-replica cap (`AGNO_BACKGROUND_MAX_CONCURRENCY`, default 32, or `QueueConfig(max_concurrency)`). Per-session FIFO is not provided.
- Inside a batch, Agno's docs recommend `asyncio.Semaphore` + `gather`, and say plainly that this "does not enforce requests-per-minute or token quotas. Add a rate limiter" (batch-and-durability page). **There is no built-in rate limiter** for RDAP (a few requests a second for Verisign per finding 03) or for provider RPM. DBOS queues have both concurrency and rate limits.
- Durable queue polling latency is about 1 s (`poll_interval`). Multipart and media submissions skip the durable queue.

### Models, structured output, MCP, memory
- Multi-model: native Claude (works with `anthropic` 1.0.0 per v3.0.0 notes), OpenAI Chat and Responses, Gemini, Mistral, Groq, Cerebras and many more. **OpenAI-compatible endpoints** go through `OpenAILike(id=…, base_url=…)`; a third party ran it through LiteLLM in a one-line swap (gelse.net). There are fallback models on rate limit, context overflow or error (`FallbackConfig`), and model-level retries with backoff (https://codehalwell.github.io/AgentGuides/agno-guide/agno_production_guide/, checked against 3.1.12, *third party*).
- Structured output: `output_schema=PydanticModel`. Content loaded back from the database is a dict, so re-validate it.
- MCP: `MCPTools` (one per server since v3); AgentOS can also *serve* agents as an MCP server.
- Memory, knowledge (17 vector DBs, PgVector), tool-result offloading (results over 16k characters go to a store and the agent reads them on demand) and per-user isolation. Useful for the evaluator's large comps payloads. Memory is not otherwise needed by Namesmith.

### Evals, tracing, OTel
- Built-in evals: `AccuracyEval` (LLM-judged against an expected output), `AgentAsJudgeEval` (criteria, numeric or binary score, threshold), `ReliabilityEval` (expected tool calls, a trajectory check), `PerformanceEval` (latency and memory). Results go to `eval_runs` in your database (Context7 evals docs). This covers "did the evaluator call comps and trademark before concluding".
- Tracing: `AgentOS(tracing=True)` writes OTel-shaped spans to your database. External export goes through **OpenInference** (`AgnoInstrumentor`) to an OTLP endpoint; Langfuse and Logfire both have documented examples (Context7 observability docs). Langfuse self-hosted (≥3.22) is also documented. Agno sends a usage telemetry event by default; `AGNO_TELEMETRY=false` turns it off.

### AG-UI and Next.js streaming
- `AGUI(agent=…)` interface on AgentOS emits AG-UI SSE events. It supports backend tools, frontend tools (pause for external execution) and reasoning events, and works with CopilotKit or any AG-UI client (Context7 AG-UI examples). SSE runs that go through the durable queue can be resumed from `last_event_index`. For a custom Next.js console, the plain REST/SSE run endpoints work too. Note the run endpoints take **multipart/form-data**, not JSON (gelse.net).

### Performance and footprint
- Agno's marketing has long led with instantiation micro-benchmarks, and the repo ships comparison scripts for LangGraph, Pydantic AI and others (`PerformanceEval`). Current headline figures: *unverified* (README not read this session).
- An independent same-day benchmark of Agno 3.0.1 vs LangGraph 1.2.9 vs Pydantic AI 2.13.0 found equal accuracy and **identical token use**. Agno's import costs 1.0–1.4 s, and over a whole cold process Agno was about 20% slower than LangGraph. The authors withdrew their per-call speed claims (https://benchclaw.io/agno-review/, updated 2026-10-01). For a long-running service none of this matters: model latency dominates.
- Footprint: one FastAPI process plus Postgres (the official Docker template is two containers). That fits the shared 4 vCPU / 8 GB VPS. Measured RSS: *unverified*.

### Pain points (GitHub, write-ups)
- Workflow error semantics depend on whether you stream (#11116). Workflow state is lost after HITL resume (#8901). Queue edge cases: #11033 (a requeued non-retryable job fails again without running), #10943 (no option to retry only interrupted runs), and #11584 (closed: a swept "worker lost" run kept executing).
- Every major has needed a migration, and the v3 migration has a memory bug (#10570).
- Earlier AsyncPostgresDb and memory-manager bugs (#5066, #5148, 2025, closed).
- Write-ups: the "commercially closed" operator UI (gelse.net); "Maturity & stability" scored lowest, at 48/100 (faun.dev); "three major versions by late 2026 means API churn" (tomrochette.com); a documentation-based review stressing that queue durability does not make side effects idempotent (https://www.syntaxdispatch.com/blog/agno-review, 2026-11-05).
- Praise is consistent: docs quality, speed to production, Postgres-only operations, and code-first agents.

---

## 3. Side by side for Namesmith's requirements

Legend: ✅ built in and fits · 🟡 works with your own code or a caveat · ❌ missing or a poor fit.

| Requirement | Agno alone | Agno agents + DBOS pipeline | Pydantic AI v2 + DBOS | LangGraph 1.x |
|---|---|---|---|---|
| Daily ingest (cron) | 🟡 scheduler, but the 300 s stale claim makes long jobs risky | ✅ DBOS scheduled workflow | ✅ same | ❌ external cron or queue needed |
| Bulk scoring 10k–100k, cheap model | 🟡 semaphore + gather; no step checkpoint, so durability is your own upserts | ✅ DBOS queue; each batch is a step | ✅ same | 🟡 `Send` fan-out with a checkpointer; heavy state for 100k items; external queue advisable |
| RDAP throttling (a few req/s) | ❌ no rate limiter (docs say add one) | ✅ DBOS queue `limiter` | ✅ same | ❌ your own limiter |
| Crash mid-pipeline → resume from last step | ❌ fail, or restart from scratch | ✅ DBOS resumes from last completed step | ✅ same | ✅ resumes from last super-step |
| Shortlist evaluator agent (tools, cited report) | ✅ strong | ✅ strong | ✅ strong | ✅ strong (more ceremony) |
| Crash mid-agent | 🟡 `checkpoint="tool-batch"` + manual `acontinue_run`; queue retry restarts | 🟡 whole Agno run as one DBOS step, re-run on crash (or add tool-batch checkpoint) | ✅ `DBOSDurability` checkpoints each model and MCP call; tools need `@DBOS.step` | ✅ per super-step |
| Approval gate waits days, survives redeploy | ✅ durable-queue pause, exactly-once continuation | ✅ `DBOS.recv(timeout=7d)` | ✅ same | ✅ `interrupt()` + checkpointer; the interrupted node re-runs on resume |
| Idempotent purchase after approval | 🟡 your idempotency key (Porkbun supports it) | ✅ DBOS step + workflow-ID key | ✅ same | 🟡 separate node + your key |
| Approval expiry / timeouts | 🟡 checked lazily; needs a cron | ✅ `recv` timeout | ✅ same | 🟡 your code |
| Cost budget per run | 🟡 metrics tables + your checks; `tool_call_limit` | 🟡 same + DBOS workflow state | 🟡 usage limits on runs + your checks | 🟡 your code |
| Multi-model (Claude, OpenAI, OpenAI-compatible) | ✅ incl. fallbacks | ✅ | ✅ | ✅ |
| Structured output | ✅ `output_schema` | ✅ | ✅ (core strength) | ✅ |
| MCP | ✅ | ✅ | ✅ | ✅ adapters |
| Evals | ✅ built in, stored in DB | ✅ | ✅ `pydantic_evals` | 🟡 LangSmith or third party |
| Tracing / OTel → Langfuse or Logfire | ✅ DB traces + OpenInference OTLP | ✅ (+ DBOS OTel) | ✅ Logfire native, OTel | ✅ LangSmith; Langfuse via callback/OTel |
| Next.js streaming | ✅ AG-UI / SSE, resumable on queue | ✅ Agno AG-UI for the agent; DBOS events/streams for the pipeline | ✅ AG-UI adapter + DBOS streams | ✅ stream modes; CopilotKit |
| Ops footprint (one Postgres, small VPS) | ✅ | ✅ (two sets of tables, one DB) | ✅ | ✅ (+ external queue) |
| API stability over a 2–3 month build | 🟡 breaking changes even in minors | 🟡 | 🟡 3-month no-break window | ✅ no breaking changes until 2.0 |
| Glue you must write | most (durability, rate limits, long cron) | DBOS↔Agno wrapper (PR #8820 closed unmerged) | least (official capability) | queue, cron, limiter |

## 4. What I would choose, on merits

**Pydantic AI v2 + DBOS stays first, narrowly. Agno for the agents + DBOS for the pipeline is a legitimate second. Agno alone and LangGraph rank below both.**

Why Pydantic AI + DBOS is ahead:
- The official `DBOSDurability` capability gives per-model-call checkpoints inside the same workflow that holds the approval wait and the purchase. That is one durability model end to end.
- With Agno, the DBOS integration (#8820, July 2026) was closed without merging. You either wrap a whole agent run as one DBOS step, which re-runs every LLM call after a crash (acceptable for a 1–3 minute evaluator, but wasteful), or you run two recovery mechanisms side by side (Agno's tool-batch checkpoints and DBOS).

Why Agno + DBOS stays close:
- Agno gives more for free on the agent side: an AG-UI endpoint in one line, evals (including trajectory checks) stored in Postgres, traces in Postgres, fallback models, tool-result offloading, and a ready REST API for runs.
- If the spike shows that the agent, console streaming and evals take clearly less code in Agno, that can outweigh the coarser checkpoint.

Why not Agno alone:
- Three needs run through docs-confirmed gaps: workflow crash recovery, rate-limited fan-out, and schedules longer than 5 minutes.
- Working around them means rebuilding a small DBOS by hand.

**Evidence that would change the choice:**
- Toward Agno: Agno ships workflow step checkpointing or merges a DBOS integration; the scheduler gets a lease refresh or a fix for long jobs; #11116 and #8901 are fixed; the spike shows at least 30% less code for the evaluator + streaming + evals.
- Away from Pydantic AI: v2.x minor releases break `DBOSDurability` during the build, or the durability-capability migration stalls.
- Toward LangGraph: the hiring signal is weighted above build speed (finding 04 §5), or the pipeline turns out to need real cycles.

## 5. If the owner picks Agno anyway: the safe shape

- Run DBOS in the same FastAPI process as AgentOS, on the same Postgres (separate schemas):
  - Cron ingest, queues with `limiter` for scoring and RDAP, `recv` for approval, and the purchase step all live in DBOS.
  - Call the shortlist agent from a DBOS step as `await agent.arun(...)` with `checkpoint="tool-batch"`, and have the step resume via `acontinue_run` when it finds a RUNNING row from a dead process.
- Keep these out of Agno:
  - Agno Workflows, the Agno scheduler and durable-queue retries for the pipeline.
  - LLM-callable purchase tools. The purchase is a DBOS step keyed by the workflow ID.
- Stream to Next.js through Agno's AG-UI or SSE for the agent and DBOS events for pipeline progress. Export traces with OpenInference to Langfuse or Logfire; skip the paid Control Plane.
- Pin `agno==3.2.x` exactly, and budget one migration day per major.

## 6. Half-day spike that settles it (about 4 hours)

Same task in both stacks: a shortlist evaluator for 3 names. It uses three stubbed tools (comps, trademark, RDAP with an artificial 2 req/s limit), Claude plus one OpenAI-compatible endpoint, and a typed `Verdict` with citations. It runs inside a DBOS workflow: evaluate → `set_event(quote)` → `recv("approval", 7d)` → a fake idempotent `purchase(idempotency_key=workflow_id)` that logs every call.

| Hour | Do | Pass criteria |
|---|---|---|
| 1 | Build it in Pydantic AI + `DBOSDurability`, then in Agno (agent run wrapped in a DBOS step, `checkpoint="tool-batch"`) | Both return a valid `Verdict`; count lines of code (excluding shared tools) |
| 2 | `kill -9` mid-agent (after the 2nd tool call) and mid-wait; restart | Pydantic AI resumes without repeating model calls; Agno either re-runs or resumes via `acontinue_run`. Record repeated model calls and tokens. Purchase log shows exactly 1 call after approval |
| 3 | Redeploy (new code version) while paused; approve via a FastAPI endpoint; also enqueue 500 fake RDAP checks through a DBOS queue with `limiter` | Approval resumes the same workflow; observed RDAP rate ≤ the limit |
| 4 | Stream the agent to a 30-line Next.js or AG-UI client; export traces to Langfuse Cloud Hobby (free); run one trajectory eval (Agno `ReliabilityEval` vs `pydantic_evals`) | Both stream tokens and tool events; traces appear; eval fails when the trademark tool is skipped |

Optional 30-minute add-on that confirms the Agno-alone gap: an Agno Workflow (3 function steps) on `QueueConfig(durable=True, max_attempts=2)`, killed during step 2. The expectation is that step 1 runs again.

Decision rule: pick Agno + DBOS if its code is at least 30% smaller and its crash-repeat cost is acceptable (one evaluator re-run ≈ cents). Otherwise keep Pydantic AI + DBOS.

## 7. Could not verify

- Agno's current README performance figures (instantiation time, memory per agent); I could not read the README this session.
- Whether a scheduled run fired with `background=true` releases the 300 s scheduler claim early.
- Exact mapping of the Control Plane "Approvals" view to the open-source approvals endpoints.
- Measured RSS of an idle AgentOS process. The only number found is an import time of 1.0–1.4 s (benchclaw.io, third party).
- Whether using the free Control Plane through an SSH tunnel to `localhost` is allowed by the plan.
- The DBOS integration PR (#8820) was closed on 2026-07-23. I did not find the reason or any plan to revive it.
- Pydantic AI and LangGraph facts are carried over from finding 04 and were not re-checked here, except the DBOS capability page (https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos).

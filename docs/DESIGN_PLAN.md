# Namesmith design plan

Written 2026-11-24 from eleven research reports in [`docs/research/`](research/) and a Jev-scored copy of r/Domains (117,914 posts and comments). Claims below cite the report they come from, as `[01]` to `[11]`; the reports carry the source links. Figures marked *unverified* were not confirmed on a primary source.

You asked for two variants side by side. They are in section 3, with my recommendation after them. The architecture in sections 4 to 8 serves both, because about two thirds of the system is the same.

## 1. What the research found

1. **Name generation and availability checking are free and saturated.** Namelix is free with about 1M visits a month; GoDaddy, Namecheap, Porkbun and Instant Domain Search bundle AI naming; free MCP servers already do availability and USPTO search `[01]`. On Reddit, generator and scanner launches are mocked or removed ("annoying vibecoded SaaS"); about half of launch-titled posts were removed in 2025-26 `[09]`.
2. **Beginner flipping does not pay.** Sell-through is 0.5-2% of a portfolio a year, 3-6% for top portfolios; Atom's average time to sale is 79 weeks; fees are 5-30% `[02][08]`. Hand-registered, AI-generated and trend names are described as the standard beginner loss `[08]`. Under $100 buys 7-10 names, which is less than one expected sale a year.
3. **Single-number appraisals are distrusted.** Tools disagree by 10-50x on the same name; one vendor's own backtest put 31% of estimates within 2x `[02][08]`. What the community trusts is comparable sales and reasons `[09]`.
4. **The pain is at decision moments.** "What is this worth" is the largest cluster (about 14% of posts, 1,100-1,800 a year). The fastest-growing are transfer breakage, losing control of an organisation's domain, and pre-purchase due diligence `[07]`. Founders ask the same questions as in 2020 and get opinions without numbers: comps appear in 8 of 709 naming threads, trademark checks in 13 `[10]`.
5. **Willingness to pay sits in acquiring a taken name**, with stated budgets of $1k to $50k and brokers charging about $100-180 plus 20% `[10]`.
6. **Trust blocks portfolio tools.** Owners will not hand registrar API keys to a third party, and no read-only registrar API exists `[07][09]`. Read-only public data plus human-approved writes fits.
7. **The data is mostly free, with two gaps.** RDAP, DNS, Wayback, GoDaddy auction inventory files, registrar check endpoints and CZDS cost nothing `[03]`. NameBio's terms ban use in a product (only its free TLD and keyword stats are usable, with attribution), and the US has no trademark name-search API `[02][03]`.
8. **Buying through an agent is solved plumbing.** Porkbun's API lets any account register, with `dryRun`, an idempotency key and a $100 order cap; it also ships an MCP server `[03][06]`. The unsolved part is scope and approval.
9. **Most of the system is a pipeline, not an agent.** Only the shortlist evaluator needs a tool-calling loop `[04]`.
10. **The 2025 code is not worth evolving.** A six-node linear graph with a gpt-4o-mini 1-10 scorer; reuse the deploy files and the table UI only `[06]`.

## 2. Decisions already taken

A human approves every purchase. Real-money budget under $100. Sources in scope: unregistered names, expiring and dropped names, under-priced aftermarket listings. Runtime models: Claude, OpenAI and others, Jev for bulk scoring. Showcase first, built to take paying users. Two to three months, solo. Docs live in this repo for now; the build starts in a fresh repository.

## 3. The two variants

### Variant A: Evidence Desk (evaluation core)

Give it a domain, a few candidate names, or a feed of thousands. It gathers evidence, applies gates, and returns a cited memo per name: verdict (proceed, stop, needs a human), what was verified, what was estimated, what could not be checked. Where comparable sales exist it gives a wholesale and a retail band; where they do not, it says "worth the registration fee" or abstains.

Three entry points on one engine:
- **Pre-flight** for a founder: 2-5 candidates compared on availability, five-year cost, say-aloud and spelling, variants held by others, trademark and existing-brand collisions, handles, history `[10]`.
- **Taken-name desk**: who holds it, is it listed, offer band from comps, draft message; the human sends `[07][10]`.
- **Investor triage**: daily auction and closeout inventory filtered to a short queue with reasons; approve a buy within budget `[02][08]`.

### Variant B: Generate and flip (the 2024 loop, modernised)

Trend research, generation, scoring, availability, human-approved purchase, listing for resale. Modernised with a distinctiveness measure against other models' output (models converge on the same names `[01]`), Jev gates in place of 1-10 LLM scores, Porkbun for purchase, Afternic or Spaceship for listing `[02][03]`.

### Side by side

| | A: Evidence Desk | B: Generate and flip |
|---|---|---|
| User | Founder choosing or acquiring a name; investor triaging feeds | You as investor; later other investors |
| Evidence of demand | Largest and fastest-growing Reddit clusters; budgets of $1k-50k for taken names `[07][10]` | Demand to generate is met free; demand for profit is real but the method is the known beginner loss `[08]` |
| Competition | Shallow scorers; clearance tools at $5-99; Atom's paid screening from $449 `[01][06]` | Namelix, registrars, dozens of generators `[01]` |
| Measurable success | Gate accuracy, sell/avoid agreement, rank quality on reported sales, abstention rate | Sales. Expect under one in the first year on $100 |
| What $100 does | Buys 5-8 well-evidenced names as the product's own public track record | Is the whole business model |
| Showcase story | Evals, calibrated abstention, cited evidence, approval gate, MCP server | A full agent loop that buys things; results unprovable inside 3 months |
| Main risk | Sold-price data is thin and licence-restricted; trademark screening is a signal, not clearance | Building what the market gives away, then waiting 79 weeks for feedback |
| Revenue path | Per-report or subscription for founders and agencies; free tier as MCP tool | Portfolio profit; a tool for investors, who are sceptical and tool-saturated `[02]` |

### Recommendation

Build A, and keep B's generator as one candidate source inside it. B is A plus two modules (a generator feeding the queue, a listing step after purchase), so nothing is lost by this order; the reverse order builds the commodity parts first. B's claim to profit should be tested as an experiment with the $100, reported honestly, and not promised.

## 4. Architecture

```
sources ──► candidates ──► gates ──► features ──► evaluator ──► memo ──► approval ──► purchase ──► (listing)
 feeds        Postgres     code+Jev   code+Jev    agent,        cited    human        Porkbun      Variant B
 user input                                        shortlist     report   decision     dryRun, cap
 generator                                         only                   packet       idempotent
```

**What is code, what is a model call, what is an agent** `[04]`

| Step | Volume | Implementation |
|---|---|---|
| Ingest feeds (GoDaddy auction inventory, closeouts, user lists) | 10k-100k a day | Scheduled code |
| Hard gates: length, hyphen, digits, TLD sale counts, premium renewal | all | Code |
| Soft gates: radio test, misspelling, real-word type, named end-user exists, brand overlap | all survivors | Jev Nouls, one request per name (about $0.00003 each) |
| Availability and price | survivors | RDAP throttled and cached; registrar check only for the shortlist and again at purchase `[03]` |
| Evidence gathering and memo | tens a day | Tool-calling agent (Claude Sonnet class), cited output, stronger model on low confidence |
| Purchase | a few a month | Deterministic function behind approval. Never a tool the model can call |
| Trend or market research (Variant B) | weekly | Agent, optional |

**Evidence providers** (each returns a fact, its source and a timestamp): RDAP history and registrar; DNS and MX; Wayback first-seen and prior use; registrations of the same string in other TLDs; TLD and keyword sale statistics (NameBio free stats, attribution required); public reported sales (DNJournal, Sedo, Atom pages) for comps; trademark screen (Instant Domain Search MCP for USPTO, EUIPO portal; *access unverified*); blocklists and Safe Browsing; handle availability; registrar price and renewal `[03]`. Backlink data is paid (DataForSEO, $50 minimum) and deferred.

**Scoring rules.** Report `[08]` lists 23 rules experienced members apply, split into gates (TLD with single-digit sale counts, radio-test failure, hyphen, exact-match keyword strings, no nameable end user, trademark overlap, premium renewal) and features. Implement gates first; they remove most candidates cheaply. No dollar oracle: the output is a rank, a verdict and, only with comps, two bands.

**Purchase gate.** A decision packet shows the exact action, price and renewal, evidence with freshness, risks, budget left and expiry `[05]`. On approval the system re-checks availability and price, calls Porkbun with an idempotency key, and writes a ledger row. Caps: per name, per month, and the registrar's own $100 order cap. Premium names are handed to you on the registrar's site.

**Data model** (Postgres): `candidate`, `source_run`, `evidence` (fact, source, fetched_at), `gate_result`, `evaluation` (verdict, bands, confidence, model, trace id), `approval`, `purchase`, `ledger`, `outcome` (later sale or drop, for calibration).

**MCP server.** Expose `evaluate_domain`, `compare_candidates` and `request_purchase` (which only creates an approval). This is the distribution path for founders who build with coding agents, and MCP is named in job posts more often than any framework `[04][06]`.

## 5. Stack

- **Pydantic AI v2 + DBOS on one Postgres**, FastAPI, Next.js, Langfuse or Logfire for traces and evals `[04]`. DBOS gives crash-safe workflows, rate-limited queues, cron and an approval wait that can last days.
- **Agno, as you asked** `[11]`: its agent layer and approval handling are good (a paused run survives a redeploy and resumes once). It loses on the pipeline: workflows have no step checkpoints, so a crashed run restarts from the beginning and repeats tool calls; there is a concurrency cap but no rate limiter; its DBOS integration was closed unmerged in July 2026; three major versions in about 20 months. Pydantic AI + DBOS is first, narrowly. Agno for the agents with DBOS for the pipeline is a close second and the right shape if you prefer Agno. LangGraph is third on fit, first on hiring keyword.
- **Settle it with the half-day spike** in `[11]` section 6: one evaluator agent, one 5,000-name bulk step, kill the process mid-run, resume, and an approval that waits across a redeploy.
- **Models**: Jev for gates; a small Claude or OpenAI model for extraction; Sonnet class for the memo; a stronger model only on escalation. Routing is code.

## 6. Evals (the centre of the showcase)

1. **Gate tests**: a few hundred hand-labelled names per gate.
2. **Sell or avoid agreement**: Reddit appraisal threads. In a 60-thread sample 53% carried a number or a clear verdict `[08]`; build about 300 labelled threads. Labels are single-commenter, so use them for direction, not price. The corpus is personal-use: publish metrics, never text.
3. **Rank quality**: names from public sale reports mixed with unsold look-alikes; measure whether sold names rank higher.
4. **Distinctiveness benchmark** (Variant B): collision, availability and trademark-conflict rates against Namelix and plain ChatGPT `[01]`.
5. **Paper ledger and the $100 experiment**: every pick logged with evidence, then followed.
6. **Front-running canary study**: searches at several registrars against an unsearched control set, watched through RDAP. Complaints grew from 11 thread starters in 2023 to 77 in 2025 and nobody has data `[07]`. A null result is still publishable. Observation only.

## 7. Console

Keyboard-first triage queue (list, detail, evidence) in the manner of Linear's inbox; per-factor score breakdown with "not enough data" in place of a grade; a run tray with six states in place of a chat scroll; the approval packet; a small ledger view. Written `DESIGN.md` and an anti-slop rule list in CI `[05]`. No purple gradients, glass, gradient text or card-in-card.

## 8. Phases (about 11 weeks)

| Weeks | Deliverable |
|---|---|
| 1 | Fresh repo; framework spike; Postgres schema; RDAP, Wayback and registrar-check providers with caching |
| 2-3 | Gates in code and Jev; gate test sets; first feed ingest (GoDaddy auction inventory) |
| 4-5 | Evaluator agent and memo; comps from public sale reports; tracing; evals 2 and 3 |
| 6 | Approval packet, Porkbun purchase with dryRun, ledger, caps |
| 7-8 | Console: triage queue, evidence view, run tray |
| 9 | MCP server; founder pre-flight and taken-name entry points |
| 10 | Variant B modules: generator with distinctiveness check; listing step if wanted |
| 11 | Canary study write-up, eval report, README with screenshots, deploy |

## 9. Risks and open items

- **Comps licence.** Without NameBio, price bands rest on public reports and free statistics. Ask NameBio for written permission early; design to work without it.
- **Trademark.** A screen only, always labelled as not legal advice. USPTO and EUIPO access paths need a hands-on test.
- **Launch.** Not on r/Domains (self-promotion rule, hostile to AI launches). Lead with measured results and the method `[09]`.
- **Needed from you when building starts:** a Porkbun account with API key and prepaid credit; a GoDaddy Auctions membership for the API; free keys for Safe Browsing and EUIPO; a Langfuse or Logfire account.

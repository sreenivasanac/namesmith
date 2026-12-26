# 06. Code audit of previous attempts, and agent-era opportunities

Date of research: 2026-11-24. Part A is from reading the local repository. Part B is web research; every claim carries a URL, and anything I could not verify is marked "unverified". Two Exa searches (.ai economics retry on first call, portfolio tools) hit Exa's free-tier rate limit once and were re-run; no topic was left uncovered except Reddit/Kosha (see "Not done").

## What this means for the design

1. Start a fresh repo. Reuse only the Postgres/FastAPI/Next.js skeleton ideas and the three-table split (name, availability, evaluation); the pipeline code is a 6-node linear LangGraph with an empty context node, a stub-able availability check and a gpt-4o-mini scoring prompt. About 700 lines of agent code carry nothing worth keeping.
2. Registrar access for agents is now solved by vendors, so do not build it. Porkbun ships an official hosted MCP server (search, price, register, dry-run, spend limits, webhooks, aftermarket search) and Cloudflare has a Registrar API in beta (search, check, register; no premium, no renewals/transfers yet). Build on these; the human-approval gate is the product, not the plumbing.
3. The "agents buy domains" market already exists (Conway, StableDomains, domani.run, Atom x402, Daski) and the unsolved part is authority and scope, not payment. A "budgeted, human-approved purchase gate for agents" is a defensible differentiator and matches the owner's decided constraint.
4. The best-evidenced paid pain for small teams is brand and naming safety, not valuation: phantom squatting (LLM-hallucinated domains, Unit 42, 2026-06-30), lookalike monitoring, and trademark screening. Competition is crowded and priced at $29 to $99 a month, so a solo builder wins only with a narrow angle.
5. Aftermarket economics have shifted: Dan.com closed 2025-06-27 and its lease-to-own moved into Afternic; Afternic LTO claims up to 3x faster sales (vendor claim). Lease-to-own and landers are now commodity features of the marketplaces, so a "listing agent" must sit on top of them (APIs), not replace them.
6. .ai is the clearest investor-economics story: two-year wholesale now $160 (from 2026-03-05), roughly 1 million names, 90% renewal rate. A renew-or-drop agent for .ai portfolios has a real, quantifiable cost basis.
7. LLM-search (AEO/GEO) research shows page content and brand knowledge drive citation; domain name keywords have only a weak URL-path association. Do not sell "AEO domain value" as a feature; at most treat it as a low-weight signal.
8. Per-attribute LLM 1-10 scoring is dated. Replace with pairwise/rubric yes/no scoring (fits TypeSafe Jev), calibrated against real sales data, plus hard checks (trademark, pronunciation, length, availability) computed in code.
10. Target user: evidence favours "founders/builders needing a safe, checked name and a one-click purchase" first (broad, recurring, agent-integrable) with an investor-mode on top; the investor-only market is crowded by established tools and slow to prove.

---

## Part A. Audit of the previous attempts

### A1. Timeline and what exists

| Item | State | Evidence (local path) |
|---|---|---|
| 2024 attempt: agents | LangGraph scripts with GPT-4, 5 "bots" (market research, generator, scoring, availability, graph), about 700 lines | `old_code/namesmith_agents/agents/*.py`, `main.py` |
| 2024 attempt: console | Next.js 14 + Prisma + Supabase dashboard (domain table, filters, details sheet), a Vercel live demo link in README | `old_code/namesmith_console/` |
| 2025 attempt (the `namesmith` repo) | 39 commits, 2025-10-02 to 2025-10-26. FastAPI + SQLAlchemy/Alembic + LangGraph + LiteLLM; Next.js 15 dashboard; Docker Compose + nginx deploy | `services/`, `apps/web/`, `deploy/` |
| New research scripts | `research/scripts/build_db.py`, `jev_screen.py`, data files; untracked | `research/` |
| Git state | Last commit 2025-10-26. Untracked: the PDF and `research/`. Modified: `.gitignore`, three docs | `git status` |

### A2. What was actually built and works (2025 repo)

Pipeline (`services/agents/graph.py`): `gather_context -> generate -> dedupe -> score -> availability -> persist -> END`, strictly linear, compiled without a checkpointer, run in the API process through `asyncio.create_task`.

| Stage | What it really does | Works? |
|---|---|---|
| gather_context | Returns two empty lists (`trends: []`, `company_examples: []`). Placeholder | No. The "market research" agent, the core idea of the 2024 project statement, does not exist in the new repo |
| generate | One LiteLLM call, default `gpt-4o-mini`, JSON `{items:[label,tld,reasoning]}`, prompt in `prompts.py` ("TODO update the logic with old_code") | Works, generic quality |
| dedupe/filter | Lowercase dedupe, length 4-15 | Works, trivial |
| score | One LLM call scores a whole batch on memorability, pronounceability, brandability, overall (integers 1-10), clamped. A `scoring_rubric_weights` setting exists but is not applied (the code computes it and never uses it) | Works, but it is the dated pattern (see A5) |
| availability | Providers: WhoisJSON, WhoAPI, and a random stub (80% "available"). Sequential per-domain HTTP calls | Provider code works; 2 "real API" tests fail without live keys. No DNS/RDAP precheck, no premium/aftermarket detection, no price |
| persist | Writes domain, availability, evaluation rows | Works with Postgres |

Also built: job table + agent_run table, REST endpoints for jobs and domains (list with cursor), a Next.js dashboard (login, jobs list/new/detail, domain explorer with filters, details sheet), and a containerized VPS deploy (api, web, nginx, SSL docs).

Tests: 8 collected, 6 pass, 2 fail (`test_whoapi_..._real_api`, `test_whoisjson_..._real_api`; they call live services; `uv run pytest`, run 2026-11-24). No database integration tests (the docs say so).

### A3. Architecture and data model

- Tables (`services/api/db/models.py`): `DomainName` (label, tld, display_name, length, agent_model), `DomainAvailabilityStatus`, `DomainEvaluation` (3 scores + overall + categories/keywords arrays), `DomainSeoAnalysis` (keywords, relevance scores, domain_age, potential_resale_value, trademark_status as free text; never populated), `AvailabilityCheck` (method, raw JSONB, ttl), `Job`, `AgentRun` (input/output JSONB, trace_id, eval_scores), `User`, link table `JobDomainLink`.
- Shared Pydantic schemas in `packages/shared_py`, mirrored by hand in `packages/shared-ts`.
- Only migration: `0001_initial_schema.py`. The Better Auth tables are referenced in a cache but the `0002` file is missing from `versions/`.
- Missing for the new product: a purchase/order entity, approval state, budget ledger, portfolio/holding, listing/offer, price history, watchlist, audit log, and any notion of "source" (unregistered vs expiring vs aftermarket), which is the new scope.

### A4. Quality verdict per component

| Component | Verdict | Reason |
|---|---|---|
| LangGraph linear pipeline (`graph.py`, nodes) | Drop | Six steps that a plain async function would do. No checkpointer, no human interrupt, no fan-out. The repo's own review notes (`agent_communication/workflow_orchestration.md`) list the missing checkpointer and interrupt. Framework choice should be re-made (separate track); the pipeline logic is small enough to rewrite |
| Prompts (`prompts.py`) | Rewrite | One generic "expert brand strategist" prompt, ignores the context node. Parsing code strips code fences and falls back across shapes, which structured outputs make unnecessary |
| LLM scoring provider | Rewrite | Single-call batch of integer 1-10 attributes; unweighted; no calibration; "rubric_version" stored but unused |
| Availability providers (WhoisJSON, WhoAPI, stub) | Rewrite | Sequential, no RDAP/DNS precheck, no price, no premium detection. Replace with registrar-native check (Cloudflare `domain-check`, Porkbun `check_domain`) and RDAP. Keep the idea of a provider interface and a stub for tests |
| Settings (`settings.py`) | Drop | Per-stage timeouts and weights; model default `gpt-4o-mini` |
| API (FastAPI, repositories, serializers, routers) | Keep patterns, rewrite code | Cursor pagination and repository layer are fine. Auth is not: `auth.py` decodes a base64 JSON token containing `userId` with no signature, and auto-creates a user from it, so anyone can forge any identity. Unacceptable for a product that spends money |
| DB models + Alembic | Keep the first three tables' shape, redesign the rest | Normalised enough; the SEO table is speculative; no purchase or approval model |
| Web dashboard (Next.js 15, shadcn, TanStack Query, Zustand) | Keep as a starting point for the table and filter UI | About 1,500 lines of ordinary shadcn CRUD. No purchase-approval, comparison or detail-evidence views. The owner wants UI that does not look like generic LLM output, so plan a redesign rather than reuse |
| Deploy (Compose, nginx, Dockerfiles) | Keep | Working pattern for the Hetzner box; adapt |
| Shared schemas (py + ts mirror) | Drop | Replace with generated types from OpenAPI |
| `old_code/*` | Archive/drop | GPT-4, LangGraph Studio template, Supabase/Prisma. Historic value only (demo video, screenshots for the portfolio) |
| Docs (`project_design_plan`, 13 files, rules) | Keep as reference | The Entry A/B (investor vs business) idea and the "human in the loop" intent are still right; implementation notes are stale |
| `research/scripts` | Keep | The Reddit-corpus and Jev screening work belongs to the new project |

### A5. What is dated after a year of model progress

- `gpt-4o-mini` default for generation and scoring; LiteLLM `response_format` plus manual JSON repair. Current runtime options (Claude, OpenAI, TypeSafe Jev per the brief) support schema-enforced output.
- Per-attribute 1-10 scores for "memorability/pronounceability/brandability": ungrounded numbers that models cluster around 7-8. Better: pairwise comparison or yes/no rubric questions (cheap with Jev, $0.042/M input tokens), calibrated on real sale/registration data.
- "Market research" done by asking an LLM to list companies and trends (2024 `market_research_bot.py`), later left empty. Current options: search APIs, Reddit/aftermarket data, real sales comps.
- Availability via generic WHOIS-status APIs. Now registrars themselves expose real-time check with pricing (links in B1).
- Hand-written agent loop with no durable state, no human interrupt, no cost tracking. For a product that moves money, spend limits, idempotency keys and dry runs are baseline (Porkbun documents these: https://porkbun.com/mcp).
- Hard rules that should be code, not LLM judgement: length, characters, trademark hit, premium flag, price caps.

### A6. Fresh repo or evolve this one?

Fresh repo. Reasons: (1) the agent core is thin, so little is lost; (2) auth must be replaced before anything touches payment; (3) the scope changed from "generate and score names" to "source, vet, buy under approval, list" which needs a different data model (orders, approvals, budget, holdings); (4) the old repo is tied to Celery/Redis stubs, Better Auth leftovers and a missing migration; (5) a fresh repo gives a clean commit history for the employer showcase. Copy over: deploy files, the filter/table components, and the cursor pagination pattern. Keep the old repo public or archived as "v1" for the story.

Caveat: this audit is from reading code and docs; I did not run the full stack (needs Postgres and API keys), and I did not read `.env` or `namesmith_api_keys.txt` as instructed.

### A7. PDF pages 41-54 (project workbook)

What those pages hold (Coda export):
- Availability API comparison notes: WhoAPI "1 million requests/month = $99"; WhoisJSON "$50 for 2,000,000 requests/mo"; WhoisXML "expensive"; Domainr and RapidAPI options; the note to avoid GoDaddy. A cheap DNS-lookup-first check to cut paid calls "around 90%" (the owner's own idea, unverified).
- Status taxonomy for availability: Available, Not available, Auction, Premium. Still the right taxonomy; it matches Cloudflare's `tier: premium` and Porkbun/aftermarket distinctions.
- Purchase and listing notes: IONOS and Porkbun APIs have no availability endpoint (that is no longer true for Porkbun, see B1); "agent will put up the domain for resale automatically" (open TODO: registrar APIs for auction/bidding).
- Task tracker, an expense tracker totalling $3.00, and a page of account details.

---

## Part B. Agent-era and adjacent opportunities

### B1. Facts about the infrastructure agents can use now

| Fact | Source |
|---|---|
| Porkbun's official MCP server (hosted at mcp.porkbun.com, or `npx @porkbunllc/mcp-server`) covers availability, pricing, registration, renewal, transfers, DNS, aftermarket search, webhooks; dry runs, spend limits, idempotency keys; a `no-purchases` endpoint exists; pay by account credit, USDC over x402, or Stripe Link card. Free | https://porkbun.com/mcp , https://porkbun.com/llms.txt |
| Cloudflare Registrar API in beta: search, real-time check with price, register (up to 20 domains per check; 500 domains/account limit; non-refundable; premium domains not supported; renewals, transfers, contact updates not yet available; `.ai` requires 2-year minimum) | https://developers.cloudflare.com/registrar/llms-full.txt , https://developers.cloudflare.com/api/resources/registrar/subresources/registrations/methods/create/ |
| Namecheap API needs one of: 20 domains, $50 balance, or $50 spent in 2 years, plus IP whitelisting (from a community wrapper's README; verify on Namecheap's own page before relying on it) | https://github.com/Primeta-AI/mcp-namecheap-registrar |
| Community multi-registrar MCP servers exist but are small: `domain-suite-mcp` 24 stars, last update 2026-11-05; `domain-search-mcp` 28 stars, updated 2026-11-12 (GitHub search, 2026-11-24) | https://github.com/oso95/domain-suite-mcp , https://github.com/dorukardahan/domain-search-mcp |
| name.com embedded its API in Replit, Vercel (exclusive registrar), Bolt and Netlify, and supports MCP | https://siliconangle.com/2025/12/09/name-com-expands-api-integrations-across-netlify-replit-vercel-bolt/ |
| Agent-native registrars paying in USDC through x402: Conway Domains, StableDomains (MCP, 39 tools, .com $16.99), domani.run, Atom (announced by Coinbase Business 2026-10-27), Daski (testnet) | https://docs.conway.tech/domains , https://stabledomains.net/llms.txt , https://domani.run/en/setup , https://nitter.gq/CoinbaseBiz/status/2115114597850206608 , https://sandbox.daski.io/ |
| Key criticism: payment settles but scope of authority does not travel with the 402 response; a domain is an irreversible purchase with a renewal obligation | same Coinbase thread (a reply by L. Epure) |

Design consequence: for a $100 budget with human approval, Porkbun (cheap, official MCP, spend limits) and Cloudflare (at-cost pricing, beta API) are the practical registrars. Verify current Cloudflare price per TLD at purchase time; the example response shows `.dev` at $10.11 (docs example, not a price list).

### B2. Ranked top 10 opportunities

Difficulty scale for a solo builder in 2-3 months: Low (weeks), Medium (1-2 months), High (does not fit).

| Rank | Idea | Who has the pain | Evidence it is real | Who already serves it | Solo difficulty |
|---|---|---|---|---|---|
| 1 | **Budgeted, approval-gated domain purchasing agent** for founders and AI builders: names checked for availability, price, renewal cost, trademark and risk, then bought through Porkbun/Cloudflare MCP after human sign-off | Founders using AI to ship apps; agents that need a domain mid-task | Agent registrars exist but ignore scope and approval (Coinbase thread above); builders must buy a paid plan and a domain to leave `lovable.app`/`bolt.host` (https://vibecodezero.dev/guides/where-to-host-a-vibe-coded-app/); AI name generators mostly do not check availability (a vendor-run test found about 30% of suggestions free; treat as unverified: https://namemy.app/blog/ai-business-name-generators-compared) | Porkbun MCP, Cloudflare, StableDomains, Namelix (names only), Squarespace generator | Low-Medium. Plumbing is vendor-provided. Moat is the approval/budget/audit UX |
| 2 | **Naming plus clearance in one**: generate names, then rank by .com/.ai availability, USPTO conflict, handle checks, pronunciation | Founders naming a company | Many entrants (Brandmity, ClearedName, Pentonym, Zylmark $4.99/search, Vibelo $10) show demand and a crowded space; all carry "not legal advice" disclaimers | Brandmity (USPTO + MCP), ClearedName, Pentonym (US+EU), DocJuris, GleanMark for lawyers ($99/month) | Medium. Needs the USPTO data path; differentiation is thin, so combine with idea 1 rather than ship alone |
| 3 | **Phantom-squat and lookalike watch for small teams** (LLM-hallucinated domains for your brand, typo and lookalike registrations) | Startups and agencies; also any company whose docs agents hallucinate | Unit 42 generated about 250,000 non-registered hallucinated domains across 913 brands and observed attacker registrations 18-51 days after identification (a deliberately adversarial test, not a prevalence rate) | notolens ($29 and $99/month, with MCP, launched 2026-10-05), HashGo, SecurityAlert, Have I Been Squatted, Dataprovider BrandDefender, MarkMonitor (enterprise) | Medium. Detection is easy; the cost is zone/CT data and takedown workflow. Crowded, so only viable as a feature of the naming product ("also register these defensive names") |
| 4 | **Renew-or-drop portfolio advisor** (esp. .ai) | Investors with 50-5,000 names | .ai wholesale two-year price $160 from 2026-03-05; retail renewals about $83-86 a year at low-cost registrars; industry baseline sell-through about 1% (appraisal vendor assumption, not an audited figure); investors cite carrying cost vs sales | Appraise.net Portfolio Analyzer, spreadsheets, NamePros threads, DN Pro, registrar dashboards | Medium. Needs data on comps; the owner has no portfolio, so validation is hard. Sources: https://4ai.ai/news/ai-wholesale-price-rises-to-160-for-two-years/ , https://dev.to/instarenewal/the-mid-year-price-hike-surprise-how-to-budget-for-renewal-rate-jumps-after-promo-terms-end-6kc , https://appraise.net/help?article=&category=portfolio-analyzer |
| 5 | **Dropped/expiring-name vetting** (history, spam/blacklist, backlink and Wayback checks before buying) | Investors and SEO buyers hunting expiring names; also defenders | About 50,000 dropcatch re-registrations a day in gTLDs, nearly 20% of daily registrations (Infoblox, H1 2026, vendor measurement); Google's expired-domain-abuse policy and March 2026 update hit rebuilt expired sites | Expireddomains.net-style tools, DropCatch, SEO tools | Medium. Data is the hard part; source of expiring lists in scope per the brief. Good fit for an agent (check many signals per name) |
| 6 | **AI-built lander plus offer inbox for sellers** (auto-generate a sales page, route offers, set lease-to-own terms through marketplace APIs) | Small sellers who lack tools after Dan's closure | Dan.com closed 2025-06-27, listings moved to Afternic; Afternic claims LTO sellers grew revenue 26% and sell up to 3x faster (vendor claim, 2026-10-29); down-payment feature launched; Portfolio API control "coming soon" | Afternic Custom Lander, Atom LTO (up to 36 months), Sedo, Efty | Medium. Lander is easy; marketplace APIs and escrow are gated. Low differentiation as a standalone |
| 7 | **Automated outbound to end-user buyers** (find companies likely to want a name, draft respectful outreach, human approves each send) | Investors with premium names | Industry writing says outbound produces mid-to-premium sales and must be targeted (https://dn.org/channel-mix-models-afternic-vs-dan-like-landers-vs-direct-outreach/ , https://dn.org/reducing-commissions-by-selling-direct-to-end-users/); marketplace fees 15-25% on Afternic, 10-20% on Sedo (https://siteappraiser.com/blog/afternic-vs-sedo-vs-dan/) | Manual practice, LinkedIn/Crunchbase, generic cold-email tools | High. Cold-email deliverability, compliance and reputation risk, no conversion data. Not for a 100-dollar, portfolio-demo scope |
| 8 | **Agent identity and discovery on domains** (help owners publish `_agent` TXT records, ANS or AID verification, DNS/DNSSEC setup) | Companies exposing MCP/A2A endpoints | GoDaddy-led Agent Name Service is a Linux Foundation project (Fortune op-ed 2026-11-19, TechTarget 2026-11-10); AID v2.1.1 spec dated 2026-10-02; GoDaddy itself says adoption is not broad ("I don't think they're broadly used right now") | GoDaddy ANS, AID community, NAIS | Low to build, but demand is unproven. A free utility/lead magnet rather than a product |
| 9 | **Domain and mailbox bundles for AI agents** (agent email address, SPF/DKIM/DMARC setup on a dedicated subdomain) | Teams deploying agents that send mail | Agent Identity guide (2026-10-21); `domain-suite-mcp` ships SPF/DKIM/DMARC tools | Agent Identity, AgentMail-style services, registrar mailboxes | Medium. Adjacent, not naming. Park for later |
| 10 | **AEO/GEO domain-value scoring** | Investors pricing keyword names | Evidence is weak: a Searchable study found URL paths that read like the question were used 21% more often, with page title at least as strongly tied; observational only (https://www.searchable.com/data/does-your-url-affect-ai-citations). A 2026 arXiv study found content match and retrieval explain most citation variance, and ChatGPT favours brands it already knows (https://arxiv.org/abs/2610.15033). Nothing found on registered-domain keywords driving citations | None | Not a product. Include only as a transparent, low-weight signal or a content marketing hook |

### B3. Notes on the specific themes in the brief

- **Registrar MCP and agent tooling (Porkbun, Cloudflare, Vercel, Namecheap)**: covered in B1. Vercel's domains run on name.com (exclusive registrar), so a Vercel-hosted app user buys through name.com's API. I did not find a Vercel-specific MCP that registers domains outside name.com; unverified.
- **Domain choice for vibe-coded apps**: Lovable and Bolt require a paid plan for a custom domain and sell domains inside the tool; Vercel Hobby and Netlify Free allow custom domains on free plans (https://vibecodezero.dev/guides/where-to-host-a-vibe-coded-app/ , checked 2026-10-23 by that site). A name-and-buy flow that outputs ready-to-paste DNS records per builder (the records differ per builder: https://bootstrapped.app/tools/ai-app-launch-checklist) is a concrete, small feature.
- **.ai boom and renewals**: about 1 million names (Jan 2026), 90% renewal rate (TechRadar citing Sherwood), two-year minimum, wholesale $160 per two years from 2026-03-05, Anguilla revenue US$80 million for Jan-Jul 2026 and EC$253 million expected for 2026 (https://www.techradar.com/pro/ai-websites-are-booming-and-making-millions-for-this-tiny-caribbean-nation , https://4ai.ai/news/two-letters-beat-every-business-tax-ai-earns-anguilla-us80-million-in/ , the latter is an .ai-focused site that sells names; figures trace to the Jamaica Gleaner). Risks: government concentration, a single registry setting price (the IMF expects the share to settle lower), and Trump's "super intelligence" rebrand that the Anguillian minister says has not hurt sales (https://www.politico.eu/article/anguilla-reassures-population-ai-domain-trump-threats/). A registry price rise is a real tail risk for any .ai holding.
- **Brand protection**: AI-assisted products already ship with an MCP server (notolens, Have I Been Squatted) and per-month pricing; the market is real but served.
- **Trademark clearance automation**: many small tools; all disclaim legal advice; GleanMark (lawyer-focused) claims results matching an examiner's cited marks on one demo (a single case reported by LawSites, https://www.lawnext.com/2026/08/after-his-own-trademark-fight-revealed-gaps-in-trademark-tools-this-fintech-founder-built-his-own.html). Any naming product must show trademark risk as "screening, not clearance".
- **Expired-domain abuse**: Google defines it as spam (https://developers.google.com/search/docs/essentials/spam-policies). For a buyer this means a bought expiring name with an old backlink profile can be penalised if repurposed; a vetting agent can flag it.
- **Lease-to-own and landers**: see rank 6; Atom terms: plans up to 36 months, domain held by Atom until paid, Atom pays .com renewals while it holds the name (https://www.atom.com/help/article/payment-plan-lto-sales-terms-for-sellers).

### B4. What I could not verify or find

- Whether Porkbun or Cloudflare API access has account minimums that would block a first-time buyer (Porkbun pages did not state any; Cloudflare requires billing profile and a default registrant contact). Check on signup, which I am not permitted to do.
- Current Cloudflare per-TLD prices for `.com`, `.ai`, `.io` (only the `.dev` example in docs).
- Real sell-through rates from a neutral source (the 0.5/1/2% figures come from a vendor's calculator and forum commentary).
- Some "case study" pages (for example Orangeful's 38% renewal-cost and 2.4x sell-through figures) read as marketing and I treated them as unverified and did not use them for ranking.
- No evidence found of a registrar offering a purchase API for aftermarket listings beyond Porkbun's "searching taken names that are for sale" (aftermarket search only). Whether purchases of aftermarket names can be completed through an API was not confirmed.

### B5. Not done

- Kosha bookmarks and live Reddit search were not queried in this track; the owner's local r/Domains corpus is covered by other tracks. Evidence here is from web pages only.

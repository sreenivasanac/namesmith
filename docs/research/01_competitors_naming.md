# Track 01: Competitors and alternatives for name generation and founder naming

Researched 2026-11-24. Sources are vendor pages where possible; third-party review sites are marked as such. "Unverified" means I could not confirm it on a primary page.

## What this means for the design

1. Name generation is saturated and free. Namelix is free with no signup and about 1M visits a month (Semrush, Oct 2026), Namecheap/GoDaddy/Porkbun/Instant bundle AI naming for free, and GoDaddy, Instant and Namefi expose free MCP servers. A paid generator has no price umbrella to stand under.
2. Availability checking is a commodity. Instant Domain Search's MCP is free, needs no key, and also searches USPTO trademark records. Namesmith should consume these (or RDAP and registrar APIs), not rebuild them.
3. The weak point of every generator is sameness. A Nov 2026 test across 19 models found they converge on the same names (e.g. "Ledgerly" went from 10 GitHub repos in 2023-24 to 803 in 2026). A design that measures distinctiveness against other model outputs and against the existing web is a real differentiator.
4. Evaluation is the thinner side. Scorers exist (CheckMyBrandName, Namoly, RightName, autoDNG, Valuly, Atom's appraisal) but are shallow, rule-based or closed. CheckMyBrandName already uses Jev, so the owner's cheap-calibrated-scoring idea is validated, and also not unique.
5. Trademark screening is the biggest gap for founders. Most generators do "soft warnings" or nothing; the only deep screening is Atom's paid tiers ($449+). A cheap, honest trademark and handle risk report per shortlisted name is still open.
6. Investors and founders need different things. Founders want "a name I can safely use"; investors want "which names have resale value". No product found serves both well. Atom's appraisal (rated best by Domain Name Wire, Jun 2026) is investor-side; Namelix is founder-side.
7. Every consumer tool stops at a "buy" link (Namecheap affiliate, GoDaddy checkout). That fits the human-approves-every-purchase rule; the affiliate links are how the incumbents earn.
8. Real gaps: non-compound names, niche/cultural naming (English-only is a stated Namelix weakness), audience testing, sayability across languages, and a single "defensibility" report (domain + trademark + handles + collisions).
9. Target user: founders are well served for brainstorming but badly for risk checking, which suggests a "name clearance" product. Investors are underserved by naming tools generally, but that is covered by other tracks.
10. A proof-of-differentiation for the employer showcase: publish an eval of your agent's names versus Namelix/ChatGPT on collision rate, availability and trademark conflicts.

## 1. Landscape table

| Product | What it does | Price / model | Traction | Complaints | Alive? |
|---|---|---|---|---|---|
| Namelix (Brandmark) | LLM trained on brand names; style filters; learns from saved names; inline domain check; trademark screen added (USPTO) | Free, no account. Money from Namecheap affiliate links, BrandBucket links, Brandmark logos at $35/$95/$195 (checked Oct 2026) https://theproofdesk.com/namelix-review | 997K visits Oct 2026, -7% m/m; ~-34% vs prior month in another tracker https://www.semrush.com/website/namelix.com/overview/ https://onelittleweb.com/digital-market-intelligence/ai-tools/branding-tools/ | Skews to portmanteaus and tech suffixes; English-leaning; no audience-fit read; funnel to paid logos https://www.techraisal.com/blog/namelix-review/ https://vellem.io/blog/brand-naming-tools-comparison | Yes. Homepage still claims "more original ideas than ChatGPT" https://namelix.com |
| Namy.ai | Free prompt-to-domain generator, shows availability, upsells Zarla logo/site | Free, beta; Zarla funnel | Unknown | Sample output on the page includes long descriptive names (e.g. "RushedDeliveryOptions.com"); still labelled beta https://namy.ai | Yes (page loads); activity unverified |
| Brandsnap.ai | Name + domain + social handle + basic trademark flag in one pass | Free tier reported (10/day per a review); no pricing page found by reviewers https://www.namemy.app/blog/the-best-ai-domain-name-generator-in-2026-a-hands-on-comparison https://gistdam.com/brandsnap-ai/ | None found | Basic trademark flag only; developer unknown | Doubtful. brandsnap.ai now serves an unrelated site (Authority Hacker) when fetched https://brandsnap.ai . Treat as possibly dead or moved; unverified |
| Domains GPT (oneword.domains) | Style-typed generation (brandable, two-word, portmanteau...) | Credits; lifetime plan via One Word Domains | "Over 15.3M names generated"; but oneword.domains is ~3.8K visits/month, -52% https://oneword.domains/domains-gpt https://onelittleweb.com/digital-market-intelligence/ai-tools/branding-tools/ | Many outputs already registered (2023 NamePros review) https://www.namepros.com/blog/artificial-intelligence-resources-available-today.1299811/ | Page live; traffic fading |
| Nomenate | AI domain generator | Free; "V2 coming" (appraisal, social checks) https://nomenate.com | None found | None found | Page live; V2 promise unverified |
| Nomlen | Free generator + availability across ~1,100 TLDs + premium listings + TLD price compare | Free, affiliate links https://nomlen.com | Unknown (it also publishes self-scored comparisons that rank itself; treat as marketing) | n/a | Yes |
| yournextdomain.com | Is actually an expiring-auction browser with an "estimated value" per name, not a name generator https://yournextdomain.com | Unknown | Unknown | n/a | Yes |
| Brandpa | Not a generator: a premium brandable name store ($1,245 to $50,000 listings) https://www.brandpa.com | Sells names | Unknown | n/a | Yes |
| namefinder | Fetch returned empty content; could not verify | n/a | n/a | n/a | Unverified |
| Atom (ex-Squadhelp, rebrand 17 Apr 2024) | Crowd naming contests + 400K+ brandable domain marketplace + validation (audience tests, trademark research) + appraisal | Contests $299 Bronze, $449 Gold, $749 Platinum, $1,499 Managed, $2,999 Enterprise https://www.atom.com/pricing https://www.atom.com/managed-contests | Trustpilot 4.7 from ~1,222 reviews (company pays for Trustpilot subscription) https://www.trustpilot.com/review/atom.com ; SmartCustomer 3.9 from 857 https://www.smartcustomer.com/reviews/atom.com | Noisy entry pool, you still sift hundreds of entries; older reviews say poor value; sellers call terms "convoluted" https://serpheroes.io/blog/is-atom-legit/ | Yes, very active |
| BrandBucket | Curated brandable name + domain marketplace, lease-to-own, escrow transfer https://brandbucket.com | Marketplace margin | Unknown | n/a | Yes |
| GoDaddy Airo | AI Domain Search + logo + site, bundled with domain purchase; Airo.ai agentic beta launched Nov 2025 with a domain search/registration agent that asks approval before registering https://aboutus.godaddy.net/newsroom/news-releases/press-release-details/2025/GoDaddy-Brings-Agentic-AI-to-Small-Businesses-with-Launch-of-Airo-ai/ | Free with a domain purchase (some add-ons paid) https://www.godaddy.com/resources/news/what-is-godaddy-airo | Tens of millions of GoDaddy customers as the channel | Not exposed as an agent-callable interface (third-party view) https://namefi.io/r/en/blog/airo-vs-namefi | Yes |
| GoDaddy MCP | `check_domain_availability`, `suggest_domains`; read-only; no account needed https://developer.godaddy.com/en/docs/api-users/mcp | Free; "usage limits apply" | Listed in Claude and ChatGPT directories | Read-only, cannot buy | Yes (Feb 2026 launch) https://www.godaddy.com/resources/latam/inteligencia-artificial/godaddy-lleva-la-busqueda-de-dominios-a-la-ia |
| Namecheap | "Beast Mode" bulk search of up to 5,000 terms, domain hacks, prefix/suffix; Visual-brand AI name/logo tools | Free; earns on registration https://www.namecheap.com/domains/bulk-domain-search/ | Large registrar | Bulk UI is not an API; API caps at 50 names per call (third-party) https://newname.ai/blog/best-bulk-domain-search-tools-2026 | Yes |
| Porkbun AI Search | Beta; type a name or an idea; ideas "come from Claude"; runs a "parking lot test" (can you type it after hearing it) and a lowercase-readability test https://porkbun.com/checkout/ai | Free | Unknown | Previously described as "not very innovative" (2023 review) | Yes, beta |
| Instant Domain Search | Registry-zone index rebuilt daily; business-name generator rebuilt as a conversation on 2026-09-01, live-checks every name; ChatGPT plugin 2026-09-29; free MCP with 5 tools incl. USPTO trademark search https://instantdomainsearch.com/changelog https://instantdomainsearch.com/mcp | Free; commissions from registrar partners | Not found | Index is daily, so "available" can be stale (they say so) | Yes, actively shipping |
| ChatGPT / Claude used directly | Free-form brainstorming; GoDaddy and Instant now plug in as tools | Chat subscription | Mass usage | Names converge across models; model cannot know what is registered, so its "available" claims are guesses https://tim-schipper.nl/en/blog/ai-name-generator-same-names https://firefish.com/the-chatbot-gave-you-500-names-now-what-how-to-create-a-brand-name-in-2026/ | Yes |
| inclinedadarsh/gooddomain | Next.js + Vercel AI SDK + Gemini keyword-to-name toy | MIT | 4 stars, 0 forks, created 2024-11-23 https://github.com/inclinedadarsh/gooddomain | n/a | Low activity; effectively a demo |
| seo-domain-genius | LangChain + OpenAI/Llama, availability check | OSS | 2 stars, last update 2025-01-20 https://github.com/LSH9132/seo-domain-genius | n/a | Stale |

## 2. MCP servers and agent-callable services

| Server | What it exposes | Notes |
|---|---|---|
| Instant Domain Search MCP, `https://mcp.instantdomainsearch.com/mcp` | search across extensions, `.com` variations, check up to 50 full domains, USPTO mark search and detail | Free, no key, streamable HTTP. Own daily index, no live registry query. https://instantdomainsearch.com/mcp . A second endpoint `https://mcp.instant.ai/mcp` is also published, with an `instant` Claude Code plugin https://instant.ai/mcp |
| GoDaddy MCP, `https://mcp.godaddy.com` | availability with price, suggestions | Read-only; registration via a link. A separate `gddy` CLI/skill does purchases with your own credentials https://developer.godaddy.com/en/docs/api-users/mcp |
| Namefi MCP, `https://api.namefi.io/mcp-instant` | public availability/DNS; register and manage DNS with OAuth or API key; x402 USDC payments | Crypto/onchain positioning; ICANN-accredited https://namefi.io |
| Cloudflare | Announced 2026-05-01 that agents can create a Cloudflare account, subscribe and register a domain; a `cf` CLI also buys domains (both appear in the owner's X bookmarks) | Source is the owner's saved X posts (Kosha ids 1805, 485) https://x.com/Cloudflare/status/2049545195914498139 . Not independently verified on a Cloudflare page |
| CheckMyBrandName MCP, `https://www.checkmybrandname.com/api/mcp` | Brand-name scoring (see section 3) | Free, no key. Uses Jev for judgment calls https://www.checkmybrandname.com/ |
| Community servers (GitHub) | WHOIS/DNS checkers; e.g. do-community template (29 stars, updated 2026-09-17), bingal/fastdomaincheck (21), domain-finder-mcp (13), InternetNamesMCP (domain + social handles, 2 stars, updated 2026-10-05), namestack-domains (Cloudflare Registrar availability, created 2026-09-16, 0 stars) | Star counts from GitHub search 2026-11-24. All small; none is a standard. |

Porkbun's own API: a free pricing/availability check (`checkDomain`), batches of 25 names, with a rate limit of 10 checks per 10 seconds and a "sustained bulk checking" throttle for accounts checking ~1,800 names in three hours while buying under one per 200 https://porkbun.com/llms.txt . That limit matters directly if Namesmith agents mass-check names there.

## 3. Evaluation tools (the thinner side)

| Tool | What it scores | Detail |
|---|---|---|
| CheckMyBrandName | Distinctiveness, pronunciation/radio test, appeal, fit, timelessness (uses ~6,300 YC startup names for naming-fashion trends), cross-language safety (5 languages), availability on 22 extensions | Rules plus Jev judging; report sentences pre-written so nothing is made up; keeps each checked name for a year https://www.checkmybrandname.com/ |
| Namoly | Domains (4 scored, 16 shown), phonetics, memorability, cross-language | 3 free names/day; no trademark, no handles; "coming soon" for AI features https://namoly.io/ |
| RightName | Perception mapping on 6 dimensions, probabilistic trademark risk, 10+ language checks | Site copy only; depth unverified https://rightname.ai/ |
| autoDNG | 10-dimension score, bulk analyzer of 50 names, trademark proximity against 50+ tech brands | https://autodng.com/ |
| Valuly | Appraisal band from 94,567 recorded sales, screen against 3.78M US trademarks (exact match only) | Publishes its own error: median 2x, and a constant guess of $2,358 scores almost as well (2.01x) https://valuly.ai/methodology |
| Atom appraisal | Appraised value plus "Domain Score" (brandability, memorability, versatility); judged best of 15 appraisal systems by Domain Name Wire, Jun 2026 | https://domainnamewire.com/2026/06/05/and-the-best-automated-domain-name-appraisal-tool-is/ |
| agentutility brand-name-score | Name quality/risk API at $0.005 per call; separate handle/domain/clearance endpoints | https://agentutility.ai/web-probe/brand-name-score/ |
| Yok-Kod Naming Studio | 12 techniques, 10-criterion score, registry check, optional bring-your-own-key AI | https://yok-kod.com/en/guide/naming |

Takeaway: scoring is mostly rules over letters (length, vowel ratio) with an LLM add-on. Nobody publishes a validation of the score against an outcome (names that were later registered by startups, rebranded, or sold). Valuly's own error table is the honest exception, and it shows price prediction is weak.

## 4. What users complain about (synthesised)

- Everything sounds the same. A November 2026 experiment (505 runs, 19 models) found that for several briefs all nine core models proposed one identical name, and the shared favourites were often already taken (e.g. `formcheck` on npm since 2018) https://tim-schipper.nl/en/blog/ai-name-generator-same-names . Spellbrand lists five exhausted B2B naming archetypes, including two-word compounds that "describe instead of distinguish" https://spellbrand.com/blog/b2b-software-naming-crisis .
- The .com is gone. Reviewers repeatedly say the names they liked were registered years ago (Instant's own changelog says the same) https://instantdomainsearch.com/changelog . Reported scale: 166.6M .com out of 401.6M domains at end of Q2 2026 (from a branding agency article, not a registry report) https://firefish.com/the-chatbot-gave-you-500-names-now-what-how-to-create-a-brand-name-in-2026/ .
- Trademark risk is left to the user. Reviewers consistently say no generator gives a legal opinion and several give nothing; the lone strong screen is Atom's paid tier https://www.latechpost.com/ai-business-name-generator/ (via search snippet) and https://domain.yoga/articles/atom-review-and-alternatives .
- Chat models invent availability. Instant's rationale for its ChatGPT plugin and Firefish's article both state this.
- Contests bury the buyer in volume (Atom reviews).
- Privacy. A third-party article raises the fear that registrar-side searches can be front-run; ICANN's 2009 study found no confirmed front running, but this 2026 piece is an editorial, not a primary source https://newname.ai/blog/best-bulk-domain-search-tools-2026 .

Reddit: the live Reddit MCP only works per subreddit through a public archive, and keyword searches in r/Domains and r/startups timed out or returned nothing for the naming queries I tried. I did not find usable Reddit evidence in this track. The owner's local r/Domains dump on the server is the better source for user complaints and is not covered here.

## 5. Where the space is saturated versus open

| Area | State | Evidence |
|---|---|---|
| Keyword-to-name generation, free | Saturated | Namelix, Namecheap, GoDaddy Airo, Porkbun, Instant, Namy, Nomlen, ChatGPT |
| Availability across TLDs | Commodity | Instant MCP, GoDaddy MCP, Namefi, Porkbun API (free) |
| Name-to-logo/site upsell | Saturated | Brandmark, Zarla, Airo |
| Agent-callable registration | Early; read-only mostly | GoDaddy read-only; Namefi/Cloudflare allow registration |
| Distinctiveness (collision with other model outputs, GitHub/npm/app-store/handle reuse) | Open | Only the tim-schipper article measured it; no product does |
| Trademark conflict screening, cheap and phonetic | Partly open | Instant has USPTO search (US only, indexed snapshot); Valuly exact-match only; Atom gates deeper screening at $449+ |
| Social-handle checks | Partly open | Brandsnap (doubtful alive), InternetNamesMCP (2 stars), Atom partial; Namelix and Namoly none |
| Names that are not two-word compounds | Open for quality | Namelix is the main invented-name tool and is criticised as same-DNA; Instant says two-word names are "where the available .coms are" |
| Niche/cultural/non-English naming | Open | Namelix "English leaning"; BrandAuditor tested India-first brief and noted IP India/MCA need separate checks https://www.brandauditor.ai/blog/best-ai-brand-name-generators |
| Evaluation against audience | Open | Atom audience test is paid ($99+ per domain.yoga); nothing cheap |
| Investor-side "which unregistered/expiring names are worth buying" | Not covered by naming tools | Appraisal tools exist; generation-for-resale does not appear in any naming product I found |

## 6. Owner Kosha bookmarks

I ran free pipelines (hybrid search plus one voyage rerank at about $0.0002). Nothing in the library is a dedicated naming or brand guide. Relevant items:

- Kosha 1555, @vanvster, 2026-07-06: a viral claim that Claude built a scraper that spotted a rising term and the .com was resold for $11,000. It is promotional and unverified; treat it as evidence that the "find emerging terms, register the .com" story is circulating, not as a result.
- Kosha 1805, @Cloudflare, 2026-05-01: agents can register domains and get an API token. Kosha 485, @BraydenWilmoth: a `cf` agentic CLI that can buy domains.
- Kosha 2063, @kumailnanji: secured a ".com" via Cursor tokens (anecdotal).
- Kosha 3299, @nutlope: side projects including a free open-source logo generator (id 3827) and domain-adjacent tools; the Domains GPT launcher is Steven Tey, not Nutlope.
- Others returned are generic startup-idea/Reddit-validation posts (@gregisenberg) with no naming content.

## 7. Not found / limits

- Could not confirm Brandsnap (brandsnap.ai) is alive; the fetch returned an unrelated company. There may be a separate brandsnap.com; its pricing page returned not found.
- namefinder.ai and domainsgpt.com failed to fetch.
- No independent traction numbers for Namy, Nomenate, Nomlen, Brandpa, Namefi.
- Namelix traffic figures disagree by source (887K May 2026 from one tracker, 997K Oct 2026 from Semrush, a "-34%" drop from another); all are estimates.
- Several comparison articles are written by competitors (Nomlen, Namemy, Vellem, NewName) and rank themselves; I used them only for descriptive facts that I cross-checked on vendor pages where possible.
- Atom's Trustpilot rating comes from a profile the company pays to run and invites reviews on (stated on the page).
- No Reddit complaint evidence due to tool limits.

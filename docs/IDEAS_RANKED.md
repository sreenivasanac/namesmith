# Ranked problem statements around domains, naming and agents

Merged from the Reddit pain map `[07]`, the founder track `[10]`, the investor track `[08]` and the agent-era web research `[06]` in [`docs/research/`](research/). Ranking weighs: repeated evidence and growth, a visible willingness to pay, whether free data is enough, how crowded it is, and how well it shows agent engineering. Counts are Reddit thread starters per year unless stated, and are keyword counts good to about a third.

| # | Problem statement | Who has it | Evidence | Already served by | Solo fit | Relation to Namesmith |
|---|---|---|---|---|---|---|
| 1 | **Pre-purchase due-diligence memo** for a domain: history, prior use, blocklists, trademark, real age, renewal cost | Founders, expired-domain buyers | 4 starters in 2019 to 62 in 2026; buyers find problems after paying `[07][10]` | Manual checks across 5-6 sites | High | Core of Variant A |
| 2 | **Taken-name acquisition desk**: who owns it, is it for sale, what to offer, how to approach | Founders with budget | 120/142/97 in 2024-26; budgets $1k-50k; brokers $100-180 plus 20% `[07][10]` | Registrar brokers, thin | High; comps data is the weak point | Variant A entry point |
| 3 | **Name pre-flight for founders**: compare 2-5 candidates on cost, collisions, trademark, handles, variants | Founders, small business | 709 naming posts 2024-26; replies carry comps in 8 and trademark checks in 13 `[10]` | Generators (no risk view); clearance tools $5-99; Atom from $449 `[01][06]` | High | Variant A entry point |
| 4 | **Budgeted, approval-gated purchase for agents**: an agent can request a domain, a human approves within scope | People building with coding agents | Agent registrars exist without scope or approval `[06]` | Porkbun MCP, domani.run, Atom | High | The purchase gate plus MCP server |
| 5 | **Keep, sell or drop triage** for small or inherited portfolios | Investors with 10-200 names | "Renewals kill portfolios"; .ai two-year wholesale now $160 `[06][07][08]` | Estibot at $29/month, spreadsheets | Medium; you have no portfolio to test on | Same engine, CSV input |
| 6 | **Front-running canary study**: do registrars register names after you search them | Everyone who searches | 11, 28, 77, 62 starters 2023-26; no data exists `[07]` | Nobody | High as a write-up, no revenue | Showcase piece and launch story |
| 7 | **Domain control audit and monitoring** for a business: who is registrant, what depends on it, when it expires | Small businesses, agencies | 16/34/83/104 starters; recovery services have paying customers `[07][10]` | Registrar dashboards | High; read-only RDAP and DNS | Separate small product on shared providers |
| 8 | **Safe migration copilot**: snapshot DNS, checklist, diff after a registrar move | Small businesses, agencies | 37/57/154/185 starters, fastest-rising share `[07]` | Forum advice | High; mostly deterministic | Free feature of idea 7 |
| 9 | **Dropped and expiring name vetting** at volume | Investors, SEO buyers | About 50,000 dropcatch re-registrations a day (vendor figure) `[06]`; triage noise is the stated pain `[09]` | ExpiredDomains.net (no API, bans bots), SEO tools | Medium; backlink data is paid | Variant A investor triage |
| 10 | **Draft-only outbound to end users** for a name for sale | Investors | Described as the one channel that works `[07][08]` | Manual; cold-email tools | Low on $100; deliverability and spam law | Later module |
| 11 | **Lookalike and phantom-squat watch** with an evidence pack | Startups, agencies | Unit 42 study of LLM-hallucinated domains, 2026 `[06]` | notolens $29-99/month and several others | Medium; crowded | Separate product |
| 12 | **True five-year cost and TLD-risk comparison** | Founders | 133/145/311/244 starters on price shocks `[07]` | Free comparison sites | High but undifferentiated | Component of idea 3 |
| 13 | **Agent identity on domains** (`_agent` records, ANS, AID setup) | Companies exposing agent endpoints | Standards are new; adoption unproven `[06]` | GoDaddy ANS | Easy; demand unproven | Free utility at most |
| 14 | **Seller landers and offer inbox** | Small sellers after Dan.com closed | Community will not pay for landers `[07]` | Afternic, Atom, Efty | Low differentiation | Skip |
| 15 | **Mailbox and domain bundles for AI agents** | Teams running agents that send mail | Early `[06]` | AgentMail-type services | Medium; not naming | Park |

## Not recommended as a lead product

- A name generator or bulk availability checker: free everywhere and mocked on launch `[01][09]`.
- An appraiser that returns one price: distrusted, and tools disagree 10-50x `[08]`.
- A registrar-agnostic portfolio manager: owners will not share API keys `[07]`.
- Drop catching: one solo builder caught 1 name in 10,000 `[09]`.
- Selling "AI search" domain value: the evidence that domain keywords drive LLM citations is weak `[06]`.

## Outside domains

You asked for any business pain an agentic workflow could solve. This research stayed inside domains, naming, web assets and agent-era needs, because that is where the corpus and the search effort went. Ideas 7 and 8 (control audit, migration) and 11 (brand watch) are the ones that reach small businesses generally. A search for pain points in other industries would be a separate piece of research.

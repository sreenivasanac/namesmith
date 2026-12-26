# Track 02: Domain investor tools, data landscape and economics

Researched 2026-11-24. Free tools only (Exa, Kosha free stages, Reddit archive read). "Unverified" means I could not confirm it on the vendor's own page.

## What this means for the design

1. Do not make "buy cheap names, resell them" the core promise. Quoted sell-through for hand-registered or drop names is 0.5-2% a year, and a beginner's AI-generated names sit at the bottom of that range (sources in section 6). A $100 budget funds roughly 7-10 hand registrations a year plus renewals, which will produce under one sale a year on average. The product cannot honestly promise profit.
2. The defensible value is decision support with a human gate: screening, scoring, comparable evidence and "why we would not buy this". Industry commentary says the scarce thing is discernment, not name generation (DN.org, section 6).
3. Appraisal is a crowded, free-to-user market. Atom (free, shows comps and sell-through, now rated best by Domain Name Wire) and GoDaddy GoValue (good at ranking, bad at price) already exist. Build a ranking/scoring layer that shows its evidence, not a price oracle. Domain Name Wire itself says a non-monetary score may be better than a dollar value.
4. The best sales-price data cannot be used in a product. NameBio's terms forbid bots, agents, scraping and redistribution, and its paid API needs written permission and a "large, established business". Use NameBio only manually as a human sanity check, and build on its free keyword and TLD stats files (attribution required), the CC BY 4.0 and PDDL datasets, and the Sedo, DNJournal and Atom public pages.
5. Acquisition feeds are good and mostly free: GoDaddy Auctions Inventory files (open download, JSON/XML/CSV, daily), GoDaddy Auctions API (open to all auction members since Aug 2026), Namecheap Auctions API, Dynadot API, DropCatch.ai API (read-only, token), Gname dropcatch list API. ExpiredDomains.net explicitly bans bots and AI agents and has no API, so exclude it.
6. Selling side is API-friendly: Afternic Portfolio API, Spaceship SellerHub API and MCP, Sedo SOAP API, Porkbun read-only aftermarket search. Commissions run 5-30% (section 4), which materially cuts margin on a $1,500 sale.
7. Human-approves-every-purchase matches what the industry expects. Atom's own agent flow keeps the buyer approving the payment, and NamePros investors raise the risk of unattended bid/listing agents. Make approval a first-class product feature, and log every decision with evidence.
8. Target-user implication: pure investors are a hard, skeptical, tool-saturated market with thin margins. Founders naming a business, or "domain due diligence" (is this ask fair, what are comps), fit an LLM product better and carry no inventory risk. Treat investor tooling as the showcase and founder/buyer side as the likely paid product. This is a judgement, not a finding.
9. Edge for a solo builder: cheap LLM scoring of large candidate lists (Jev at $0.042/M input tokens) plus free bulk feeds plus honest evidence display. Mirage: predicting sale price, beating drop-catchers on contested names, and expecting profit from beginner hand-regs.
10. Budget rule that follows: spend the $100 on a small, instrumented experiment (about 10-30 names) so the product has a real track record of its own to show, not a promise.

---

## 1. Valuation and appraisal tools

Domain Name Wire (DNW) tested 15 automated appraisers in May-June 2026 on recently sold, undisclosed domains. Its criteria: right order of magnitude, not too specific, limited to markets with data, shows its work [https://domainnamewire.com/2026/05/20/appraisal-review/]. The 11 tools named as fully evaluated: Estibot, GoDaddy, Atom, Appraise.net, GoExpired, Dynadot, NameWorth, Saw, Appraise.software, Graen, Humbleworth [same URL].

| Tool | What the evidence says | Access/price |
|---|---|---|
| GoDaddy GoValue | Old model, outdated data, dropped sales comps. Appraised MakeMatter.com (sold $15,000) at $2,615 and PressBridge.com ($5,000) at $4,405; values compress into $2,000-$5,000. But it ranks well: investors sort ExpiredDomains lists by it [https://domainnamewire.com/2026/05/22/godaddys-domain-appraisal/]. GoDaddy is reportedly updating it (hearsay in DNW). | Free web tool. A public appraisal API: unverified. |
| Estibot | Valued MakeMatter at $310 and PressBridge at $110 (new algorithm launched 2026). 5 of 11 of one investor's two-word .com sales appraised under $200, one at $0, though they sold for $2k-$10k. Gave $0 to the junk test name. Does better on one-word high-value names (Dragonfly.com $684k-$773k) [https://domainnamewire.com/2026/05/21/estibot-domain-appraisals/]. | Paid/free tiers, details unverified. |
| Atom appraisal / Domain Insights | DNW's pick: "we like Atom the best". Gives cross-TLD registration counts, root-word sell-through rates, comparables, a separate Domain Score, rounded values, "over $1 million" caps. Appraised MakeMatter $4,499, PressBridge $8,799, junk test name under $1,000 [https://domainnamewire.com/2026/06/05/and-the-best-automated-domain-name-appraisal-tool-is/, https://domainnamewire.com/2026/05/25/atom-domain-appraisals/]. Competitor review (a rival vendor, disclosed) says it undervalues commercial keyword names and runs hot on .ai [https://domainvalueestimator.com/blog/atom-domain-appraisal-review]. | Free. Atom's MCP server exposes `appraise_domain` behind OAuth [https://www.atom.com/llms.txt]; terms for building a product on it: unverified. |
| NameWorth | Shows price vs probability-of-sale curves by buyer type; author thinks numbers are optimistic [https://www.namepros.com/blog/automated-appraisal-tools-look-beyond-the-number.1362584/]. | Free and paid; details unverified. |
| Graen, Domain Dingo, BrandPa | Graen weights registration counts, poor for brandables; Dingo/BrandPa/Atom/NameWorth judged best suited to brandables by one NamePros author [same NamePros URL]. | Unverified |
| HumbleWorth (LLM-era price model) | Self-published backtest on 2,812 closed auctions (15-20 Aug 2026): only 31% of priced names closed within 2x of estimate; 80% of names estimated at $0 (median close $195, 1 in 18 cleared $1,000); top 10% by estimate held a quarter of $1,000+ closes (2.5x lift); simple bid count beat every model (3.4x); marketplace's own estimates 1.9x; "shortest first" 1.1x. It calls itself "a filter, not an appraisal" [https://humbleworth.com/about/accuracy]. Vendor's own numbers, not independent. | Pricing/API: unverified. |
| LLM appraisal (Claude etc.) | One DNW commenter reports using Claude for 14 months on sub-portfolios, notes some results "very high" [comment under https://domainnamewire.com/2026/05/20/appraisal-review/]. Anecdote only. DNW warns that inconsistency across runs is "the worst scenario" with AI systems [same article]. | Own cost |

Accuracy summary: nobody publishes a rigorous accuracy study. The best public numbers are HumbleWorth's (31% within 2x) and DNW's two-domain spot tests. Tool spread can be 13x on one name (Atom ~$3,400, GoDaddy ~$2,100, Estibot $250 for a name that sold $2,999 on Sedo) [domainvalueestimator.com, secondary source]. The Pearl Street Ventures post claims automated tools undervalue brandables 6.5x versus an expert, but it is a seller with a small, self-selected 10-name sample; treat as weak [https://pearlstreetventures.com/blog/godaddy-appraisal-vs-estibot-accuracy].

Design implication: use appraisals as relative rank signals, require comps, and make your own score cheap to calibrate (Jev yes/no probabilities across many names, then check rank order against real outcomes).

## 2. Historical sales data

| Source | What | Price / licence / access |
|---|---|---|
| NameBio | 7.4M sales, $3.5B; updated daily [https://namebio.com/memberships]. | Guests 5 results/search, free account 25, paid up to 2,500; bulk search and CSV export only on Domainer/Business tiers. Launch prices $10/$25/$100 a month (Jan 2019, via DNW; current prices unverified because the page blocks bots) [https://domainsdealer.com/blog/namebio-pricing]. ToS (updated 14 Nov 2026) prohibit bots, agents, scripts, AI browsers and any systematic extraction or redistribution, "including AI tools" [https://namebio.com/tos]. Paid API is for "large, established businesses" and "You MAY NOT use our Paid API for a product or service ... without obtaining written permission" [https://api.namebio.com/docs/]. |
| NameBio free endpoints | Keyword retail stats (100k+ keywords, by position: exact/start/end/middle: count, volume, avg, max, stddev) and TLD stats; CSV download at https://api.namebio.com/retailstats-download. | Free, no auth, 4 req/min, "You may incorporate this data into other products and services, but attribution is required" [https://api.namebio.com/docs/; https://www.namepros.com/articles/namebio-just-released-a-100k-keyword-dataset-and-an-api-to-query-it.1383333/]. This is the one NameBio data you can ship. |
| DNJournal | Reported sales; weekly/bi-weekly columns and annual Top 100 charts back to 2003; since 2026 YTD chart threshold is $100,000 [https://www.dnjournal.com/archive/domainsales-archive.htm, https://www.dnjournal.com/ytd-sales-charts.htm]. | Web pages, no API found; reuse licence unverified. |
| Kaggle `domainnamesales` | ~348k rows of .com sales (date, domain, price, venue), 13 MB TSV | ODC Public Domain Dedication and Licence; update frequency "not specified"; coverage end date and provenance unverified [https://www.kaggle.com/datasets/domainnamesales/domainnamesales]. |
| URLV Domain Aggregate | Aggregated annual/monthly series, top-10 by year, venues/TLDs; TTM Sep 2026: 1,212 qualifying sales, $140.1M | CC BY 4.0, free downloads [https://domainaggregate.com/llms-full.txt]. Aggregates only, no per-sale rows. |
| Small CSVs | canitflip.com/data/domain-sales.csv (DNJournal-derived top sales), 4ai.ai/data/ai-domain-sales.csv | Licence unverified; derived from DNJournal and press posts. |
| Sedo | Publishes sales regularly; DNW notes "only Sedo regularly shares sales data" among venues [https://domainnamewire.com/2025/09/16/the-market-for-ai-com-domain-names/]. | Not checked for bulk access. |
| HuggingFace | I did not find a domain-sales dataset there (not exhaustively searched). | n/a |

Caveat for modelling: reported sales are a biased, partly public sample. DNW and the Identity Digital survey both say many sales are private and valuation relies on incomplete data [https://domainnamewire.com/wp-content/ID-report.pdf].

## 3. Expiring and dropped domain sources

| Source | API / bulk feed? | Notes |
|---|---|---|
| ICANN CZDS (zone files for gTLDs) | Yes: REST API with JWT login, link list, gzip zone download; auth limited to 8 attempts per 5 min per IP [https://raw.githubusercontent.com/icann/czds-api-client-java/master/docs/ICANN_CZDS_api.pdf]. Official Python client exists [https://github.com/icann/czds-api-client-python]. | Free. Each TLD needs registry approval, valid at least 90 days, downloads once per 24h, max 3 per TLD per day [https://newgtlds.icann.org/sites/default/files/faqs-21oct13-en.pdf]. Use is barred for marketing to non-customers and for high-volume automated queries to registries or registrars [https://itp.cdn.icann.org/en/files/registry-agreements/com/com-appx-03a-pdf-27mar20-en.pdf]. Whether .com/.net are served through CZDS or only through Verisign's separate request form: unverified (the Verisign form exists, emailed to tldzone@verisign-grs.com [https://www.verisign.com/assets/zonefile_access_request_form.pdf]). Zone diffs show removed names, but deletion timing needs RDAP/WHOIS checks, and ccTLDs are out of scope. |
| ExpiredDomains.net | No. FAQ: "There is no API"; accounts are closed for any "program/script/tool/bot/crawler/ai-agent" and data mining [https://www.expireddomains.net/faq/]. | Exclude. Humans use it; a product cannot. |
| GoDaddy Auctions | Yes: free Inventory files (ZIP/XML/JSON/CSV, daily; no login) at https://inventory.auctions.godaddy.com [https://www.godaddy.com/resources/news/godaddy-auctions-migrates-from-ftp-on-june-30 (2024); https://www.godaddy.com/resources/news/godaddy-auctions-domain-signals-for-smarter-expired-domain-buying]. Auctions API (bid, buy closeouts) opened to all auction members 13 Aug 2026 [https://domainnamewire.com/2026/08/13/godaddy-auctions-api/]. Requires a Classic Developer Key, not PAT [https://developer.godaddy.com/en/docs/api-users/auctions]. | Best single feed. Lifecycle: expiring auction day 26-36, closeout day 36-41. API terms (updated 7 Jul 2026) explicitly allow AI agents, 60 req/min per endpoint, no resale of access [https://www.godaddy.com/en/legal/agreements/godaddy-api-terms-of-use-agreement]. Winning bids are binding and not reversible. |
| Namecheap Market | Auctions API (list active auctions, bids, place bids, webhooks) [https://www.namecheap.com/support/knowledgebase/article.aspx/10690/15/beginners-guide-to-auctions-api/]. Separate from the main Namecheap API, which needs account thresholds and IP allowlist for production [https://www.namecheap.com/support/api/intro/]. | |
| Dynadot | REST API with auction bids and backorders (`PLACE_AUCTION_BID`, `ADD_BACKORDER_REQUEST`) [https://www.dynadot.com/domain/api]. | Rate limits depend on account tier. |
| DropCatch (.ai, Spain) | Terms allow read-only API with personal access token plus webhooks; scraping prohibited [https://dropcatch.ai/pages/terms-of-service]. Older dropcatch.com lists a public API on its status page [https://techyorker.com/compare/dropcatch-ai-vs-dropcatch/]. | Relationship between the two sites: unverified. |
| SnapNames / NameJet | Downloadable CSV lists exist on the sites (a public scraper uses Puppeteer on the download pages) [https://gist.github.com/crock/cad9d098482d97b54a154bddd244bc93]; no official API found. | Scraping terms unverified; treat as manual-only. |
| Gname | Documented signed REST API `/api/dropcatch/list` with filters (length, TF, DA, deletion date) [https://www.gname.com/us/domain/api/dropcatch/list]. | |
| Spaceship | Public API for domains and SellerHub [https://docs.spaceship.dev/]. Drop-auction feed: not found. | |
| Aggregators | CatchDoms aggregates ~26 platforms; API needs Pro, EUR 468/year, internal-use only below the top tier; a free MCP endpoint with top 50 results exists [https://catchdoms.com/docs, https://catchdoms.com/api/terms, https://github.com/Sambel/expired-domains-skill/blob/main/README.md]. | Out of budget for the product, but a useful free MCP for prototyping. |

Design implication: a free, legal acquisition pipeline = GoDaddy inventory files + (optionally) Namecheap/Dynadot/DropCatch APIs + CZDS diffs for fresh registrations. Contested drop names are won by specialised catchers; HumbleWorth's record shows most auction names close cheap (median $288 for expiry auctions, $59 for dropped) [https://humbleworth.com/about/accuracy].

## 4. Selling venues and landers

Commission as published (check live before use):

| Venue | Commission | Listing API |
|---|---|---|
| Afternic (GoDaddy) | Since 13 Jan 2026: 30% default (25% +5% Boost); 20% with GoDaddy Aftermarket nameservers; opt-out of Boost: 25%/15%; $15 minimum; custom checkout link 5% [https://www.afternic.com/legal/agreements/pricing-and-fees] | Yes: Aftermarket Portfolio API (list, price, hide, status) [https://api.afternic.com/docs/portfolio-api/] |
| Sedo | 10-20%; 10% fixed price on Sedo-parked domain, 15% marketplace, 20% SedoMLS network; transfer-only service 3% [https://sedo.com/us/sell-domains/it-pays-to-sell-at-sedo/, https://dndetector.com/compare/marketplace-fees-compared.html] | Yes, SOAP API (list for sale, parking stats, search) [https://api.sedo.com/apidocs/v1/ServiceProvider/] |
| Atom | Standard 7.5%, Plus 15%, Premium 30% down to 15% by price, AtomPay from 2%; $100 minimum retail sale (page updated 24 Nov 2026) [https://www.atom.com/help/article/atom-com-marketplace-commission-structure] | MCP with OAuth for search, appraisal, trademark screening, purchase [https://www.atom.com/llms.txt]; seller-listing API: unverified |
| Spaceship SellerHub | Rose from 5% to 10% on 11 Feb 2026; checkout links 5% [https://domainnamewire.com/2026/02/11/spaceship-increasing-sellerhub-commission-to-10/] | Yes: SellerHub list endpoint and MCP marketplace tools [https://docs.spaceship.dev/, https://www.spaceship.com/knowledgebase/spaceship-mcp/]. Create-listing endpoint: unverified. |
| Efty | 5% own sales page, 12.5% marketplace, plus $15-99/month subscription (third-party comparison, vendor page not checked) [https://odudo.com/comparison] | Unverified |
| Dan.com | Closed 27 Jun 2025; sellers moved to Afternic [https://siteappraiser.com/blog/afternic-vs-sedo-vs-dan/] (secondary source) | n/a |
| Porkbun | Read-only aftermarket search across Afternic, Sedo, Atom, NameBright, DAX [https://porkbun.com/llms/aftermarket] | Search only |

On a $10,000 sale the take ranges from $750 to $3,000 (DN Detector comparison, checked 27 Sep 2026) [https://dndetector.com/compare/marketplace-fees-compared.html]. Fixed Buy-It-Now prices sell most often (Sedo's own advice; investors report BIN portfolios near 1%/yr) [https://dn.org/portfolio-benchmarking-what-good-sell-through-looks-like-today/].

## 5. Portfolio tools

Real products exist (Spaceship/GoDaddy dashboards, Estibot bulk appraisal for outlier hunting, NameBio bulk search for checking sales history of candidate lists). Two worth noting: DomainKits plugins for Claude (discover/evaluate/act on new, expired and deleted names, aftermarket prices) [https://github.com/ABTdomain/domainkits-plugins/blob/main/README.md], and generic open MCP servers for portfolio tracking (expiry and SSL alerts) [https://glama.ai/mcp/servers/hasna/domains/tree]. Star counts and maintenance status not verified. Portfolio management is a commodity feature; do not build it as the headline.

## 6. Economics, honestly

Sell-through (share of portfolio sold per year):
- 1-3% a year quoted for large holders with no outbound selling (Allemann, 2014); below 2%, names can take decades (2022) [https://unique.domains/courses/buy-names-that-sell/renewal-is-the-real-price] (secondary source citing DNW).
- 2025-26 views: most mid-tier brandable/keyword portfolios struggle to clear 1%; 0.5% "respectable" for many; hand-reg brandable portfolios may aim 2-3% at lower prices; benchmarks are informal [https://dn.org/portfolio-benchmarking-what-good-sell-through-looks-like-today/]. Investors on NamePros say 1-2% for quality domains at realistic prices [https://www.namepros.com/threads/holding-costs-the-silent-portfolio-killer.1376460/].
- Data points: 2,300-name portfolio, 27 sales, $66,586 after commission (1.17%), costs $38,931 [https://www.namepros.com/threads/my-2024-sales-profit.1344521/page-2]. Another investor: $165K spent from 2022, 126 sales ~$265k gross by Oct 2026, spent more than earned in each of the first three years [https://www.namepros.com/threads/sharing-my-sales-from-2025-and-2026-so-far.1403013/]. Both are survivors who share; the many who quit do not post.
- Identity Digital survey (100+ investors, late 2025): median portfolio ~100 domains; 82% sell fewer than 50 a year [https://www.dnjournal.com/archive/lowdown/2026/posts/0617.htm].

Cost side:
- .com renewal ~$10-13/yr; .ai ~$70; one analysis: 100 .com names cost $1,000/yr, needing $1,000 of sales at 1% sell-through or $500 per sale at 2% [https://www.namepros.com/threads/holding-costs-the-silent-portfolio-killer.1376460/]. Parking income is gone: Google removed advertisers from parking pages (reported by DNW 23 Sep 2025, as cited by unique.domains).
- My own arithmetic from the figures above: 100 hand-regs at $10 held 3 years cost about $3,000 plus any fees; with a 1.5% yearly sell-through (about 4 sales in 3 years) at $1,500 and a 20% commission, revenue is about $4,800, so roughly break-even to modest profit only if the names are good. At 0.5% (1.5 sales) it is a clear loss. A hand-reg guide says similar: three sales at ~$1,500 net of a 30% cut to break even on 100 names over 3 years, and "the large majority of hand-registered names never sell" [https://dominantbrand.com/guides/hand-registering-brandable-domains/] (seller-side guide, unverified claims).
- Typical sale prices: DNW treats $3,000-$15,000 as the two-word brandable sweet spot, but those are the sellers' asking prices for good names; auction wholesale medians are $59-$288 (HumbleWorth sample). The median 12-month .com sale tracked by one site is $861 (secondary source, unique.domains).

Beginners and AI names:
- A drop/hand-reg investor: "If you're a newbie, I would not recommend [hand-regging]. Easiest way to lose large amounts of money fast, because learning the value of domains is a difficult, multi-year ... journey." His 2024 profit came from AI-keyword .com hand-regs timed right after ChatGPT; without those he might have broken even [https://www.namepros.com/threads/my-2024-sales-some-market-perception-thoughts.1337158/].
- DN.org (2026): AI naming flooded the market with interchangeable names; buyers are less attached to any single name; availability checks mean little; "differentiation became the scarce resource" [https://dn.org/ai-generated-naming-opportunity-noise-and-differentiation/] (opinion piece, no named author).
- DNW (2023, 2026): AI helps find hand-reg candidates and "most of my hand registrations never work out" [https://domainnamewire.com/2023/04/13/using-ai-to-find-domains-to-hand-register/, https://domainnamewire.com/2026/01/05/2025-in-review-ais-impact-on-domains/]. Biggest barrier to AI domain search at the registrar is latency.
- One working example: a seller with 15+ years of sales history runs ~15 AI scripts keyed on his own 2,000 past sales, spends ~20 min a day, bought 1,800 names in 3 months and had not yet sold any (podcast, Sep 2025) [https://exa.ai/library/podcast/2vpbbg4fh9y/episode/vqqm18zr37c]. The edge there is his proprietary sales history, not the model.
- Hype warning from the owner's Kosha saved posts: an X post claims Claude found a $12 domain that sold for $11,000 in 17 days [https://x.com/vanvster/status/2073864788271395325]. It is an unverifiable viral story; do not use it as evidence.

## 7. Existing "AI agent for domain investing" products

- GoDaddy Auctions AI Domain Assistant: in-page agent for discovery, idea generation, watch lists, purchase journey; stateless agent behind an SSE API; prompt-security notes; plans to "automate some flows" [https://www.godaddy.com/resources/news/godaddy-auctions-building-the-acquisition-agent]. No outcome data published.
- Atom: MCP server and agent payments (USDC on Base, Stripe MPP). Agent finds names, shows terms, the buyer approves, payment is authorised then captured after registration; "Agents MUST confirm price and domain with their human user" [https://www.atom.com/blog/ai-agents-can-now-buy-domains-on-atom/, https://www.atom.com/llms.txt]. Atom has a ChatGPT-based advisor for pros/cons and pricing [NamePros article above].
- domani.run: agent-native domain platform (search, buy, backorder, broker taken names, escrow marketplace) with per-token spend caps and `max_price` guards [https://domani.run/llms.txt]. Its own docs admit many brokered owners are unreachable. Maturity and customers: unverified.
- Cloudflare: since 1 May 2026 agents can be customers and register domains (from the owner's Kosha bookmarks) [https://x.com/Cloudflare/status/2049545195914498139]. Spaceship, Porkbun and Namecheap all expose APIs/MCP.
- Unstoppable Domains' UnstoppableBot ("vibe regging") custom GPT and AI Marketing Plan name generator (2023) [https://www.namepros.com/blog/automated-appraisal-tools-look-beyond-the-number.1362584/, https://domainnamewire.com/2023/04/13/using-ai-to-find-domains-to-hand-register/].
- Investor community stance: NamePros thread (Feb 2026) asks if anyone lets agents buy, bid or reprice unattended; the author lists overbidding, accidental listings and unwanted posts as risks. Replies not read [https://www.namepros.com/blog/how-far-should-domain-investors-trust-ai-agents.1377017/].
- DomainerIQ (shared AI-generated drop lists, funds token costs) from the podcast above, and DomainKits plugins (section 5). No independent performance data for any of these. I found no case study of an autonomous domain-investing agent with disclosed profit and loss.

## 8. Where a solo builder has an edge, and where it is a mirage

Real edge:
1. Cheap, calibrated triage at scale. Jev at $0.042/M input tokens can screen hundreds of thousands of GoDaddy inventory names for brandability, pronounceability, trademark/conflict flags and category, which human investors do by eye. HumbleWorth shows even a crude model concentrates value (2.5x lift); a rubric score plus keyword sell-through from NameBio's free CSV could do similar. Edge is cost and speed, not new information.
2. Evidence-first output: comps, root-word sell-through, cross-TLD registration counts, live business use of the name. Only Atom does this well; GoDaddy and Estibot do not. A multi-source "why/why not" report with citations differentiates, and it is the thing DNW says is missing.
3. Founder-side naming and due diligence (is this ask fair, what comps exist, does it clash with a company or trademark, what will renewals cost). Inventory risk is zero and buyers are not investors. Hypothesis, not validated here; the owner's own r/Domains dump can test demand.
4. Human-in-the-loop acquisition with auditable approvals and hard spend caps, using the open GoDaddy and Namecheap APIs. Fits the showcase and matches industry caution.
5. Landers and listing automation via Afternic/Spaceship/Sedo APIs, with BIN pricing from comps, since priced, distributed listings sell more.

Mirage:
1. Price prediction. Even funded vendors reach 31% within 2x; two-word brandable value depends on seller pricing, not only the name.
2. Winning drop auctions. Contested names go to catchers with registrar-level speed; bid count beats models, and by then the crowd has priced it in.
3. NameBio-backed product. ToS and API rules bar it unless NameBio gives written permission, so any product built on its per-sale data is a legal risk.
4. Profit from AI-generated hand-regs by a beginner with $100. Market is flooded with the same patterns; the one visible success uses private sales history and years of experience; and expected value at 0.5-1.5% is near break-even before time cost.
5. ExpiredDomains.net data (banned) and parking income (gone).
6. "Sell-through is 1-2%" implies real feedback takes years. A 2-3 month build cannot generate its own sales proof; plan the showcase around backtests on historical sales and a small live paper-trading log.

## 9. Gaps and unverified items

- Current NameBio prices (page blocks bots); GoDaddy appraisal API availability; Atom's terms for programmatic appraisal and seller-listing API; Efty/Atom commission on vendor pages (third-party only for Efty); HumbleWorth pricing and API; whether .com/.net zone access is via CZDS now; SnapNames/NameJet scraping terms; DropCatch.com versus DropCatch.ai status; Sedo bulk sales data; HuggingFace domain datasets.
- Reddit live search returned almost nothing (archive mode only, one 2019 post), and I did not run the owner's local r/Domains database. Kosha free search found only generic domain-adjacent bookmarks (Cloudflare agent signup, the viral $12 story), nothing domain-investing specific beyond that.
- Several figures come from secondary or vendor-interested sources, flagged inline. No source gives a measured share of hand-registered names that ever sell; the "majority never sell" claim is practitioner consensus, not data.

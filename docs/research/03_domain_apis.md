# Track 03: APIs and data services for Namesmith

Research date: 2026-11-24. Free tools only (Exa, GitHub MCP, Kosha free stages, Reddit MCP). No sign-ups, nothing paid. "Unverified" means I could not confirm it on a vendor page in this session.

## What this means for the design

1. Availability at volume needs no paid API. Use registry RDAP (Verisign for .com/.net) as the first-pass filter: a 404 means "no registration object", which is not proof you can register it (reserved, premium and eligibility rules still apply) (https://rdaplookup.org/guides/how-to-query-an-rdap-server-with-curl/). Verisign's terms forbid "high volume, automated" queries beyond what is needed to register names (https://www.verisign.com/legal-center/rdap-terms/), so throttle to a few per second and cache.
2. The final "can I actually buy it, and at what price" check must come from the registrar you will buy from. Porkbun, Cloudflare, Name.com, Spaceship, Dynadot all have free availability endpoints with bulk sizes of 20-50 names and return price. So: RDAP pre-filter, then registrar check as the source of truth immediately before purchase.
3. Porkbun is the best fit for the buy step. Any account can register via API, including its first registration, with `dryRun`, an `Idempotency-Key`, a per-order cap of $100 and prepaid credit (https://porkbun.com/llms.txt). That maps directly onto "human approves every purchase, budget under $100". Premium names are website-only, so the agent must treat premium as "hand off to human".
4. Cloudflare Registrar now has a beta API (search, check, register) with a documented 500-domain account cap. Renewals, transfers and premium names are not supported yet (https://developers.cloudflare.com/registrar/registrar-api/). Good second registrar and the best DNS home; not a primary buy path yet.
5. The big registrars are gated. GoDaddy's Availability API needs 50+ domains in the account; Namecheap production API needs 20 domains, or $50 balance, or $50 spent in 2 years, plus a static IPv4 allowlist. Do not design around GoDaddy availability. Namecheap is fine once you top up $50.
6. Sales-comps data is the weakest link for a product. NameBio's paid API is for large established businesses, and its terms bar using it "for a product or service, whether free or paid" without written permission (https://api.namebio.com/docs/). Only the free RetailStats and TLDStats endpoints (4 requests/min, attribution required) are usable. GoValue is $99+/month; Estibot API needs top-tier plans. The valuation agent must lean on an LLM/Jev rubric plus free keyword stats, and say so honestly.
7. Trademark has no official name-search API in the US. TSDR looks up known serial numbers only; bulk XML sits behind a USPTO.gov login (https://signa.so/blog/uspto-trademark-api-guide, a vendor blog, dated 2026-10-14). EUIPO has a free API-portal product. Treat trademark as a screening signal and always disclaim it as not legal advice.
8. Expiring and dropped names are accessible mainly through registrar/aftermarket feeds (GoDaddy auction inventory files and API, Dynadot, DropCatch, Porkbun closeouts), not through a neutral source. ICANN zone files (CZDS) give daily new-gTLD zone data for free but request approval is per TLD by each registry.
9. The only things that cost real money to start are DataForSEO ($50 minimum top-up, keyword volume at $0.06 per 1,000 keywords) and, for backlink data, nothing cheap beyond DataForSEO. Defer both until the free stack shows the need.
10. Prototype stack cost is about $0 a month fixed, plus domain purchases (budget under $100) and LLM calls. Optional $50 one-time DataForSEO deposit.

---

## 1. Availability checking at volume

### Accuracy ladder (cheapest first)

| Method | What it tells you | Accuracy caveat | Source |
|---|---|---|---|
| DNS (NS/SOA) lookup | Whether the name is delegated | Registered-but-undelegated names look free. One RDAP test against Namecheap on 150 names: RDAP 150/150, DNS 134/150 (vendor self-test, treat as indicative) | https://namedry.com/check |
| RDAP 404 | Registry has no object for the name | Not proof it is registrable: reservations, eligibility, premium policy still apply | https://rdaplookup.org/guides/how-to-query-an-rdap-server-with-curl/ |
| Registrar check API | Registrable now, with price and premium flag | Source of truth; rate-limited per account | see section 2 |
| Registry EPP check | Authoritative | Only available to accredited registrars | not researched |

### Per service

| Service | What it does | Auth | Price | Limits / restrictions | Verdict (solo dev) |
|---|---|---|---|---|---|
| Verisign RDAP (`https://rdap.verisign.com/com/v1/domain/{name}`) | Registry record for .com, .net, .name, .cc | None | Free | Terms prohibit high-volume automated querying beyond registration needs and allow restricting access (https://www.verisign.com/legal-center/rdap-terms/). An open-source checker budgets about 10 req/s for Verisign, 1 req/s for Google Registry (.dev/.app) and 2 req/s default; 429s need backoff (https://github.com/jedarden/domain-check/blob/main/docs/plan/plan.md). Those figures are one project's choices, not published limits | Use. First-pass filter, cache results, keep to a few req/s |
| IANA RDAP bootstrap / rdap.org | Finds the right registry RDAP server per TLD | None | Free | Bootstrap file is `dns.json` at IANA; cache it (https://rdaplookup.org/guides/how-to-query-an-rdap-server-with-curl/). rdap.org as a redirect proxy: its rate limits not verified | Use the IANA bootstrap directly; skip the proxy for volume |
| WHOIS (port 43) | Legacy text record | None | Free | Registries are moving to RDAP; parsing varies by TLD. Not researched further | Fallback only for TLDs without RDAP |
| Fastly Domain Research API (the successor to Domainr's own docs) | Suggest plus Status (Precise = registry level; Estimated = DNS and aftermarket) | Fastly API token; superuser must enable product | 10,000 free requests/month per endpoint type, then $0.001 (Precise) / $0.0005 (Estimated) per request, per a competitor's comparison page (https://dotsweep.com/vs/fastly); Fastly's own page confirms per-request billing but lists no prices (https://docs.fastly.com/products/domain-research-api) | One domain per request; 30 s timeout returns best-effort `unknown`/`undelegated` (Fastly docs) | Optional later; needs a Fastly account (signup), so not in the free prototype. Whether the old Domainr RapidAPI listing is still live: unverified |
| WhoisXML Domain Availability API | `AVAILABLE`/`UNAVAILABLE`/`UNDETERMINED` | API key | 100 free credits, then paid; 1 credit per lookup (https://dotsweep.com/vs/whoisxml, https://mcp.whoisxmlapi.com/tools). Pricing page content did not load, so paid rates are unverified | Official MCP server exists; DNS_ONLY (fast) vs DNS_AND_WHOIS (slower, more accurate) modes | Skip; RDAP plus registrar covers it for free |
| WhoAPI, WhoisJSON | Whois/availability APIs | key | Not researched in this session | Unverified | Skip |
| instantdomainsearch.com | Consumer search UI | n/a | n/a | I found no public API page; unverified | Do not plan on it |
| Free keyless checkers (e.g. dotsweep.com, 120 req/min, batch of 10) | Hosted RDAP wrappers | none | Free | Third-party, uptime and terms unknown (https://dotsweep.com/vs/fastly) | Not for production; fine for cross-checking |
| ICANN CZDS | Daily zone files for participating gTLDs; REST API with token auth | CZDS account; per-TLD approval by each registry | Free | Approval is per TLD, access at least 90 days, one download per 24 h per TLD, no mandated response time (https://newgtlds.icann.org/sites/default/files/faqs-21oct13-en.pdf); REST API doc: https://raw.githubusercontent.com/icann/czds-api-client-java/master/docs/ICANN_CZDS_api.pdf. Whether .com/.net are on CZDS: unverified (I believe Verisign runs a separate program; not confirmed) | Useful for new-gTLD "newly registered" and "just dropped" diffs; needs an account and waiting; plan it as a stretch item |

### Premium-price detection

- Name.com `checkAvailability` (up to 50 names) returns `purchaseType`, `purchasePrice`, `premium`, `purchasable` (https://docs.name.com/api/v1/reference/domains/check-availability).
- Spaceship availability returns `premiumPricing` with register/transfer/renew/restore prices (https://docs.spaceship.dev/).
- Porkbun `checkDomain` returns price and, for names registered to someone else, an `aftermarketSearch` hint; premium registration is website-only (https://porkbun.com/llms.txt).
- Cloudflare check returns `tier: premium`, and registration of premium names is not supported by the API (https://developers.cloudflare.com/api/resources/registrar/subresources/registrations/methods/create/).
- Namecheap and GoDaddy premium flags: present in their check responses to my knowledge, but not verified here.

---

## 2. Registrar APIs

| Registrar | Register via API | Auth | Availability check | Rate limits | Account gate | Sandbox | Verdict |
|---|---|---|---|---|---|---|---|
| Porkbun | Yes, including a first registration. Single order capped at $100; premium website-only; pays from prepaid credit, or USDC via x402 | API key and secret (body or headers) | `POST /domain/checkDomain/{d}`; bulk up to 25 names per call | 10 single checks per 10 s; bulk 200 names per 60 s; sustained scanning (about 1,800 checks in 3 h with fewer than 1 registration per 200 checks) throttles to 50 names per 5 min for 24 h; 429 with `Retry-After` | Each domain must be opted in for API (or "Opt in all"). No spend threshold found | No sandbox found; instead `dryRun: true` on create/renew/transfer returns `wouldSucceed`, cost, balance without charging | Primary. Sources: https://porkbun.com/llms.txt, https://porkbun.com/api/json/v3/documentation/interactive, https://kb.porkbun.com/article/307-getting-started-porkbun-api |
| Cloudflare Registrar | Yes, beta: search, check (20 names per call), register | Bearer API token with Registrar write | `POST .../registrar/domain-check` | Not published in pages I read | Billing profile, default registrant contact, accepted agreement; up to 500 domains per account; excludes extensions such as .sh, .cc, .lol and some others; renewals, transfers, contact updates not yet via API; premium unsupported | None found | Secondary buy path and DNS. Sources: https://developers.cloudflare.com/registrar/registrar-api/, https://developers.cloudflare.com/api/resources/registrar/subresources/registrations/methods/create/, changelog dated 2026-04-15 https://developers.cloudflare.com/changelog/post/2026-04-15-registrar-api-beta/ |
| Namecheap | Yes (needs full contact set per call) | ApiUser, ApiKey, UserName, ClientIp in query string | `domains.check` (bulk) | 50/min, 700/hour, 8,000/day per key | Production needs one of: 20+ domains, $50+ balance, or $50+ spent in the last 2 years; static IPv4 allowlist; payments only from account balance | Yes, separate sandbox account, no thresholds; sandbox availability does not mirror real registrations | Good once $50 is in the balance. Sources: https://www.namecheap.com/support/knowledgebase/article.aspx/9739/63/api-faq/, https://www.namecheap.com/support/api/intro/ |
| Dynadot | Yes (one domain per register call) | API key; REST v2 also signs requests with HMAC-SHA256 | `search`; normal accounts 1 name per command, bulk accounts up to 100 | Normal 60/min, bulk 600/min, super-bulk 6,000/min by spend level | No minimum spend to get a key per a 2013 staff reply (stale); auction endpoints need Dynadot to grant access (403 otherwise, per an MCP README) | Yes, sandbox keys; only commands tagged "Support API Sandbox" work there | Viable. Legacy API3 marked for retirement, REST v2 labelled beta. Sources: https://www.dynadot.com/domain/api-document (via https://context7.com/websites/dynadot_domain_api-document/llms.txt), https://www.dynadot.com/help/question/find-API-settings, https://www.dynadot.com/ja/domain/api-commands, https://github.com/Eyalm321/dynadot-mcp |
| Name.com | Yes, CORE v1 (June 2025) | Username plus token | `checkAvailability`, up to 50 names | 20 req/s and 3,000/hour account-wide; extra per-account-per-domain limit on registration for some registries (added 2026-07-06) | None found | Yes, `api.dev.name.com`, `-test` username, preloaded credit; sandbox availability data differs from production | Viable and well documented. Sources: https://docs.name.com/api/v1/overview, https://docs.name.com/api/v1/changelog |
| Spaceship | Yes (async, 202 plus operation id) | API key and secret headers, scoped permissions | Bulk up to 20 names; 30 checks per user per 30 s; single check 5 per domain per 300 s | See left | None found | None found | Viable, Namecheap-owned. Source: https://docs.spaceship.dev/. Has its own MCP: https://www.spaceship.com/knowledgebase/spaceship-mcp/ |
| GoDaddy | Yes | `sso-key` header; Auctions API does not accept personal access tokens | Availability API limited to accounts with 50+ domains; 60 requests/min per endpoint | DNS/Management APIs: 1+ domain, or Discount Domain Club Pro, or eligible purchase of $20+ per month (per a GoDaddy support email posted 2026-04-03; the official terms page says 1+ domain or DDC Pro) | See left | OTE (test) environment unaffected | Avoid for availability. Sources: https://classic-developer.godaddy.com/getstarted, https://community.letsencrypt.org/t/godaddy-api-access-policy-update/246372/1 |
| OpenSRS (Tucows reseller) | Yes | Reseller username plus key; production needs IP allowlist | `name_suggest` (lookup, suggestions, premium/aftermarket results) and `lookup` | Not found | $95 one-time activation fee converted to credits; prepay required; 4% fee on card top-ups | Yes, Horizon test environment with simulated funds | Overkill for a solo prototype. Sources: https://opensrs.com/payment-terms, https://domains.opensrs.guide/docs/overview, https://domains.opensrs.guide/docs/name_suggest |
| NameSilo, Gandi | Gandi has a v5 API and a sandbox (.com/.net/.org/.fr only, no transfers) (https://api.sandbox.gandi.net/docs/sandbox/). NameSilo: my search for it failed on a rate limit, so everything about NameSilo is unverified | | | | | | Skip both for now |

Notes for the design:

- Registrar rate limits are anti-scanning limits. Porkbun explicitly throttles accounts that check about 1,800 names in 3 hours while registering almost nothing (https://porkbun.com/llms.txt). So "check thousands of generated names at the registrar" is the wrong shape; filter with RDAP first and send only shortlisted names to a registrar.
- Name candidates for the user's real purchase should be re-checked at the registrar within seconds of approval. Cloudflare's own docs say search results are cached and not the source of truth (https://developers.cloudflare.com/registrar/registrar-api/).
- Cloudflare's claims in older third-party tools ("Enterprise only" for registration) are out of date. One MCP README still says so (https://github.com/oso95/domain-suite-mcp/blob/main/README.md) while Cloudflare's docs show a registration endpoint in beta.

---

## 3. Aftermarket

| Venue | What the API gives | Access | Verdict |
|---|---|---|---|
| GoDaddy Auctions API | Check listing availability, place bids, instant purchase of closeouts (Buy Now), payment profiles, preview pricing. Expiring auction day 26-36, closeout day 36-41 after expiry | Classic developer key (`sso-key`); PATs not supported; whether the 50-domain Availability gate applies to this API: unverified | Strongest expiring-domain source if the account qualifies. https://developer.godaddy.com/en/docs/api-users/auctions |
| GoDaddy Auctions inventory files | Downloadable ZIP/XML/JSON of live expired auctions and closeouts (same page) | Account-level access conditions unverified | Candidate bulk feed; verify access before designing around it |
| Afternic Portfolio API | Seller side only: add/update/remove listings, bulk jobs, sales tracking | API key, 150 req/min | Use only for the "list for resale" step. https://api.afternic.com/docs/portfolio-api/ . A buyer-side search API: not found |
| Sedo | SOAP API: list domains for sale, check if a name is for sale, search the Sedo database, parking stats. Public text feeds: top domains, recent sales, auctions (US English list at `sedo.com/txt/...`) | Partner/API access details unverified | Free feeds are usable for market signals; SOAP is dated. https://api.sedo.com/apidocs/v1/ServiceProvider/ , https://sedo.com/member/partner/integration.php?language=us |
| Dynadot marketplace | Via the same API: open and closed auctions, backorders, expired closeouts (list and buy), marketplace listings with Buy-It-Now, set-for-sale, Afternic/Sedo confirmations | Auction endpoints need granted access (403 otherwise per MCP README) | Good if the owner already registers with Dynadot. https://www.dynadot.com/ja/domain/api-commands |
| Atom | Semantic search over 1M+ marketplace domains, domain details, hold/confirm order/get auth code (partnership APIs); also trademark search and appraisal APIs; daily CSV feed | Partner key (`api_token` plus `user_id`); partner program, pricing and eligibility not stated | Interesting for "under-priced listings" and for LLM-ranked search. https://apidocs.atom.com/guides/partnership_apis , https://www.atom.com/connect |
| DropCatch | Unofficial client shows auctions, bids, backorders, history; official access terms not verified | OAuth client credentials | Unverified; check before use. https://github.com/develanet/dropcatch |
| Porkbun | `/aftermarket/search` for registered names that are for sale, and `/closeout/buy` for expired-domain closeouts | Same API key | Good: one account covers buy, closeouts and aftermarket hint. https://porkbun.com/llms.txt, https://porkbun.com/mcp |
| Namecheap Market | No public API found | n/a | Not usable |

---

## 4. Sales history and appraisal

| Service | What it does | Price / access | Verdict |
|---|---|---|---|
| NameBio free endpoints (`retailstats`, `tldstats`) | Keyword placement stats (sales count, volume, average, max, stddev) from retail sales of $100+; TLD stats by period. Also downloadable CSV of 100k+ keywords | Free, no auth, 4 requests/min, attribution required; may be incorporated into products. https://api.namebio.com/docs/ ; dataset announcement https://www.namepros.com/articles/namebio-just-released-a-100k-keyword-dataset-and-an-api-to-query-it.1383333/ | Use: download the CSV once and query locally |
| NameBio paid API (comps, checkdomain, dailysales, topsales, keywordstats) | Sale records and comps, 1-500 credits per call | Business members only, "large, established businesses"; may not be used for a product or service without written permission; 30 req/min | Not available to this project. Business plan includes 50,000 credits/month per a third-party page (https://www.linknovate.com/web/api-documentation-45660674/); NameBio's membership price not captured |
| Estibot API | Appraisal with about 100 data points, drop lists, zone diff | Advanced/Expert plans only. Plan prices I saw ($29.95 and $99.95) are from a 2018 forum post and are stale (https://www.namepros.com/threads/estibot-new-version-now-live.1069044/) | Skip; current price unverified. https://www.estibot.com/api-info |
| GoValue API (GoDaddy) | Estimated value, list price, wholesale value, sales probability | Annual subscription from $99 per month; 5,000+ estimates per day on enterprise plan | Too costly for the prototype. https://www.godaddy.com/resources/news/godaddy-launches-govalue-api-subscription-service , https://www.godaddy.com/en/help/make-a-call-to-the-govalue-api-41963 |
| Appraise.net | Credit-based appraisal API | 1-3 credits per domain; credit price not stated on the page I read | Not evaluated further. https://www.appraise.net/api/docs |
| DomainIQ | Whois API sister of Estibot | Not researched | Unverified |

Design consequence: a "valuation" agent cannot rely on licensed comps. Use NameBio keyword/TLD stats, length and TLD priors, and a rubric score (an LLM or Jev). Always present it as an estimate with its inputs.

---

## 5. Trademark

| Source | Access | What you can do | Verdict |
|---|---|---|---|
| USPTO TSDR API | USPTO.gov account plus API key (`USPTO-API-KEY` header); 60 req/min, 4/min for PDF/ZIP | Status and documents for a known serial/registration number; no search by name | Use only after you have a number. https://signa.so/blog/uspto-trademark-api-guide |
| USPTO bulk data (Open Data Portal) | Sign-in with MFA required since 2026-06-18; API key | Daily trademark XML files (applications, assignments, TTAB) | Possible to load into a local DB; engineering heavy. Same source. Official ODP: https://data.uspto.gov/ |
| USPTO tmsearch | Browser | Name search, Excel export up to 500 rows; terms discourage heavy automated access; no documented API | Do not scrape. Same source |
| EUIPO Trademark search API | API-portal account; default plan with rate limits | Search and retrieve EU trade marks | Worth testing; signup required, not done. https://dev.euipo.europa.eu/product/trademark-search_110 |
| WIPO Global Brand Database | Web only | 70+ offices | No formal API per a vendor guide (https://signa.so/blog/trademark-apis-compared). Check WIPO's own catalogue before relying on that: https://apicatalog.wipo.int/en/ |
| Atom trademark search API | Partner key | Real-time USPTO data, filters | Partner terms unknown. https://www.atom.com/connect |
| Signa (vendor) | Usage-based, beta; 7 offices | Exact/fuzzy/phonetic across USPTO, EUIPO, WIPO and others | Vendor claims; pricing not captured. https://signa.so/solutions/search |
| Markify | Paid | Similarity search over 240 databases | Vendor claim, no API terms checked. https://www.markify.com/ |
| Corsearch, CompuMark | Enterprise, $10K+/year per a vendor blog | Full clearance | Out of scope |

Note: the Signa pages are vendor marketing, and the comparison guide was written by that vendor.

---

## 6. Social handle availability

- Quality is a known problem. Naive checks (fetch the profile page, treat 404 as free) fail on reserved words and deleted or banned accounts, which stay unavailable (https://github.com/iojw/socialscan). socialscan queries signup endpoints instead; it supports Instagram, Twitter, GitHub, Tumblr, Last.fm, Snapchat, GitLab, Reddit (same page). Its "100% accuracy" claim is the author's, and platforms change often; unverified as current.
- Open-source: Maigret (about 5,900 sites) and Sherlock (about 479 sites) per a curated list (https://github.com/soxoj/osint-namecheckers-list). `namewastaken` checks X, TikTok, Threads, YouTube, Instagram, Facebook, Telegram, GitHub with a CLI and SDK (https://github.com/kynnyhsap/namewastaken).
- Hosted: NameCheq (15 platforms, 100 requests/day per key) (https://www.namecheq.com/docs); DomScan social endpoint, which states that blocked or ambiguous checks stay `unknown` (https://domscan.net/social-handle-checker). Both need accounts; pricing not captured.
- Design: store a tri-state (`available`, `taken`, `unknown`) and show "unknown" honestly. Limit to GitHub, X, Instagram, TikTok, YouTube, and npm/PyPI-style registries where checks are reliable.

---

## 7. Demand, trend, startup and backlink signals

| Source | Price / access | Notes |
|---|---|---|
| DataForSEO Keywords Data (Google Ads volume) | Pay-as-you-go, $50 minimum top-up (about $53.30 with tax in one review), balance never expires; $0.06 per Standard task, $0.09 Live, up to 1,000 keywords per task; new accounts get $1 credit | No Google Ads account needed. https://dataforseo.com/pricing , https://dataforseo.com/apis/keyword-data-api , https://evenreviews.com/dataforseo-pricing/ (prices checked 2026-11-11) |
| DataForSEO Google Trends | $0.0027 Standard / $0.011 Live per task, up to 5 keywords | Same review |
| DataForSEO Backlinks | $0.024 per request plus $0.000036 per returned row; the $100 monthly commitment was removed on 2026-07-01 | Cheapest route to referring-domain counts for expired names, after the $50 deposit. Same review |
| Google Ads API (Keyword Planner) | Free; developer tokens were retired 2026-09-09; access is per Cloud project. Explorer level (auto-approved, 2,880 ops/day) excludes `KeywordPlanIdeaService`; Basic (15,000 ops/day) needs brand verification | Heavier setup than DataForSEO; stricter rate limits on keyword-plan calls. https://developers.google.com/google-ads/api/docs/api-policy/access-levels |
| Google Trends official API | Alpha for a limited set of testers, announced 2025-07-24; current status in 2026 unverified | https://developers.google.com/search/blog/2025/07/trends-api |
| Product Hunt API v2 (GraphQL) | Free, token needed; the docs say it "must not be used for commercial purposes" without contacting them | Fine for a non-commercial showcase; needs permission if it becomes a paid product. https://api.producthunt.com/v2/docs |
| YC companies | `yc-oss/api` static JSON, refreshed daily (6,407 companies on 2026-11-23); ExploreYC free API at 5 requests/day | Unofficial, YC publishes no API. https://github.com/yc-oss/api , https://exploreyc.com/llms.txt |
| Crunchbase | Licensed data with restrictions (no model training, no use on behalf of third parties); needs an order form | Not for this project. https://data.crunchbase.com/docs/data-access-terms |
| Wayback CDX | Free; fields include timestamp, status code, digest; default max 150,000 rows per query; use pagination for bulk | Check "what lived on this expiring domain, and for how long". A client library defaults to 0.4 calls/s. https://github.com/internetarchive/wayback/blob/master/wayback-cdx-server/README.md , https://wayback.readthedocs.io/en/latest/usage.html |
| Majestic | Lite $49.99/mo and Pro $99.99/mo have no API; API plan $399.99/mo | Too costly. https://majestic.com/plans-pricing |
| Moz API | Paid plans with row quotas (e.g. 50,000 rows per month tier; exact lowest price unclear from the page) | Not evaluated further. https://cdn.moz.com/checkout/moz-api/plan/api_advanced |
| Ahrefs API v3 | Lite plan $129/mo minimum, 200,000 API units per month; "all new applications require a Lite or higher subscription" | Too costly. https://help.ahrefs.com/en/articles/6559232-about-api-v3 , https://ahrefs.com/pricing |

Not covered: funding-news feeds beyond Crunchbase/YC/Product Hunt; Open PageRank and CommonCrawl-based link data (unverified).

---

## 8. Existing MCP servers (and what to reuse)

Stars and dates from the GitHub MCP on 2026-11-24.

| Server | What it does | Stars / last push | Note |
|---|---|---|---|
| Porkbun official: hosted `https://mcp.porkbun.com/mcp`, or `npx @porkbunllc/mcp-server` | Whole Porkbun API v3.112 as tools; dry runs, spend limits, closeouts, aftermarket search | Vendor-maintained | Free. Best reference for the "agent buys with a human approval" pattern. https://porkbun.com/mcp |
| Cloudflare MCP (Registrar endpoints included by default) | Search/check/register through Cloudflare's MCP | Vendor | https://developers.cloudflare.com/registrar/registrar-api/ |
| Spaceship MCP | `domains_check_availability` (statuses `available`, `taken`, `checkTimedOut`, ...) and `domain_register` | Vendor | https://www.spaceship.com/knowledgebase/spaceship-mcp/ |
| WhoisXML API MCP | 40 tools; availability, bulk (200 names), spend cap that needs `confirm: true` over 100 credits | Vendor | https://mcp.whoisxmlapi.com/tools |
| oso95/domain-suite-mcp | Unifies Porkbun, Namecheap, GoDaddy, Cloudflare; availability needs no config via RDAP/WHOIS | 24 stars, pushed 2026-11-05 | Contains an outdated Cloudflare claim (see section 2). https://github.com/oso95/domain-suite-mcp |
| dorukardahan/domain-search-mcp | RDAP, GoDaddy public endpoint, WHOIS chain; name scoring ("anti-slop"); social handles; npm check | 28 stars, pushed 2026-11-12 | Closest existing thing to Namesmith's checking layer. Uses an unofficial GoDaddy endpoint (README), so fragile. https://github.com/dorukardahan/domain-search-mcp |
| Namecheap MCPs (johnsorrentino/mcp-namecheap 20 stars; cfdude/mcp-namecheap 6) | Availability, DNS, registration | pushed 2026-09 / 2026-10 | Many tiny clones; none are strong. fledgeling-co/namecheap-mcp has a clear table of provider differences (0 stars). |
| Dynadot MCPs (Eyalm321/dynadot-mcp, mikusnuz/dynadot-mcp) | Registration, DNS, aftermarket, backorders | Star counts not checked | Auctions need account access. https://github.com/Eyalm321/dynadot-mcp |
| domainnameregistration/fastest-domain-name-search-mcp, johnsmalls22-rgb/domain-search-king-mcp | Bulk (up to 1,000 per request) or Verisign RDAP-verified .com search | 2 and 0 stars | Hobby projects |

Takeaway: do not adopt a community MCP as a dependency. Write a thin internal tool layer (RDAP check, registrar check, register with dry run) and copy ideas from Porkbun's server and `domain-search-mcp`. Several community results are mass-generated placeholder repos (for example the many `openclaw-mcp-vps/domain-search-*` entries), so judge repos by stars, date and README, not by name.

Owner's saved bookmarks (Kosha, free stage only): on-topic items were Cloudflare's "agents can now be Cloudflare customers... register a domain" post (https://x.com/Cloudflare/status/2049545195914498139, 2026-05-01) and an agentic `cf` CLI that can buy a domain (https://x.com/BraydenWilmoth/status/2104593590307479829, 2026-09-28). Both fit the Cloudflare API finding. Reddit search (r/Domains) returned one on-point post: someone building a skill to bulk-check LLM-suggested names (https://reddit.com/r/Domains/comments/1t2esug/tired_of_my_llms_suggesting_domains_that_are/); the archive timed out on other queries, so Reddit coverage here is thin.

---

## 9. Recommended minimal stack for the prototype

| Layer | Choice | Fixed cost | Why |
|---|---|---|---|
| Availability pre-filter | Verisign RDAP for .com/.net, IANA bootstrap for others; cache 24 h; 2-5 req/s | $0 | Free and registry-truth for "is it registered" |
| Final check and purchase | Porkbun API: `checkDomain` (bulk of 25), `dryRun`, then `create` only after the human approves in the UI | $0 plus domain price (about $10-12 for .com per Porkbun's own example, https://porkbun.com/mcp) | Meets the human-approves and under-$100 rules; per-order cap $100 |
| Second registrar | Cloudflare Registrar API (beta) for diversity, and Cloudflare DNS | $0 | Also lets the agent set up DNS and a landing page |
| Premium / aftermarket | Porkbun `aftermarket/search`, Atom partner search (only if keys are approved), Sedo free text feeds | $0 | "Under-priced listings" discovery without paid data |
| Expiring names | GoDaddy auction inventory files and API if the account is eligible; otherwise Dynadot or Porkbun closeouts | $0 | Eligibility to verify before building |
| Comps and stats | NameBio free RetailStats CSV loaded locally, TLDStats | $0 | Only legitimately usable NameBio data |
| Trademark screen | USPTO bulk XML into SQLite, plus EUIPO API; always flagged "not legal advice" | $0 | No official name-search API exists |
| Social handles | Open-source checks (GitHub, X, Instagram, TikTok, YouTube) with tri-state output | $0 | Honest about unknown |
| Demand signal | Free sources first (Wayback CDX, YC list, Product Hunt non-commercial); DataForSEO Keywords later | $0, optional $50 one-time deposit (about $53 with tax) | $50 balance lasts long: 1,000 keywords cost $0.06 |
| Scoring models | Claude/OpenAI for naming and reasoning; TypeSafe Jev for cheap yes/no and rubric scoring | usage-based | Not in scope of this track |

Monthly estimate for the prototype: $0 fixed for data. Cash outlay is domains (hard cap under $100 total), LLM tokens, and optionally one $50 DataForSEO deposit. A fixed monthly data bill appears only if the product adds GoValue ($99/month), Ahrefs ($129/month) or Majestic API ($399.99/month), none of which I recommend at this stage.

## Gaps and unverified items

- NameSilo, Gandi pricing/limits for availability, WhoAPI, WhoisJSON, DomainIQ, instantdomainsearch: not verified.
- Whether .com/.net zone files are available through CZDS or only through Verisign's own program: unverified.
- Whether GoDaddy's Auctions API and inventory files are subject to the 50-domain Availability threshold: unverified.
- DropCatch official API terms, Atom partner pricing, Estibot's current plan prices, NameBio membership price, Fastly Domain Research current prices from Fastly itself: unverified.
- The Google Trends API's 2026 status; Reddit evidence beyond one post (the owner's local r/Domains dataset is covered by other tracks).
- GoDaddy's April 2026 rule relaxation rests on one support email quoted in a forum post; the official terms page matches only part of it.

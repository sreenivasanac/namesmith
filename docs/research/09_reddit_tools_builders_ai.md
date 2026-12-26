# Track 09: Tools, builders, automation and AI on r/Domains

Corpus: r/Domains 2008-2026, 68,538 posts and 183,891 comments. "Mentions" are LIKE keyword counts over live items. They include sellers pasting appraisals into listings, registrar staff and builders. Sentiment is my reading of sampled threads. Community opinion is evidence of belief, not proof.

## What this means for the design
1. Do not sell valuation or name generation. About 800 live items mention Estibot, GoDaddy appraisal, HumbleWorth, DNrater or Appraise.net, nearly all sceptical (c_mxx7ypb, c_pbq936r, c_pbqntej). Name generators are barely discussed (Namelix 12 mentions, Instant Domain Search 52) because registrars bundle AI suggestions free (c_oxj003m).
2. Evidence is the currency. NameBio comps are the one tool recommended without reservation: 940 mentions, 87/176/237 per year for 2023-25 (c_ny7tb8o, c_otwehua). Scores should cite comps and give no dollar figure.
3. "Available" reads as a negative signal: "if it's available nobody thought it worth a few bucks" (c_my32p9i; also c_nql5zxb). The triage must explain why a hand-registrable name differs.
4. Triage at scale is a real pain, and the pain is filtering noise, not finding candidates (p_1p29rjq, c_mhfq89j, c_otx4yzo). Daily "interesting available .coms" lists were judged like 20 random expired names (c_m5ujs7h).
5. Verify availability at the registry (RDAP/EPP) and check premium pricing. DNS heuristics and unverified lists were caught publicly within hours (c_krswuh6, c_obwmcbp, c_oouvjai).
6. Registrar APIs block portfolio-side automation: no standard API, no read-only keys, no trust in strangers (c_nxranms, c_odc0f8x). Human-approved purchase with a link-out fits.
7. Do not compete on speed. Drops are won by accredited registrars; one solo builder caught 1 of 10,000 (c_mp4ga34, c_mndnals).
8. Launching on r/Domains is hard. Rule 1 is no self-promotion; about half of launch-titled posts are removed; mods say they remove ~95% of appraisal posts (p_1r5q9mc, c_mdcdnpu).
9. "AI" and visibly vibe-coded launches draw hostility ("annoying vibecoded SaaS", c_otzjg7a; AI slop). Launches with a measured result, a method and a fix-in-thread get engagement (p_1li1ez7, c_krubk7n).
10. Expect "already exists" and "I could vibecode this" (c_n31g8x8, c_oourena, c_p46hg31). The moat is calibrated scoring, a comps corpus and published hit rates.

## 1. Tools and services (mentions all years; 23/24/25/26 where useful; every tool still appears in 2026)
Valuation/research/data
- NameBio: comparable sales. Strongly positive. 940 (87/176/237/154). Caveat: mostly auction sales (c_m40oah2, c_l4yi9he).
- Estibot: appraisal. Distrusted but used as a first pass. 694 (49/113/126/38) (c_n34tgqa, p_1hprqln).
- GoDaddy appraisal: ~323 (33/49/87/32). "Inflated" (c_nc5a2k9), yet one veteran uses it to predict auction bids (c_mbz8p99).
- HumbleWorth: 118 (3/40/54/21). Founder liked (c_latlkik), values called fantasy (c_mxx7ypb).
- DNrater / Appraise.net (Appraise.net 0/0/12/29): paid certificates, mocked (c_ohldecn, c_nre3ugx).
- ExpiredDomains.net 190 (11/43/50/44): standard free list (c_lczp5ac). Domain Hunter Gatherer 24: respected veteran tool (c_otwuizn, c_no6tk58).
- Wayback 424 (11/59/71/87): universal history check. DomainTools 178 and SecurityTrails: owner finding (c_mjkw8iy).
- Ahrefs 185 / Semrush 138 / Moz DA 47: split. Serious expired-domain buyers use them (c_nn55d7r); others say DA is not a search metric (c_nn4xy6y).
- RDAP/WHOIS/EPP 194 (4/17/86/74): the fastest riser, treated as ground truth (c_n6ai9ga, c_mfje5xk). Zone files called incomplete (p_1g8szpr).
- USPTO/WIPO 155/204: go to the primary source. ChatGPT is over-cautious or wrong on trademarks (c_ne6ndvi, c_ne91xok, c_ne6n37z).
- Namelix 12, Instant Domain Search 52, Lean Domain Search 40, Domainr 126, Looka 24: rarely discussed.
- Google Trends 74, Keyword Planner 27, DNJournal 144, Domain Name Wire 123, NamePros 808: trusted references.

Drop-catch, auction, marketplace, registrar
- DropCatch 845 (101/171/249/151), NameJet 407, SnapNames 427: necessary and ruthless (c_no2egfc, p_1mnm7ua).
- Afternic 4,566 (309/683/1,697/1,311): the volume venue. GoDaddy 13,995 mentions, the most disliked registrar (p_1p5qnef, c_og1ocea).
- Sedo ~4,300. Atom 539 (0/108/286/145): the price-parity rule annoys (c_o4x4ypd). Saw 365 (12/75/87/186): founder replies in thread (c_ouj5wtl). Dan.com 794, falling 147 to 46. Squadhelp 314, falling 97 to 13. BrandBucket 261, "rejects 90%" (p_1p5qnef).
- Escrow.com 916: required for sizeable sales, $50 base fee (c_ljfect6), PayPal inside it is risky (c_oa1204e). Flippa 1,086: negative (c_n34tgqa).
- Registrars: Porkbun 4,285, Dynadot 3,930, Cloudflare 3,136 and Spaceship 2,908 (56 to 1,473 per year) are praised (p_1ffdqhj, p_1lozx0k). GoDaddy and Network Solutions are criticised.
- NameMaxi 149 (5/104/33/7): mentioned by only 17 authors, read as partly promotional (c_krah5kj).

AI: ChatGPT 683 (85/100/359/139); Claude 93 (1/6/21/65); Gemini 65; Grok 62; Perplexity 19; MCP 45 (none before 2025, 34 in 2026, mostly seller copy).

## 2. Builder launches (builder >= 0.7)
231 live builder posts since 2024 (62 in 2024, 99 in 2025, 70 in 2026): 33% got no comments, 38% got four or more. Launch-titled posts (title regex) were removed at 88 of 176 in 2025 and 58 of 122 in 2026, about half, against 22-36% for all posts. Six copies of "Built an AI-powered Domain Name Generator" were all removed (p_1inwv5t, p_1inxjns, p_1irqkwk, p_1j6u8ig, p_1kgcwd2, p_1kgcxpa).

Finders, scanners, generators
- YouTube-traffic expired-domain finder, 2025 (p_1li1ez7): best traction, score 28, 35 comments. A $300 flip is in the title, and readers asked about method (c_mz8xeu5, c_mz919jj). A removed twin exists (p_1lb5med).
- Domain-hack finder NestedName, 2024 (p_1ay4vwl): warm. Its DNS-only availability check gave false "available" and the builder fixed it in-thread (c_krubk7n, c_krswuh6).
- NameScour mass scanner, 2026 (p_1ufs8f2): hostile. "Annoying vibecoded SaaS" (c_otzjg7a), "preorder $499 LOL" (c_otz1ywj), "DHG did this for a decade" (c_otwuizn), the 92,033 figure covers only CVCCV names (c_otv71yl).
- ".com finder" tool, 2025 (p_1n921k9): 31 comments, mostly "DM me the link" (c_ncjfe6m). Shallow enthusiasm.
- Available-names lists (p_1hvnqi0, p_1jl0yt9): "random expired list" (c_m5ujs7h); the name was already caught by DropCatch (c_mk0h8rm).
- 3EF AI score (p_1p9rblx): "can't think of anything to do with these" (c_nre17qs).
- Bulk-scan launch (p_1ts7nrv): "did AI hallucinate availability" (c_oouvjai), "just vibecode it" (c_oourena), and no investor pays 2x registration for bulk names (c_op2c9xx).
- Free AI generator (p_1s0x0td): jokes plus real bugs, a $1 price that was really $1,300 (c_obwmcbp) and "mashing words is cringe" (c_oby8gjq).
- Nametastic agentic finder (p_1moeis4): AI names are bad (c_n8bmjui), a signup wall lost users (c_n8c0cmp), mods removed it (c_n8fnym8).
- Instant Domains' ChatGPT generator (p_1dvzie1): constructive, with a technical answer on the zone-file index plus a live EPP check (c_lbs6xc0).
- Free RDAP MCP (p_1q4nuxu), the closest competitor: one tester says earlier GPT tools "sucked" (c_nxtsec0); questions on open source and how it is free (c_nxwz2xc, c_nxusgi1). A sibling skill post (p_1t2esug) got 0 comments.

Appraisal and scoring
- Nametendies satire evaluator (p_1moo833): `math.random` values, used to mock the category (c_n8gdxxq).
- Anti-"fake $8,000 appraisal" tool (p_1x0a5l7): "did you write this with AI" (c_pej0kxh).
- Brandability scorers (p_1l35v4n, p_1rj8wwr, p_1gfu6lv): near-zero replies.
- Bulk DA checker (p_1oof78c): split between "DA is not real" (c_nn4xy6y) and a detailed screening routine (c_nn55d7r).

Marketplaces, outbound, portfolio
- NameSteal Dutch auction (p_1rroyk7): friendly. PayPal chargeback risk (c_oa1204e), cold start (c_oa3e3a2).
- SwoopDomains (p_1eypulo): practical escrow questions (c_ljf1r05).
- Veteran explains why he never launched his marketplace: every differentiator is taken (c_l9qzuwl).
- Outbound service (p_1ddjfgs): "1-3 buyers per domain, don't spam" (c_l88d5s9, c_lvnqqzp).
- Portfolio apps (p_1bun61i, p_1uagudj): no one hands registrar logins to strangers (c_nxranms).

What separates the launches
- Traction came from a concrete result in the title, a stated method, free use with no login, a niche, and a builder who fixes bugs in-thread. Data-first posts with no product scored best: .si bulk scan (p_1wnoh0k, score 35) and 200 tracked expiring domains (p_1nv7knj, score 18).
- Ignored: link-plus-"feedback" posts, signup walls, duplicates, and SaaS versions of free tools.
- Attacked: repeated promotion, pre-orders, claims without a method, appraisal outputs, and anything that reads as AI-written.
- "Already exists" is the standard reply (c_n31g8x8, c_p46hg31, c_oourena).
- Posts mentioning "free" averaged 6.7 comments against 5.6 for the rest. That gap is small and not worth leaning on.

## 3. What people automate, and what blocks them
Automated today:
- Bulk candidate generation and checking: 6 million 5-letter names over a month, "mostly gibberish" (c_mhfq89j); bulk RDAP (c_o27y5l7); 17,576 .si names (p_1wnoh0k).
- AI screening of 100,000+ daily auction listings (c_nktt1oa). Another user says AI as decision-maker "picked up a lot of junk" (c_npxd83f). One workflow filters thousands to 20 a day and still reviews by hand (p_1p29rjq).
- Outbound to end users: find advertisers and rankers for the keyword, then a drip email (c_ml29xfq, c_ln762vj).
- Expiry tracking (p_1nv7knj). Portfolios kept in Notion, spreadsheets and ChatGPT-fed sheets (p_1uagudj, c_m4jqqig). Registrar batch scripts and the Namesilo API (c_opr4zoi).

Data and APIs named: RDAP with the IANA bootstrap list (c_mfje5xk), Cloudflare DoH (c_krsv63a), zone files (c_krah5kj, p_1g8szpr), registrar APIs, Ahrefs, Wayback, NameBio, ExpiredDomains, DomainTools, NXDOMAIN netflow (c_mp4utcb).

Blockers:
1. Registry access for drops (c_mp4ga34).
2. No standard registrar API, no read-only keys, no trust (c_nxranms).
3. Rate limits and IP blocks (c_nbmwcpo, p_1hrzrxn). GDPR makes ccTLD WHOIS return "unknown" (p_1t2esug).
4. Availability accuracy: DNS heuristics miss registered names (c_krubk7n), lists go stale (c_mk0h8rm), premium prices mismatch (c_obwmcbp, c_nyljacg), and some names have no RDAP yet cannot be registered (p_1umtphh).
5. Closed sales data: most non-auction sales are private (c_m40oah2).
6. Judgement: manual review is faster than assumed (c_npyyakb), and "worth what one buyer pays" (c_m4r5sut).
7. Few buyers per name, so outreach must be selective (c_lvnqqzp).

## 4. Attitudes to AI
Counts of items with ai >= 0.7: 101 in 2023, 226 in 2024, 702 in 2025, 550 in 2026. "AI slop" 40 (1/16/21 for 2024/25/26). "Vibecode" 69, none before 2025. ChatGPT-valuation phrasings 110. "Hallucinat" 29. ChatGPT mentions 85/100/359/139.
- AI appraisal: derided (c_pbqntej, c_pbq936r, c_np3e9ze). Beginners buy hand-registered names because GPT says so (c_my32p9i).
- AI name generators: sameness and poor availability (c_n8bmjui). They are still used for brainstorming (c_oe25nj9, c_mv1xxlq) and are commoditised by registrars (c_oxj003m). Exact-match names sell faster now that "people ChatGPT 100 alternatives" (c_oes2sn9).
- AI-written listings and replies: "AI slop" is a standard insult (c_oquc3vy, c_mven56s, c_noool5m). A moderator says chatbot use is "technically not against the rules" but dislikes long AI essays on buyer uses, and the one-post-per-domain rule exists because of repost spam (p_1r5q9mc). A proposal to ban "uses" and "valuations" in sale posts is in c_o5mdyyj. One user would ban all sales and appraisals (c_o7zkyi2). AI-pattern comment spam exists (c_mwvt49w); an AI news summary misattributed its source (c_nnf647b).
- Bots: hostile for frontrunning claims, which are usually disproved by registration dates (c_lbohzml, c_n8scj33), for "whale" proxy bids (c_obwlnkh) and for drop-catch robots (p_1mnm7ua). Scanner bots inflate views (c_n9uveg0).
- AI as a builder's tool: welcomed when it saves labour (c_nktt1oa, c_m4jqqig). Hostile when it is the product: "wouldn't pay $9k to host a vibe-coded app" (c_p3ijnql), "ask Claude to rebuild it" (c_p3j3r4e), "exists in Codex/Claude" (c_p46hg31), in the 243-comment p_1vnelvt.

## 5. Positioning and launch
Positioning
- Say evidence and triage, not AI valuation or agent. Trusted words: comps, registry check, history, USPTO. Abused words: appraisal, autonomous, AI, vibe.
- Make a small falsifiable claim, such as "of N names, X passed trademark, history, pronounceability and comps, and Y were later offered on or sold". Posts with measured numbers scored best.
- Lead with registry-verified availability and the real registration price, with premium flagged.
- Keep a human gate and no credentials (c_nxranms). Show reasons with every score. The community's own checklist is the same pipeline (c_n4ip0lp, p_1m0g52r).
- Pre-empt "available means worthless" with data on what share of candidates were later registered or sold.
- Do not claim to beat drop-catchers.

Rules visible in the data
- Rule 1: "No self-promotion ... if your post appears to be solely for promoting a product or service, it will be removed. This includes how-to posts, and linking to websites you are connected to" (c_mdcdnpu; also c_my2zrti, c_o2w1cc8).
- Enforcement is uneven. Builders complain about removals (c_m287m4c, c_n8fnym8). A former top commenter calls the rule backwards and proposes disclosure plus Reddit's 10% rule (c_ogvgy2l).
- The moderators' townhall (p_1r5q9mc) states: one post per domain ever, sale posts need domain, price, registrar and expiry, no valuation comments on sale-flaired posts, appraisals must give reasons, and Reddit's cap of 15 rules.
- Workarounds were mocked (p_1qtvc90, c_n77zkuh). Do not copy them.

Launch playbook
1. Contribute first with detailed, referenced answers. The best-rated tool-tagged items are lifecycle and checklist explanations.
2. Publish a data note with a method, counts and public code. Offer the tool in a reply when asked, and disclose authorship.
3. Ask the mods first. They say they welcome open threads over modmail (p_1r5q9mc).
4. Never repost a title; take no pre-orders; show output before any signup; answer every bug report in the thread.
5. Launch elsewhere (Hacker News, GitHub, developer communities) and use r/Domains to validate the method. Real demand exists for cross-registrar portfolio views (c_nwc4l9g, p_1kazbk1) and expiry alerts (c_ldwri4y), but nobody asks for another generator.
6. Expect "I could vibecode it with Claude" (c_oourena) and answer it with labelled outcome data and a published failure rate.

Caveats: mention counts are keyword hits and include sellers and vendors. The removal figures use title patterns and the dead flag, which includes author deletions, so they overstate mod removals. The corpus covers r/Domains only, which skews to sellers and beginners, and misses NamePros and X.

FINAL SUMMARY (the max-250-word message the task asked for):
Findings that most change the design:
(1) Nobody wants appraisals or generators. About 800 live items mention appraisal tools, nearly all sceptical. Namelix has 12 mentions and Instant Domain Search 52. ChatGPT valuation is a punchline (110 items).
(2) Trusted sources are NameBio (940 mentions, rising each year), RDAP (194, fastest riser), Wayback, USPTO and ExpiredDomains. A score should cite them, not output a price.
(3) "If it's available, nobody wanted it" is the core objection (c_my32p9i). Hit-rate evidence is the answer.
(4) Automation is blocked by registry access (one solo builder caught 1 of 10,000 drops, c_mp4ga34), the lack of registrar APIs (c_nxranms) and stale or unverified availability. Keep the human gate and the link-out purchase.
(5) Of 231 builder posts since 2024, 33% got zero replies. Roughly half of launch-titled posts in 2025-26 were removed (88 of 176, 58 of 122), and six copies of one "AI name generator" post were all removed. Rule 1 forbids self-promotion.
(6) Traction came from results and data posts (p_1li1ez7, p_1wnoh0k, p_1nv7knj) and in-thread bug fixes. Hostility came from "AI", vibecoded SaaS, pre-orders and repeat posting.
(7) A free RDAP MCP already exists (p_1q4nuxu), so availability is not a differentiator.
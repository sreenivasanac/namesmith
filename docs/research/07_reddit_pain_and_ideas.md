# Track 07: Pain points and product ideas from r/Domains

Citations: [p_X] = https://www.reddit.com/comments/X/ . Comment ids map to posts in the lookup at the end.

## What this means for the design
1. Do not build another name generator or availability checker. Announcement posts get little engagement or mockery, and veterans note bulk checkers have existed for a decade [c_otwuizn] [c_otzjg7a] [p_1moeis4].
2. The unserved pain sits at decision moments, not discovery: before buying (history, trademark, blocklists), when a wanted name is taken (who owns it, what to offer), after a mishap (transfer broke email, lost access, expired). Each has a manual comment-thread playbook an agent could run with citations.
3. Valuation questions are the largest cluster (about 1,100-1,800 thread starters a year, about 14% of posts, flat share) but automated and LLM appraisals are distrusted [c_m4kftxc] [c_np3e9ze] [p_1kiehcv]. Output comps, base rates and stated uncertainty, never one headline price.
4. Trust is the binding constraint. Owners refuse to give registrar API keys to anyone [c_nr8eozu] [c_nxsjkkr]; "no standard API that registrars expose" [c_nxranms]. Use read-only public data (RDAP, DNS, Wayback); keep writes behind human approval; never ask for registrar credentials.
5. Front-running belief is the loudest recurring complaint and growing (starters naming a registrar plus search-then-gone: 11 in 2023, 28, 77, 62 in 2026). Registrar staff deny it [c_n9nstv5]; skeptics ask for lists of names [c_lia72v0]. No dataset exists; a canary experiment is an evidence-first differentiator.
6. Registrar-agnostic portfolio managers are seen as a graveyard [c_nwcq8lf] [c_nwez74v]. Use the idea only as a read-only control audit.
7. Selling is crowded: "A sell thru rate of 1% is normal for experienced domainers" [c_ki5xw4a]; marketplace listings often get zero offers [p_1r1xii7]; only outbound is described as working [c_ln762vj] [c_ml29xfq]. Any resale feature should be draft-only outreach with human approval, with low expected volume.
8. AI sentiment: unsupported "ask GPT what to buy" is mocked [c_my32p9i]; AI for bulk triage with real data is respected [c_nktt1oa]. Cite evidence ids and sources in every output.
9. Do not launch on r/Domains: mods remove most appraisal posts as self-promotion; builder posts are mocked [p_1r5q9mc] [c_otzjg7a].
10. The top four ideas need only free public sources. Trademark search and Google Safe Browsing may need free API keys; per the owner's rules, ask before wiring them.

## Method and caveats
- Read about 600 items in batches of 30-70 (top by score and quality for pain, registrar_complaint, wish, scam_legal, builder, ai, automation, strategy; random samples of low-score and zero-comment posts; 2013-2022 posts for durable themes), opened about 25 full threads, ran keyword counts over thread starters.
- Counts are keyword counts on posts (not jev scores) unless stated; roughly plus or minus a third; clusters were spot-checked by reading samples. "Escrow" and "landing page" counts are inflated by sale-listing boilerplate. 2026 = January to 23 Nov. Posts per year: 2019 1,696; 2022 1,682; 2023 3,362; 2024 6,930; 2025 12,383; 2026 8,913. Growth is mostly sale and appraisal posts, so shares matter more than totals.
- jev finished scoring during this track (117,914 items). Items with probability >= 0.7, per 1,000 scored, 2023/2024/2025/2026: pain 162/167/150/148; registrar_complaint 72/85/78/68; scam_legal 65/60/67/65; wish 27/25/18/17; builder 10/15/12/14; ai 10/10/22/25; automation 15/14/18/19. Pain and complaint rates are flat; explicit tool wishes shrink as a share.
- Community opinion shows belief, not truth (front-running, "appraisals are lead generation").
- Zero-comment rates (30-38% of Appraisal posts, 36-37% of Advice posts in 2024-25) partly reflect moderator removals [p_1r5q9mc], not just unmet demand.
- Corpus is for the owner's personal use; the product should not republish or train on thread text.

## 1. Ranked map of problem clusters
Counts are thread starters 2023/2024/2025/2026. Share = per 1,000 posts, 2019 to 2026.

| # | Cluster | Counts | Share | Who | Coping today | Agent-solvable? | Ids |
|---|---|---|---|---|---|---|---|
| 1 | "What is my domain worth?" (Appraisal flair 841/1,122/844 in 2024-26) | 428/1,127/1,781/1,230 | 134 to 138 | beginners, heirs, accidental owners | post and wait (about a third get no reply); GoDaddy/Estibot; NameBio comps | partly: comps and base rates yes, a single price no | p_1mfr1ng c_nl5f5np c_omtnk7w p_1kiehcv |
| 2 | Where/how to sell; marketplace disappointment; Dan.com loss | 91/191/410/269 | 29 to 30 | beginners, small investors | Afternic, Sedo, Atom, own landers | weak: bottleneck is buyers | p_1r1xii7 p_1jdmwhr p_1mqg0xs |
| 3 | Renewal and registry price shocks (premium renewals, rises, promo traps) | 133/145/311/244 | 22 to 27 | everyone | move to Cloudflare/Porkbun/Dynadot; read renewal not promo price | yes as cost/risk check; free comparison sites exist | p_1x6mq7i p_1w9uo8o p_1npc2tl |
| 4 | Naming with .com taken; TLD choice; brand risk | 60/107/219/193 | 11 to 22 | founders, small business | ask the sub; .co/.io/.net/hyphen; hand-check trademarks and socials | yes, the screening not the generation | c_odgwkuj p_1rrj29g c_n4ip0lp p_1kqgk1v |
| 5 | Email/hosting setup, DNS confusion | 70/172/174/129 | 8 to 14 | beginners | forum answers, Cloudflare | low value | c_mwbx29n |
| 6 | Transfer/lock/migration breakage (60-day lock, auth codes, mail or site broke, Google Domains exit) | 37/57/154/185 | 5 to 21 (fastest riser) | small business, agencies | copy records to Cloudflare first, lower TTL | yes: snapshot, diff, checklist | p_1pdkfqm c_ns5p44x p_1rm1tgk p_1hzc8u1 |
| 7 | Acquire a taken name (owner, price, approach) | 69/120/142/97 | 18 to 11 | founders, beginner investors | WHOIS privacy forwarding; broker $19.99-$100+ plus commission | yes: owner discovery, comps, outreach drafts, watch | p_1i5m8n2 c_n7n0orz c_l0wfo4r c_ojavhl4 |
| 8 | Lost/expired domain; backorder arms race | 64/100/143/100 | 9 to 11 | small business, heirs, investors | DropCatch/NameJet/SnapNames | monitor yes, win no | p_1gaq9iq c_mp4ga34 c_mp4yj4m p_1x05dw4 |
| 9 | Scam, fake offers, fake listings | 48/96/121/103 | 7 to 12 | beginners, sellers | ignore, ask sub, escrow | partly: classify and warn | p_1n1pa28 p_1tt1f4c p_1q2isnf |
| 10 | Front-running belief | 11/28/77/62 | 2 to 7 | founders, hobbyists | ICANN lookup; buy at once; avoid big registrars | yes as measurement | p_1xnhmnv p_1mv5bom c_n9nstv5 c_n0etmuq |
| 11 | Suspension/cancel/refund-and-relist | 16/36/53/44 | 1 to 5 | small business, investors | Reddit, ICANN complaint | no | p_1s7j5bp p_1lpfaaa p_1u2rsol |
| 12 | Trademark/UDRP/cease-and-desist (both sides) | 14/35/49/39 | 4 to 4 (volume 3x since 2023) | founders, investors | sub, lawyer, sell | yes for pre-purchase screening and triage; not legal advice | p_1lcu6n1 p_1j9n5l5 p_1phzss2 p_1lhv6zk |
| 13 | Who controls our domain (ex-employee, contractor, CTO) | 16/34/83/104 | 4 to 12 | small business, agencies | registrar support, lawyers | yes read-only audit; recovery needs humans | p_1fir87j p_1xtxv8b p_154ja7q p_1ddniow |
| 14 | Pre-purchase due diligence | 15/26/58/62 | 2 to 7 | founders, expired-domain buyers | manual checklist over 5-6 tools | yes: strongest fit | p_1uqr599 c_ownv36j c_owd6vxv p_1knnpjg |
| 15 | Outreach to find buyers | 7/22/63/128 | 5 to 14 | experienced investors | manual search plus drip email; paid service | yes prospecting/drafting; sending needs care | c_ml29xfq p_1lj38as c_no986ja |
| 16 | Portfolio tracking, renew-or-drop, tax | 5/9/43/53 | 1 to 6 | investors with 20-30,000 names | spreadsheet, Notion, own scripts | weak as product (trust); useful as triage | p_1hprqln c_nxranms c_nwcq8lf c_mtvxsuy |
| 17 | Inherited/orphaned portfolio | about 1/14/11 narrow match | rare, rising | non-technical heirs | ask the sub | yes: triage and next steps | p_1oe97oh p_1mqmo9n p_1rs6mem |
| 18 | Private-deal safety (escrow, reneging) | not separable from sale boilerplate; story posts about 12/79/75 in 2024-26 | rising | direct buyers/sellers | Escrow.com despite friction | partly: checklist, no money handling | p_1l3zeja p_1sn1dmg p_1tbjo7o c_n7eznv6 |
Weakest definitions: rows 5 and 18. Row 3 includes some "cheapest registrar" threads.

### Cluster notes
- Front-running: the three top registrar threads of 2025-26 are this type (190, 158, 137 pts) [p_1xnhmnv] [p_1kvkuzh] [p_1mv5bom]. Staff deny logging [c_n9nstv5] [c_n9oilpr]; investigators found the names were registered long before [c_lbohzml] [c_n8scj33]; bots scanning registrations explain "views" [c_n9uveg0]; a veteran says it still happens now and then [c_n0fjjbx]. Belief is strong, proof thin, no controlled test. Coping: ICANN lookup [c_n0etmuq], buy at once [c_p3qu4mi].
- Valuation: tools called lead generation [c_m4kftxc] [c_kk4903m]; one name valued at $222, $340 and $29,500 [p_1kiehcv]; appraisals are end-user, not investor, prices [c_nl5f5np]. Human ritual: check NameBio comps [c_ny7tb8o] [c_omtnk7w]; comps can be sparse [c_o8w1ptq]. Mods remove most appraisal posts [p_1r5q9mc].
- Taken-name acquisition: folk playbook scattered in comments: WHOIS privacy forwarding [c_n7n0orz], info@ catchalls and Wayback contacts [c_l0wfo4r], do not email a BIN-only owner [c_m852iy6]. People pay for a thin service: $19.99 registrar button [c_ojavhl4], $100 broker [p_1kspad9], complaints of being ripped off [p_ood61d] [c_ls37oq4].
- Due diligence: same six checks from several people (trademark, Wayback, historical DNS, backlinks, blocklists, Safe Browsing) [c_owd6vxv] [c_owjezm1]; one commenter names the gap, a run-everything risk score [c_ownv36j]. Stories: new domain on Spamhaus [p_1p79np2], prior-hosting baggage [p_1knnpjg], WHOIS age vs Wayback [p_1spo3rj], DA/DR called made up [c_nd42w1p].
- Transfers: breakage repeats and the fix is always the same checklist [p_1rm1tgk] [p_1pdkfqm] [c_ns5p44x]; Google Domains' end pushed users to Squarespace, with lost features [p_1gltbwe].
- Organisation control: CEO account taken by CTO [p_1fir87j]; ex-employee personal account [p_1xtxv8b]; renewal notice sent to departed employee [p_1gaq9iq]; wish for multi-person transfer approval [p_1ddniow], partly met [c_l8avnj5].
- Builder reception: "Build something else" [c_nwcq8lf]; mockery of a bulk scanner [c_otzjg7a]. The one tool with real interest used novel data (expired domains still receiving YouTube traffic, one $300 flip claimed) [p_1li1ez7].

## 2. Tool mentions (all items; 2026 = Jan-Nov)
| Tool | 2020 | 2022 | 2023 | 2024 | 2025 | 2026 | Reading |
|---|---|---|---|---|---|---|---|
| NameBio | 71 | 57 | 87 | 176 | 237 | 154 | the comps ritual |
| Estibot | 102 | 54 | 49 | 113 | 126 | 38 | falling share, "lead generation" |
| Squadhelp | 21 | 32 | 97 | 83 | 20 | 13 | collapsed after 2024 |
| Dan.com | 81 | 112 | 147 | 237 | 82 | 46 | gone after 2025 [p_1kv2wzk] |
| Atom.com | - | - | - | 108 | 286 | 145 | rising, sellers report no offers [p_1r1xii7] |
| Afternic | 106 | 191 | 309 | 683 | 1,697 | 1,311 | default venue |
| Spaceship | - | - | 56 | 338 | 1,041 | 1,473 | fastest-growing registrar name, also complaint source |
| Porkbun / Dynadot / Cloudflare | 55/99/54 | 301/149/179 | 416/170/289 | 1,042/622/722 | 1,253/1,693/947 | 997/967/862 | where people move |
| ChatGPT / Claude / Gemini | 0 | 0 | 85/1/0 | 100/6/5 | 359/21/24 | 139/65/35 | Claude fastest in 2026 |
| Wayback / archive.org | 8/9 | 9/10 | 11/19 | 59/33 | 71/56 | 87/40 | due-diligence ritual |
NameMaxi: 104 mentions in 2024, 7 in 2026 (looks like promotion).

## 3. Wishes read closely
| Wish | What exists per threads | Verdict | Ids |
|---|---|---|---|
| One consolidated pre-purchase risk report/score | 5-6 separate tools | missing | c_ownv36j p_1uqr599 |
| Availability check that cannot leak | ICANN lookup; RDAP-based MCP exists [p_1q4nuxu] | exists, trust is the issue | p_1lnfhet p_1k9o28m c_ny6mamf |
| Evidence on whether registrars front-run | anecdotes only | missing | c_lia72v0 c_lbohzml |
| Contact owner behind privacy, make a real offer | registrar forms, paid brokers | bad | p_1r89d6k p_1lgb5qp c_m3q3h48 |
| Notify when a name changes status; price-drop watch | backorder needs pendingDelete | gap | p_1hswuxc p_1gd475i p_183iynv p_15tbelj |
| Sales transparency (OpenSea-style, top monthly sales) | NameBio partial | partial | p_1xbb1ec c_n4hx69x |
| Valuation by heuristics plus human judgement | appraisal engines | bad (distrusted) | c_ncdfmdz p_1r2s8ab |
| Detect registry premium and renewal fee | per-registrar pages | gap | c_mdz43g9 p_1npc2tl |
| One list fanned out to Afternic/Sedo/Atom, one price edit, own landers | Atom white-label; spreadsheet exports [c_otfwez0] | partial | p_1kazbk1 p_1gux5x0 |
| Landers indexed under the domain | registrar parking | bad | c_k229t32 p_1rptjbz |
| Dan.com replacement (see who offers) | Afternic hides buyer | gap | p_1jdmwhr p_1kv2wzk |
| Non-stale auction venue without upfront fee | few, low traffic | gap | c_lmzq24z p_1i6dfk2 p_1g509hk |
| Multi-person transfer approval | one registrar vault; Cloudflare enterprise | partial | p_1ddniow c_l8avnj5 |
| Read-only registrar API, one pane | none standard | missing, trust-blocked | c_nxranms c_nwc4l9g |
| Expiry alerts for large portfolios | spreadsheets, few monitors | basic need still asked | p_1hx5f9j c_la2q6aa |
| Yearly purchase report for tax | one registrar | gap | c_mtvxsuy |
| For-sale domain already ranking for a keyword | none | gap, niche | p_1bg2acm |
| Complete registered-domain list incl. names without nameserver | paid lists incomplete | bad | p_1kzyi6p c_mvjsz3u |
| Per-page forwarding, sub-directory redirects | Cloudflare only | partial | c_o2sffqs p_1gltbwe |

## 4. Twelve best problem statements for a solo builder
Ranking: repeated evidence and growth, visible willingness to pay for a worse version, buildable with free public sources under $100, differentiation, agent shape, showcase value. Scores 1-5 (E evidence, P pay signal, F free-data feasibility, D differentiation, S showcase).

1. Pre-purchase due-diligence memo (E4 P3 F5 D4 S5). Problem: a founder or expired-domain buyer runs 5-6 checks by hand, argues about metrics, misses baggage. Evidence: [p_1uqr599] [c_ownv36j] [c_owd6vxv] [c_owjezm1] [p_1tddejw] [p_1knnpjg] [p_1p79np2] [p_1spo3rj] [c_m7uzc7n] [c_nd42w1p] [p_1oof78c]; starters 4 (2019) to 62 (2026). Agent: input a domain; RDAP timeline, Wayback first-seen vs WHOIS age, DNS/MX hygiene, blocklist lookups, trademark search, anchor-text sample; cited memo with proceed/stop/needs-human and a list of what could not be checked. Risks: backlink data is the hard, mostly paid part; no verified free trademark API (see track 03); avoid an uncalibrated numeric score.
2. Taken-name acquisition desk (E4 P4 F4 D4 S5). Problem: who owns it, is it for sale, what offer, how to approach; registrars sell a thin version for $20-$100 plus commission. Evidence: [p_1i5m8n2] [p_1r89d6k] [p_1lgb5qp] [p_1ijrr0a] [p_1vmxlmo] [p_1junzzs] [c_n7n0orz] [c_l0wfo4r] [c_m9ene6u] [c_m852iy6] [p_ood61d] [p_1kspad9] [c_ls37oq4] [c_ojavhl4]; 120/142/97 starters 2024-26. Agent: find contact route, pull comps, suggest offer band and script, draft message, wait for human approval before anything is sent or bought; watch expiry and listing changes. Free data: RDAP, DNS, Wayback, public sale reports (comps are thin in some segments [c_o8w1ptq]). Risks: owners often never answer [c_m3q3h48]; no money handling.
3. Brand-safe name screen for founders (E4 P3 F4 D4 S4). Problem: is the .com gettable, what do alternatives cost over five years, does the name invite a trademark or lookalike fight. Evidence: [c_odgwkuj] [c_la5m93o] [p_1kqgk1v] [p_1rrj29g] [c_n4ip0lp]; disputes after purchase [p_1lcu6n1] [p_1j9n5l5] [p_1phzss2] [p_1lhv6zk] [p_1je1zz6]; "available AI names were not wanted" [c_my32p9i]. Agent: 3-10 candidates in, one-page comparison out (TLD availability via RDAP, premium/renewal risk, trademark proximity, socials, Wayback history of the string, pick with caveats). Generators are saturated; differentiator is risk and cost evidence.
4. Keep/sell/drop triage for inherited or hoarded portfolios (E3 P3 F3 D3 S4). Problem: 11 to 200 names, cannot judge what to renew. Evidence: [p_1oe97oh] [p_1mqmo9n] [p_1rs6mem] [p_1wfxf4k] [p_1g7rmtv] [p_1gfu6lv] [p_1j4b2un] [c_nktt1oa] [c_ki5xw4a] [c_mxsqodx] [p_1hprqln] (some pay $29/month for Estibot). Agent: CSV in, per-name bucket with reasons and confidence; value is base rate and renewal arithmetic, not a price. Risk: valuation distrust [c_m4kftxc].
5. Business domain control audit (E3 P3 F5 D4 S3). Problem: nobody knows who controls the domain and what depends on it. Evidence: [p_1fir87j] [p_1xtxv8b] [p_154ja7q] [p_1gaq9iq] [p_1ddniow]; 16/34/83/104 starters, share 4 to 12. Agent: needs only the domain name (read-only): RDAP registrant/registrar, nameservers, mail dependencies, expiry, DNSSEC, role checklist; avoids the key-trust barrier [c_nr8eozu]. Prevents; does not rescue.
6. Safe migration copilot (E4 P2 F5 D3 S3). Evidence: [p_1pdkfqm] [p_1rm1tgk] [c_ns5p44x] [p_1hzc8u1] [p_1obo7cd] [c_k0cy7k7]; starters 37/57/154/185, fastest-rising share. Agent: snapshot public records, pre-move checklist, post-move diff explained. Mostly deterministic; best as a free feature of idea 5.
7. Availability integrity: leak-free check plus front-running canary study (E4 P1 F4 D5 S5). Evidence: [p_1xnhmnv] [p_1kvkuzh] [p_1mv5bom] [p_1voeett] [p_1lnfhet] [p_1k9o28m]; rebuttals [c_n9nstv5] [c_lbohzml] [c_n9uveg0]; demand for a list [c_lia72v0]. Plan: (a) client that checks registries directly via RDAP; (b) generate never-registered plausible names, search at several registrars, watch RDAP for who registers them, compare to an unsearched control set; publish method and results, a null result is valid. Low revenue, best showcase story; keep it observation-only.
8. Draft-only outbound prospecting for a domain for sale (E3 P3 F3 D3 S4). Evidence: [c_ln762vj] [c_ml29xfq] [p_1lj38as] [p_1ddjfgs] [c_no986ja]; starters 22/63/128. Agent: find businesses that rank or bid for the keyword, draft notes, queue for approval, no auto-send. Risks: deliverability, spam law, low sell-through; weak fit for a $100 budget.
9. Brand lookalike watch with evidence pack (E3 P3 F4 D3 S3). Evidence: [p_1vjom7q] [p_193ki69] [p_1kremai]. Agent: permutations, registered-or-not, age, screenshots, abuse/UDRP evidence pack. Monitors exist; value is the pack.
10. True-cost and renewal-risk guard (E4 P2 F4 D2 S2). Evidence: [p_1x6mq7i] [p_1w9uo8o] [p_1npc2tl] [c_mdz43g9]; 133/145/311/244 starters; free comparison sites already common. Fold into idea 3.
11. Seller hub with indexable landers and buyer-visible inbox (E3 P2 F3 D2 S3). Evidence: [p_1jdmwhr] [c_k229t32] [p_1rptjbz] [p_1kazbk1] [p_1gux5x0]. Risk: community will not pay for landers [p_1iptqi0] [c_mcux20u].
12. Buy-side watch and alert feeding human-approved backorder (E3 P2 F4 D2 S3). Evidence: [p_1i5m8n2] [p_1hswuxc] [p_1gd475i] [p_183iynv]. Do not try to win catches: 1 of 10,000 snagged [c_mp4ga34]; winners hold the most registrar accounts [c_mp4yj4m].

## 5. Not recommended as lead product
Name generator or bulk checker [c_otwuizn] [p_1moeis4]; registrar-agnostic portfolio manager [c_nwcq8lf] [c_nxranms]; auto-appraisal returning one number [c_m4kftxc] [p_1kiehcv]; new marketplace or lander business [p_1iptqi0]; trend-chasing TLD or keyword purchases (2026 .si land rush rejected as hype or wash trading [p_1wyjf8k] [c_pbgkuh3]); drop-catching [c_mp4ga34] [p_1x05dw4].

## 6. Open items for the owner
1. Free keys may be needed for trademark search and Safe Browsing; ask before wiring them.
2. Lead showcase: ideas 1 and 2 combined as one "evidence desk" agent is the strongest story; idea 7 is the best standalone write-up.
3. Confirm the product stays advisory, with only human-approved registrar steps.

==== COMMENT ID TO POST ID LOOKUP (permalink = https://www.reddit.com/comments/<postid>/_/<commentid>/) ====
n9nstv5:1mv5bom n9oilpr:1mv5bom lbohzml:1dvj39d lia72v0:1esoanb n8scj33:1mqoq0q n9uveg0:1mw4j0o n0etmuq:1lnfhet n0fjjbx:1lnfhet p3qu4mi:1voeett ny6mamf:1q4nuxu nxusgi1:1q4nuxu otwuizn:1ufs8f2 otzjg7a:1ufs8f2 mvjsz3u:1kzyi6p o64rzkk:1r7nmbf pbgkuh3:1wnoh0k my32p9i:1lct4jb nny0jmw:1oslezn np3e9ze:1oy6vo7 n8bmjui:1moeis4 n8c0cmp:1moeis4 m4kftxc:1hprqln m4r5sut:1hprqln neqvuif:1ngmxu2 nr8eozu:1kazbk1 nxranms:1q46kin nxsjkkr:1q46kin nwcq8lf:1pxmjs3 nwez74v:1pxmjs3 nwc4l9g:1pxmjs3 nx5j248:1pxmjs3 ki5xw4a:197vfge mxsqodx:1lbi1yg mcux20u:1iptqi0 k229t32:16msfuw ln762vj:1fh1510 ml29xfq:1jpsj8b no986ja:1ou43vr n19nlot:1lr8dd1 ls37oq4:1g4dw8c ojavhl4:1t0qdtl n7n0orz:1ml1h5l l0wfo4r:1cb4uro m9ene6u:1ib0eif m3q3h48:1hlxw3m m852iy6:1i5m8n2 n4hx69x:1m68quk ncdfmdz:1n85rrb nn4smxd:1oo7ztr nl5f5np:1oex1zl pbq936r:1wovwlt omtnk7w:1tibqoc nktt1oa:1oda5w2 otlv4m4:1uepwos ownv36j:1uqr599 owd6vxv:1uqr599 owjezm1:1uqr599 nd42w1p:1nbe837 m7uzc7n:1i4cy68 m6wysi5:1i0bmpk n7eznv6:1mk06r3 kj0mciw:19ca2rd l8avnj5:1ddniow mp4ga34:1k896go mp4yj4m:1k896go ns5p44x:1pdkfqm k0cy7k7:16h4dqp mwbx29n:1l4t9ev odgwkuj:1s89zx6 la5m93o:1dnp0wc n4ip0lp:1m0g52r o2sffqs:1qroor5 lz68hjl:1gv3c3e op69yw3:1ttzoa1 ny7tb8o:1q6i1o2 lmzq24z:1fg2t2z mdz43g9:1iucjx5 la2q6aa:1dl6oko mtvxsuy:1kqjzyf otfwez0:1udy9ua o8w1ptq:1rlz9qx kk4903m:1adothb

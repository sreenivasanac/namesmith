# 05. UI/UX direction for the console, grounded in the owner's bookmarks

Researched 2026-11-24. Kosha (7,992 items: 7,159 X, 833 LinkedIn) searched with about 20 hybrid queries (free stages only, $0 spent). Web sources fetched via Exa. Claims without a URL are my own design judgment and are labelled as such.

## What this means for the design

1. The main screen is a keyboard-driven triage queue (list, detail, evidence), not a card grid or chat window. Linear's triage uses single keys (accept 1, decline 2, duplicate 3, snooze H) and J/K movement (https://linear.app/docs/triage, https://linear.app/docs/inbox). Copy that for "shortlist / reject / park / watch".
2. Latency is a feature. Superhuman treats 100 ms as the maximum and aims under 50 ms, using local data, prefetch, minimal animation and a Cmd+K palette (https://blog.superhuman.com/superhuman-is-built-for-speed/). The console should keep candidates in a local store and render from it.
3. Every score has a visible breakdown: per-factor points in plain sentences, ordered by impact, with "not enough data" instead of a grade when evidence is thin (https://jsrothwell.github.io/Sitka/patterns/score-explainer/). Of three explanation views tested in one study, the per-factor contribution table was rated helpful in about 91% of cases, far above the others (https://ar5iv.labs.arxiv.org/html/2103.02071).
4. The purchase approval is a "decision packet", not a confirm dialog: exact action, price and fees, evidence with freshness, risk, alternatives, expiry, revalidation at execution (https://edilec.com/blog/ai-11018/approval-screens-high-risk-agent-actions/). Real money is capped at under $100, so show the budget remaining on that screen.
5. Agent work lives in a background-run tray with a small status set (queued, running, waiting for you, blocked, done, failed) and an action/tool trace, not a chat scroll (https://alitajer.com/blog/agentic-ux-patterns, https://www.zspace.in/blogs/background-ai-agent-ux).
6. Anti-slop is a written spec, not a vibe. Keep a DESIGN.md plus a PRODUCT.md, and run a slop detector (Impeccable lists 62 rules) in CI (https://impeccable.style/anti-patterns). The owner's own bookmarks point the same way (ids 25, 1259, 1176, 784).
7. Domain portfolio trackers already exist (DNventory, TLDTrack, Unifydom, Owndle, Sourdough). A portfolio screen is table stakes for "investors", not a differentiator. The differentiator the UI can carry is the explainable discovery-to-approval flow (section 4).
8. Numbers need tabular figures, fixed decimals, signed changes and colour never used alone (https://www.dixi.agency/blog/investment-dashboard-design). Domain names are the main data, so give them their own typographic treatment.
9. The bookmark corpus is rich on "AI design skills" and thin on domains/naming. The owner's bookmarks do not settle the target-user question; they only show interest in SEO-led and directory-style side projects (section 2).
10. Avoid the "generate everything with AI and ship" look: no purple gradients, glass, side-stripe cards, gradient text, icon tiles above headings, card-in-card, or Inter-by-default (list in section 6).

---

## 1. What the owner's bookmarks say (UI/UX)

Search method: Kosha `hybrid ... top 40 | head 20-30` across: anti-slop UI, typography, dashboard/data tables, agent UI/generative UI, shadcn and design systems, colour, animation, landing pages, design.md/frontend skills, keyboard/command palette, finance dashboards. Item ids below are Kosha ids; URLs are the X status URLs from Kosha.

### 1.1 Anti-slop and "taste" for coding agents (the densest cluster)

| Id | Author | What it says | URL |
|---|---|---|---|
| 25 | @MengTo | His list of UI skills "that give your agent real taste": Impeccable (critique, audit, polish; "anti-slop page is really good"), Emil Kowalski's skills, his own skills repo, Stageshow, Open Design, Solid Glass | https://x.com/MengTo/status/2122984275566076395 |
| 1259 | @petergyang | Models went from "purple slop" to a recognisable "Claude look". Fix: keep a design.md with guidelines for colour and typography; seed it from Mobbin's MCP or a design.md library | https://x.com/petergyang/status/2082519030859264086 |
| 784 | @theShaneLevine | Constraint system that gets clean UI out of models: 8px base grid, strict 24px padding, one corner radius, two font families max (Inter + serif), 2-3 weights max because "models overindex on too many weights", start from great references | https://x.com/theShaneLevine/status/2096385543042912300 |
| 830 | @lennysan quoting Anshu Chimala (ex-Apple) | 8 techniques: seed strings for variety, ambitious prompts, subagent feedback loops, image generation, cut elements that add no value, remove AI tells, rewrite copy by hand | https://x.com/lennysan/status/2094821687590375802 |
| 2417 | @MengTo | GPT-5.1 UI notes: less purple and floating gradient blobs, still defaults to Inter, struggles with squeezed elements (use flex-none); pair fonts deliberately (Geist, Bricolage, Space Grotesk) | https://x.com/MengTo/status/1989933322185970007 |
| 1518 | @aaayandev | "Slop.md": a very large .md that lists common AI slop patterns to prevent them (a guideline, not a site maker) | https://x.com/aaayandev/status/ (id 1518 in Kosha) |
| 1176 | @Manixh02 | Taste Skill: open-source skill that stops "generic frontend slop" across Claude Code, Codex, Cursor | https://x.com/Manixh02/status/2085535612548129207 |
| 1108 | @jakubkrehel | `/interface-review` skill reviewing UI, typography, layout, colour, writing, accessibility | https://x.com/jakubkrehel/status/2087200943729164298 |
| 131 | @emilkowalski | `/gestures` skill: rubber banding, velocity-aware drags, momentum (from Sonner and Vaul) | https://x.com/emilkowalski/status/ (id 131) |
| 1516 | @dhruvtwt_ | Top skills from ui-skills.com: emil-design-eng, make-interfaces-feel-better, 12-principles-of-animation, fixing-accessibility, shadcn | https://x.com/dhruvtwt_/status/ (id 1516) |
| 1911 | @OpenAIDevs | "Better frontend output starts with tighter constraints, visual references, and real content" (GPT-5.4 guide) | https://x.com/OpenAIDevs/status/2035113405263355950 |
| 1821 | @stitchbygoogle | Open draft spec for DESIGN.md so agents know what a colour is for and can validate against WCAG | https://x.com/stitchbygoogle/status/ (id 1821) |
| 885 | @vercel | Vercel's agents use a design.md to build on-brand pages, shaped via an eval harness | https://x.com/vercel/status/ (id 885) |
| 999 | @shl | Tastelint: agent that runs on every PR and returns design feedback | https://x.com/shl/status/ (id 999) |
| 1774 | @abouelatta_ali | Lazyweb: free MCP with 257k+ app/web screens as reference for agents | https://x.com/abouelatta_ali/status/ (id 1774) |
| 42 | @Dionisselamii | Resource list: Mobbin, land-book, godly, 60fps.design, reactbits, magicui, Fontshare, Realtime Colors, Lucide | https://x.com/Dionisselamii/status/ (id 42) |
| 2653 | @UiSavior | Inspiration sites: curated.design, onepagelove, component.gallery, appmotion.design, mobbin, rebrand.gallery | https://x.com/UiSavior/status/ (id 2653) |

(For items where I wrote "id N" instead of a full status number, Kosha did not return the long id in my queries; use `where id:N | show url` to get it. I did not invent the numbers.)

**Concrete, usable advice extracted:**
- Write a design file first (colour roles, type scale, radii, spacing), then constrain the agent to it. Sources: ids 1259, 784, 1821.
- Cap the system: one grid unit, one radius, two font families, 2-3 weights (id 784).
- Give the model real content and references, not lorem ipsum (id 1911).
- Add a review pass: an interface-review or taste-lint skill on every change (ids 1108, 999, 25).
- Remove AI tells and rewrite copy by hand (id 830).
- Models still default to Inter (id 2417), so name the font explicitly.

### 1.2 Typography, colour, motion, components
- Premium feel comes from hierarchy, negative letter-spacing on large text, skeletons over spinners, useful empty states and helpful errors (id 3807, @saulsharma, mobile-focused but the list transfers).
- shadcn/create lets you pick component library, icons, base colour, theme and fonts "and build something that doesn't look like everything else" (id 2199, https://x.com/shadcn/status/). This answers the "shadcn alternatives" question: the owner can stay on shadcn/ui, but must customise it (radius, font, base colour, icons) before it is theirs. Base UI as the primitive layer is also in use (prfct design system, https://www.prfct.dev/docs/foundations/typography, says it is built on shadcn, Base UI and Tailwind).
- Colour palette helpers bookmarked: happyhues (id 2448), colormagic (id 4211), realtimecolors (id 42).
- Motion: ids 2739 (Lovable animation tips), 131 (gestures). For a triage tool keep motion minimal (see section 3).

### 1.3 Dashboards, data tables, finance UI
- Bookmarks here are mostly RAG-over-tables, not UI. UI-relevant: Wealthfolio's investment-income dashboard built with v0 + Cursor (id 4939, @_afadil), an open-source financial agent with generative-UI price charts (ids 5727, 5728, @virattt), and a bento dashboard prompt (id 2218). Treat these as examples, not guidance.

### 1.4 Agent UI
- Ambient agents and "human on the loop": observe after the fact, ask for help, build trust (id 5148, @hwchase17; blog https://blog.langchain.dev/ux-for-agents-part-2-ambient/).
- Inline context of what the agent changed, live (id 4266, @JiquanNgiam: agent edits a Google Sheet and you see the cell update in place).
- Tinder-style swipe for evaluating agent traces, "so many UX innovations have not happened yet" (id 836, @htahir111, https://kitaru.ai/).
- Long essay on UI/UX of generative AI products (Notion, Replit, Figma, LangChain, Perplexity, Cursor, Ramp, Exa) (id 3967, @itsandrewgao). I did not read the full essay.
- Visual plan skill to make plan mode scannable (id 1632, @Steve8708).

### 1.5 LinkedIn bookmarks
A `domain:linkedin.com` filter only matched X posts that link to LinkedIn. LinkedIn-sourced items that surfaced (ids 8498, 8134, 8155) were about LlamaIndex/RAG and a Next.js starter kit, not design. I found no LinkedIn design-tip bookmarks. Not verified whether the 833 LinkedIn items have more under other terms.

## 2. Bookmarks on domains, naming, branding, SEO, side projects

| Id | Author | Relevance | URL |
|---|---|---|---|
| 829 | @johnrush | SEO checklist incl. domain rules: use .com/.org/.dev/.ai/.io, keyword-like names, max 14 letters, no hyphens or underscores, one topic per domain, pick www or non-www; over 1B impressions claimed (self-reported) | https://x.com/johnrush/status/2095014127421067321 |
| 3211 | @johnrush | "Money printer": found keyword in Google Keyword Planner, bought a $9 domain, built a directory; claims 15k organic visits/month and $1,204 ad revenue (self-reported, one case) | https://x.com/johnrush/status/ (id 3211) |
| 1555 | @vanvster | Viral story: "$12 domain sold for $11,000 in 17 days" found with a Claude scraper. Unverified and shaped like engagement bait (asks readers to comment "SIGNAL"). Do not use as evidence | https://x.com/vanvster/status/2073864788271395325 |
| 485 | @BraydenWilmoth | Cloudflare `cf` agentic CLI; "even buying a domain is incredibly simple"; link to launch post https://blog.cloudflare.com/cloudflare-cf-cli-launch/ (not fetched). Relevant to the registrar/API research track | https://x.com/BraydenWilmoth/status/2104593590307479829 |
| 4454 | @imrat | Cloudflare Radar TLD ranking by email volume; .ai doing well (2024 post) | https://x.com/imrat/status/1839660500294009157 |
| 2657 | @mehrab_build | 27 free launchpads/directories for backlinks | https://x.com/mehrab_build/status/1970803835326394522 |
| 4174, 3129, 4448 | various | Lists of subreddits and Product Hunt alternatives for launching | ids only |
| 3453, 4988 | @gregisenberg | Startup advice lists | ids only |
| 1918 | @anvisha | Moda, "design agent with taste", free brand designs (a possible competitor/inspiration for naming plus branding) | https://x.com/anvisha/status/ (id 1918) |
| 3827 | @nutlope | Free open-source logo generator (naming-adjacent) | https://x.com/nutlope/status/ (id 3827) |

Reading: the owner's saved interest is SEO-led directories, side-project launches and naming/branding tooling more than domain investing as such. That slightly favours "founders/builders naming a project" as a first persona, but it is weak evidence (a handful of posts). The persona decision needs the Reddit and competitor tracks.

## 3. Interface patterns from web research

### 3.1 (a) Reviewing and triaging hundreds of ranked candidates
- Single-key decisions, J/K movement, snooze with auto-return, duplicate merge: Linear Triage and Inbox (https://linear.app/docs/triage, https://linear.app/docs/inbox).
- Cmd+K command palette that shows each action's shortcut, hover hints, shortcut hints shown after mouse use, split inbox, undo, "select all from here" (https://blog.superhuman.com/superhuman-is-built-for-speed/, https://toddgoldberg.com/posts/superhuman-of-x-startups.html).
- Review Center pattern: queue sorted by risk, one item at a time, Approve/Edit/Reject/Skip on single keys (https://www.affectui.com/guides/human-in-the-loop-ui).
- Domain-specific precedents: ExpiredDomains.net has saved searches with an "only new domains" toggle, a watchlist (star, cap 20,000), a "dislike" mark that highlights but does not hide, and a column manager (https://www.expireddomains.net/article/introduction-to-the-member-area-15109.html). Its own docs warn values change fast and should be re-validated before buying. That implies a per-candidate "last verified" timestamp and a re-check before purchase.
- Atom.com Search 2.0 added Must Include / Must Exclude filters and concept-based search ("dating" finds "Spark", "Heart") (https://www.atom.com/blog/introducing-search-2-0-a-more-refined-and-precise-search-experience-beta/). Useful model for the filter bar.
- Tables (NN/g, Primer, PatternFly): human-readable first column (the name), columns ordered by importance, visible active-filter state, sticky header and first column, hide/reorder columns with visible state, one primary row action plus overflow, keep position after an action, comparison view with items as columns and parameters as a sticky left column (https://www.nngroup.com/articles/data-tables/, https://primer.github.io/design/components/data-table/, https://www.patternfly.org/components/table/design-guidelines/, https://www.utkarshdesign.com/guides/data-table-design).
- Density: compact rows about 32-36 px for scanning many rows, 48-56 px for read-and-act (author says these are working defaults, not standards) (https://www.utkarshdesign.com/guides/data-table-design). Offer two densities (https://www.dixi.agency/blog/investment-dashboard-design).
- Explainable scores: badge in the row, click opens per-dimension points, sources, inferred mark and confidence; band as a word, never colour alone (https://docs.nasaqui.com/components/score-explainer, https://designme.dev/components/score-breakdown.md). Show the top 10 factors by default with "show all" (Sibyl study, https://ar5iv.labs.arxiv.org/html/2103.02071).
- Keyboard grid access: WAI-ARIA grid pattern, virtualised rows, stable layout while data loads (https://www.dixi.agency/blog/investment-dashboard-design).

### 3.2 (b) Long-running agent work and approval gates
- Status vocabulary: queued, planning, running, waiting for approval, blocked, paused, completed, failed; avoid "thinking" animations; pause, stop and take-over are different controls (https://alitajer.com/blog/agentic-ux-patterns).
- Background-run tray with step counts ("3 of 8"), notifications that say what finished and whether action is needed, run history with replay (https://www.aydesign.ai/blog/ai-orchestration-ui-patterns-2026, https://www.zspace.in/blogs/background-ai-agent-ux).
- Batch questions so the agent stops once, not three times; safe default is "do not act" for consequential steps; results open on a summary with "182 of 200 done, 18 need review" (https://www.zspace.in/blogs/background-ai-agent-ux).
- Resumption summary for returning users: original intent, decisions made, status and cost, and what happens if you do nothing (https://www.uxtigers.com/post/slow-ai).
- Four gate types by consequence: notify, confirm, draft, mandatory review. Mistake to avoid: a confirm click on something the user cannot evaluate. Capture every correction. Earn autonomy; never assume it (https://github.com/microsoft/ai-agent-runbooks/blob/main/02-patterns/Human-in-the-Loop-Review-and-Approval/Human-in-the-Loop-Review-and-Approval.md).
- Force articulation only at high-stakes gates; friction on every action causes fatigue (https://edgar.design/blog/designing-oversight-ui-for-ai-agents-dashboards-escalation-and-control-boundaries).
- Decision packet fields: action, delta, authority, evidence with freshness, risk, alternatives, execution/expiry; approval and execution are separate states; invalidate approval if material values change; avoid preselected approve and countdown pressure (https://edilec.com/blog/ai-11018/approval-screens-high-risk-agent-actions/).
- Taxonomy of six agency patterns incl. Human Intervention Gate and Agency Withdrawal (https://dl.acm.org/doi/10.1145/3776591.3832499).
- Several of these are practitioner blogs of uneven authority (some are marketing for design agencies). The consensus across them is what I rely on, not any single claim.

### 3.3 (c) Dashboards for a small investment portfolio
- One question per screen; rank data instead of hiding it; use size and weight rather than boxes and borders; layers (row, hover, detail page) (https://www.dixi.agency/blog/investment-dashboard-design).
- Tabular figures (`font-variant-numeric: tabular-nums`), right-aligned numbers, fixed decimals per data type, always-signed changes with a true minus, dash for missing data not 0 (https://www.dixi.agency/blog/investment-dashboard-design).
- Colour only for signal and never alone; WCAG 1.4.1 and 1.4.11 (https://maniruzzamanjubayer.com/blog/financial-dashboard-design, https://violaui.com/blog/fintech-dashboard-charts-figma).
- Layout order: balance and trend, then what is inside, then holdings table, trading detail on a separate screen; make totals agree across chart, card and table; bars start at zero; always show the period (https://violaui.com/blog/fintech-dashboard-charts-figma).
- Domain-specific fields: acquisition cost, renewal cost kept separate from estimates, low/base/high value range, retail vs wholesale estimates with confidence reasons, review queue for renewals and locks (https://help.dnventory.com/); renewal costs by month, valuations, CSV export (https://www.tldtrack.com/domain-investment); drop/keep/list recommendation per domain (https://owndle.com/domain-portfolio-tracker); cost basis, lifecycle stage and P&L across registrars (https://sourdough.ai/vs/registrar-dashboard-vs-portfolio-tracker); sell-through-rate scenarios 0.5% / 1% / 2% (https://appraise.net/help?article=&category=portfolio-analyzer). These are vendor claims; I did not test them. Sell-through rates are from one appraiser's help page and are not a verified industry figure.
- Privacy toggle that masks amounts, focus mode, shared period selector: Wealthfolio (https://wealthfolio.app/docs/guide/dashboards/).

## 4. Real products worth studying (5-8)

| Product | Study it for | Source |
|---|---|---|
| Linear (Triage, Inbox) | Single-key accept/decline/duplicate/snooze, J/K, snooze that returns on new activity, rules that act before a human sees an item | https://linear.app/docs/triage |
| Superhuman | Sub-100 ms feel, Cmd+K showing shortcuts, teaching shortcuts inline, split inbox, undo | https://blog.superhuman.com/superhuman-is-built-for-speed/ |
| ExpiredDomains.net | The incumbent for the owner's "dropped names" source: dense filters, saved searches, watchlist, dislike mark, column manager. Study the density and what to leave out (it needs a filter before listing and some "expired" names are not) | https://www.expireddomains.net/article/introduction-to-the-member-area-15109.html |
| Atom.com | Concept search plus include/exclude filters in a marketplace; its seller portal is criticised on Trustpilot for opening a new window on every click, a thing to avoid | https://www.atom.com/blog/introducing-search-2-0-a-more-refined-and-precise-search-experience-beta/, https://www.trustpilot.com/review/atom.com |
| Wealthfolio (9,733 GitHub stars, updated 2026-11-24, per the GitHub search) | A local-first portfolio dashboard built on shadcn/ui and Tailwind; privacy toggle, missing values as a dash, shared period selector | https://github.com/wealthfolio/wealthfolio |
| Koyfin | Financial table density, shared number-format tokens, dark surfaces with one accent blue and green/red only for moves (as described by a third party; I did not open Koyfin) | https://www.dixi.agency/blog/investment-dashboard-design |
| DNventory / TLDTrack | Domain-portfolio feature set and where cost, estimate and evidence stay visibly separate. Direct competitors for the "portfolio" screen | https://help.dnventory.com/, https://www.tldtrack.com/domain-investment |
| Vercel Geist design system | A public, typed token and typography system (Geist Sans, Geist Mono; labels for tabular numbers) to copy the structure of, even if the look is swapped | https://vercel.com/geist/typography |

I could not confirm how Cursor's or Devin's agent tray looks; the tray pattern is cited from a blog (https://www.aydesign.ai/blog/ai-orchestration-ui-patterns-2026), not from product pages.

## 5. Design brief for the Namesmith console

Positioning: a calm, fast, evidence-first workbench. Closer to Linear plus a finance terminal than to a chat app or a SaaS landing page.

**Layout.** Slim left rail (Campaigns, Queue, Compare, Runs, Portfolio, Budget), a main list, and a right detail pane that opens on selection. Top bar: global Cmd+K, budget remaining, run status chip. No hero cards. Desktop first; the approval screen must also work on a phone because purchases may be approved away from the desk (my judgment).

**Key screens.**
1. Queue (home). Ranked candidates, compact rows. Columns: name (largest, first), score, price/source, verified-at, flags. Filter chips with visible active state. Keys: J/K, 1 shortlist, 2 reject, H park, S watch, C add to compare, Enter detail, Z undo. Position preserved after each action.
2. Candidate detail. Score as a number with band word; breakdown by factor in sentences with points; evidence links with timestamps; "not enough data" state; availability and price re-check button; history of agent notes.
3. Compare tray. Up to 4 names as columns, factors as a sticky left column.
4. Approval gate (the only path to spending). Decision packet: exact domain, registrar, price, fees, renewal price, budget before and after, evidence and freshness, risks, alternatives (defer, edit, reject). Short free-text reason required here only. Approval expires and is revalidated at execution; approval and purchase are separate states.
5. Runs tray. Persistent panel listing agent runs with the status vocabulary above, step count, cost so far, last update; click opens the action/tool trace; Pause, Stop and Take over are separate; "waiting for you" items collect into one batched question.
6. Portfolio. Owned names: acquisition cost, renewal date and cost, listing status, asking price, low/base/high value; totals agree with the table. Keep it plain; it is not the product's differentiator (section 4).
7. Budget. A simple ledger of the under-$100 cap with a hard stop.
8. Campaign setup. Goal, constraints, sources, budget, what the agent may do alone (default: nothing that spends).

**Type.** Two families maximum, 2-3 weights, tabular figures on every number. Domain names are the hero data: set them in a mono or a distinctive grotesque, larger than surrounding text. Impeccable flags Inter and Geist as overused defaults (https://impeccable.style/anti-patterns) while shadcn and Vercel's own system use Geist. My suggestion: try three pairings in a one-day type spike (for example a mono for names and a non-Inter sans for UI) and pick by reading real candidate lists. Decision for the owner; not verified which fonts best suit.

**Colour.** Neutral background, one accent, defined as tokens (DESIGN.md). Green and red only for gain/loss and pass/fail, always with a sign, icon or word. Separate token values for dark mode. Contrast 4.5:1 for small text (https://www.dixi.agency/blog/investment-dashboard-design). Budget state uses the accent, not red, until near the cap.

**Density.** Compact 32-36 px default for the queue, comfortable 48 px as a setting, one density per table.

**Motion.** Under 150 ms, only for state continuity (row leaves, next row rises). No bounce or wiggle. Respect reduced motion.

**Process guards (from the bookmarks).** Write DESIGN.md and PRODUCT.md before the first screen; give agents real candidate data, not lorem ipsum; run an Impeccable-style detector and an interface-review skill on every UI change; hand-write all microcopy.

## 6. Things to avoid

- Purple/cyan gradients, gradient text, glow, glassmorphism, radial halos, decorative grid backgrounds (https://impeccable.style/anti-patterns).
- Side-stripe accent cards, cards inside cards, hairline border plus wide shadow, extreme radii (same source).
- Icon tile above a heading, badge or small label above the headline, italic serif display headline, oversized hero (same source).
- Inter or Geist chosen by default; one font used for everything without hierarchy (same source).
- A chat window as the main surface, "thinking" animations, fake progress percentages (https://alitajer.com/blog/agentic-ux-patterns, https://www.uxtigers.com/post/slow-ai).
- A one-click Approve that is the most prominent control, preselected approval, countdown pressure (https://edilec.com/blog/ai-11018/approval-screens-high-risk-agent-actions/, https://wearenotch.com/blog/agentic-experience-design-control-patterns/).
- Confidence scores with no evidence; letter grades with no signals (https://jsrothwell.github.io/Sitka/patterns/score-explainer/).
- Colour as the only signal; 0 shown for missing data; chart totals that differ from card totals; bars not starting at zero (https://violaui.com/blog/fintech-dashboard-charts-figma).
- Opening a new window on every click (Atom seller portal complaint, https://www.trustpilot.com/review/atom.com).
- Modals for settings that deserve a page (Impeccable "modal abuse", same catalog).
- Treating the viral "$12 to $11,000" story as evidence of market size (id 1555; unverified).

## 7. Gaps and unverified items
- Exa's main MCP hit its free rate limit mid-run; the second Exa server was used for search and the main one for page fetches. Several blog sources are low-authority practitioner posts.
- Two bookmark URLs were reconstructed from the Kosha id because the long status id was not shown; use Kosha `show url` to get them.
- Lenny's article by Anshu Chimala is paywalled after the first sections; I read only the opening and the seed-string technique (https://www.lennysnewsletter.com/p/how-to-turn-your-ai-into-a-world).
- I did not open Koyfin, Linear's product UI, Cursor or Devin themselves.
- No user research with domain investors was done; "target user" cannot be settled from UI evidence.

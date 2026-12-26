"""Screen the r/Domains corpus with TypeSafe Jev: one request per post/comment, all questions at once.

Results go to the `jev` table in research/data/corpus.sqlite. Resumable (skips ids already scored)
and stops before the cumulative spend passes --cap dollars.

    uv run --with httpx python research/scripts/jev_screen.py --limit 50      # test
    uv run --with httpx python research/scripts/jev_screen.py                 # whole corpus
"""
import argparse, asyncio, pathlib, re, sqlite3, sys, time
import httpx

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "corpus.sqlite"
KEY_FILE = ROOT.parent / "namesmith_api_keys.txt"
API = "https://api.typesafe.ai/v1/systemone"
MODEL = "jev-1.14.0"  # pinned so thresholds stay comparable across the run
PRICE_PER_TOKEN = 0.042 / 1e6
MAX_CHARS = 3000  # per-item text sent to Jev

# All question wording lives here. One judgment per question; a high value always means yes.
NOULS = {
    "pain": "Does the author describe a concrete problem or frustration they personally have with buying, selling, valuing, managing or transferring domain names?",
    "registrar_complaint": "Does the author complain about a specific registrar, marketplace or hosting company?",
    "tool": "Does the text recommend or review a specific tool or data service for domain research, valuation, drop catching, bulk availability checking or portfolio management?",
    "valuation": "Does the text explain what makes a domain name valuable or worthless, or how to estimate its price?",
    "strategy": "Does the text give practical advice or first-hand experience about making money by investing in domain names?",
    "sale_report": "Does the text report an actual completed domain sale or purchase and state the price paid?",
    "selling": "Does the text explain how to find buyers for a domain name or how to sell one?",
    "naming": "Is the author choosing, or asking for help choosing, a domain name or extension for their own business or project?",
    "wish": "Does the author ask whether a tool exists for a task, or wish that such a tool existed?",
    "builder": "Is the author announcing or promoting a tool, app or service that they built themselves?",
    "scam_legal": "Is the text about a scam, fraud, trademark dispute or UDRP case involving domain names?",
    "automation": "Does the text discuss APIs, scripts, bots, bulk data or automation for domain names?",
    "ai": "Does the text discuss using AI or language models for anything related to domain names?",
}
QUALITY = {
    "type": "score",
    "instructions": "How informative is `text` for someone learning the domain name business?",
    "criteria": [
        "No information: an advertisement, a sale listing, a joke, thanks, or a one-line reaction",
        "A short opinion or answer with little reasoning behind it",
        "A useful answer with specific reasoning, numbers or named tools",
        "A detailed explanation from experience that teaches how something works",
    ],
}
QUESTIONS = {k: {"type": "noul", "instructions": v} for k, v in NOULS.items()} | {"quality": QUALITY}
COLS = list(NOULS) + ["quality", "quality_conf"]

# What gets screened: live text of some substance, not bot comments, not sale-listing posts.
ELIGIBLE = """
  select i.id, i.kind, i.title, i.text, i.flair, p.title
  from items i left join items p on p.id = 'p_' || i.post_id and i.kind = 'c'
  where i.dead = 0 and length(i.text) + length(coalesce(i.title, '')) >= 80
    and coalesce(i.author, '') != 'AutoModerator'
    and not (i.kind = 'p' and lower(coalesce(i.flair, '')) like '%sale%')
    and i.id not in (select id from jev)
"""


def api_key() -> str:
    for line in KEY_FILE.read_text().splitlines():
        if "typesafe" in line.lower():
            return re.split(r"[:=]", line, maxsplit=1)[1].strip()
    sys.exit("no TypeSafe key in " + str(KEY_FILE))


def state_for(kind, title, text, flair, thread_title):
    if kind == "p":
        s = {"kind": "reddit post in r/Domains", "title": title, "text": text[:MAX_CHARS]}
        if flair:
            s["flair"] = flair
    else:
        s = {"kind": "reddit comment in r/Domains", "thread_title": thread_title or "", "text": text[:MAX_CHARS]}
    return s


async def score_one(client, sem, row):
    id_, kind, title, text, flair, thread_title = row
    body = {"model": MODEL, "state": state_for(kind, title, text, flair, thread_title), "questions": QUESTIONS}
    async with sem:
        for attempt in range(8):
            try:
                r = await client.post(API, json=body)
            except httpx.HTTPError:
                await asyncio.sleep(2 ** attempt)
                continue
            if r.status_code == 200:
                d = r.json()
                a = d["answers"]
                vals = [a[k]["noul"] for k in NOULS] + [a["quality"]["score"], a["quality"]["confidence"]]
                return id_, vals, d["usage"]["input_tokens"]
            if r.status_code in (429, 500, 502, 503, 504):
                await asyncio.sleep(float(r.headers.get("retry-after", 2 ** attempt)))
                continue
            # A failed call is an error, never an answer: record nothing and report it.
            print("ERR", id_, r.status_code, r.text[:200], flush=True)
            return None
    print("ERR", id_, "gave up after retries", flush=True)
    return None


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--concurrency", type=int, default=16)
    ap.add_argument("--cap", type=float, default=6.0, help="stop before cumulative spend passes this many dollars")
    args = ap.parse_args()

    db = sqlite3.connect(DB)
    db.execute(f"create table if not exists jev(id text primary key, {', '.join(c + ' real' for c in COLS)}, tokens integer)")
    q = ELIGIBLE + (" order by random() limit %d" % args.limit if args.limit else "")
    rows = db.execute(q).fetchall()
    spent = (db.execute("select coalesce(sum(tokens), 0) from jev").fetchone()[0]) * PRICE_PER_TOKEN
    print(f"{len(rows)} items to score; spent so far ${spent:.3f}; cap ${args.cap}", flush=True)

    sem = asyncio.Semaphore(args.concurrency)
    t0, done = time.time(), 0
    async with httpx.AsyncClient(headers={"Authorization": "Bearer " + api_key()}, timeout=60) as client:
        for start in range(0, len(rows), 500):
            if spent >= args.cap - 0.05:
                print("stopping: spend cap reached", flush=True)
                break
            results = await asyncio.gather(*(score_one(client, sem, r) for r in rows[start:start + 500]))
            ok = [r for r in results if r]
            db.executemany(f"insert or replace into jev values(?, {', '.join('?' * len(COLS))}, ?)",
                           [(i, *v, t) for i, v, t in ok])
            db.commit()
            spent += sum(t for _, _, t in ok) * PRICE_PER_TOKEN
            done += len(ok)
            print(f"{done}/{len(rows)} scored, ${spent:.3f} total, {done / (time.time() - t0):.1f}/s", flush=True)


if __name__ == "__main__":
    asyncio.run(main())

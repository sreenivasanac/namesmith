"""Merge the agents' evidence_*.jsonl into an `evidence` table and write a text-free digest (ids, why, links)."""
import json, pathlib, sqlite3, collections
R = pathlib.Path(__file__).resolve().parent.parent
db = sqlite3.connect(R / "data" / "corpus.sqlite")
db.executescript("drop table if exists evidence; create table evidence(id text, track text, topic text, why text, primary key(id, track));")
bad = 0
for f in sorted((R / "findings").glob("evidence_*.jsonl")):
    track = f.stem.replace("evidence_", "")
    for line in f.read_text().splitlines():
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            bad += 1; continue
        if db.execute("select 1 from items where id=?", (d["id"],)).fetchone():
            db.execute("insert or replace into evidence values(?,?,?,?)", (d["id"], track, d.get("topic", ""), d.get("why", "")))
        else:
            bad += 1
db.execute("""create view if not exists evidence_full as
  select e.track, e.topic, e.why, i.kind, i.title, i.text, i.score, date(i.ts,'unixepoch') day, i.permalink, j.*
  from evidence e join items i using(id) left join jev j using(id)""")
db.commit()
rows = db.execute("select e.track, e.topic, e.why, i.permalink, strftime('%Y',i.ts,'unixepoch'), e.id from evidence e join items i using(id) order by e.track, e.topic, i.ts desc").fetchall()
by = collections.defaultdict(lambda: collections.defaultdict(list))
for t, topic, why, link, y, id_ in rows:
    by[t][topic].append((why, link, y, id_))
out = ["# Reddit evidence digest (r/Domains)", "",
       f"{len(rows)} posts and comments saved by the research agents as most useful to the project. This file holds only ids, links and a one-line reason; the text and Jev scores are in `research/data/corpus.sqlite` (tables `evidence`, `items`, `jev`; view `evidence_full`), which stays on this machine.", ""]
for t in by:
    out += [f"## {t} ({sum(len(v) for v in by[t].values())})", ""]
    for topic, items in by[t].items():
        out.append(f"**{topic}**")
        out += [f"- {why} [{id_}, {y}]({link})" for why, link, y, id_ in items]
        out.append("")
(R.parent / "docs" / "research" / "reddit_evidence_digest.md").write_text("\n".join(out))
print(len(rows), "evidence rows;", bad, "skipped;", {t: sum(len(v) for v in by[t].values()) for t in by})

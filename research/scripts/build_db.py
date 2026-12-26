"""Load the trimmed r/Domains export into a local SQLite working DB (research/data/corpus.sqlite)."""
import gzip, json, sqlite3, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
db = sqlite3.connect(D / "corpus.sqlite")
db.executescript("""
drop table if exists items;
create table items(id text primary key, kind text, post_id text, parent_id text, title text, text text,
  author text, ts integer, score integer, nc integer, flair text, permalink text, url text, dead integer);
""")
rows = []
for line in gzip.open(D / "r_domains_export.jsonl.gz", "rt", encoding="utf-8"):
    r = json.loads(line)
    kind = "c" if r.get("c") else "p"
    text = (r.get("text") or "").strip()
    dead = int(bool(r["del"] or r["rem"]) or text in ("[deleted]", "[removed]"))
    rows.append((("c_" if kind == "c" else "p_") + r["id"], kind, r.get("post_id") or r["id"], r.get("parent_id"),
                 r.get("title"), text, r["author"], r["ts"], r["score"], r.get("nc"), r.get("flair"),
                 r["permalink"], r.get("url"), dead))
db.executemany("insert or replace into items values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
db.execute("create index items_post on items(post_id)")
db.commit()
for q in ["select kind,count(*),sum(dead),avg(length(text)),sum(length(text)+length(coalesce(title,''))) from items group by kind",
          "select kind,count(*) from items where dead=0 and length(text)+length(coalesce(title,''))>=80 group by kind",
          "select strftime('%Y',ts,'unixepoch') y,count(*) from items group by y"]:
    print(db.execute(q).fetchall())

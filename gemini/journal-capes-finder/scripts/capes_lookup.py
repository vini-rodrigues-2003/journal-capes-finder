#!/usr/bin/env python3
"""Deterministic helper for the journal-capes-finder skill.

Reads the four CAPES agreement lists in ../references/data/*.md and offers:

  check       verify whether journals (by name or ISSN) are covered by CAPES
  candidates  rank covered journals against manuscript keywords + title + abstract
  search      list covered journals whose title/areas contain all given terms
  stats       show how many journals each list holds

The ranking in `candidates` is lexical (IDF-weighted word overlap against journal
titles and subject areas). It only proposes candidates. Scope fit, selectivity and
metrics must still be judged and verified by the caller (see SKILL.md).
Standard library only. Python 3.8+.
"""
import argparse, difflib, json, math, os, re, sys, unicodedata
from collections import Counter

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "data")
SPLIT = re.compile(r"(?<!\\)\|")
FILES = {  # file -> (publisher, column map)
    "elsevier.md": ("Elsevier", {"title": 1, "issn": [2], "areas": [3]}),
    "wiley.md": ("Wiley", {"title": 1, "issn": [2], "areas": [3, 4]}),
    "springer_nature.md": ("Springer Nature", {"title": 2, "issn": [3], "areas": [5, 6], "id": 1, "model": 7}),
    "acm.md": ("ACM", {"title": 1, "issn": [2, 3], "areas": []}),
}
STOP = set("""a an and are as at be been but by can for from has have in into is it its of on or our that the their
this to was we were with which who not than then these those such using used use based study studies results result
conclusion conclusions background methods method objective objectives aim aims purpose among between across after before
during within without patients patient data analysis analyses paper research new novel approach however also may might
can could would should one two three first second high low higher lower compared associated associations association
journal journals international review reviews annals letters acta applied current advances progress reports report
research science sciences""".split())


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def stem(w):
    for suf in ("ies", "es", "s"):
        if w.endswith(suf) and len(w) > len(suf) + 3:
            w = w[: -len(suf)] + ("y" if suf == "ies" else "")
            break
    return w[:7]  # crude prefix stem: education/educational, repository/repositories


def tokens(s):
    return [stem(w) for w in norm(s).split() if len(w) > 2 and w not in STOP and not w.isdigit()]


def load():
    rows = []
    for fn, (pub, cm) in FILES.items():
        path = os.path.join(DATA, fn)
        if not os.path.exists(path):
            sys.exit("Missing data file: %s" % path)
        eligible = True
        for line in open(path, encoding="utf-8"):
            line = line.rstrip("\n")
            if line.startswith("## "):
                eligible = "not eligible" not in line.lower()
            if not (line.startswith("| ") and re.match(r"\| \d", line)):
                continue
            c = [x.strip() for x in SPLIT.split(line)[1:-1]]
            rows.append({
                "publisher": pub,
                "title": c[cm["title"]].replace("\\|", "|"),
                "issn": [c[i] for i in cm["issn"] if i < len(c) and c[i]],
                "areas": [c[i] for i in cm["areas"] if i < len(c) and c[i]],
                "eligible": eligible,
                "model": c[cm["model"]] if "model" in cm else None,
                "id": c[cm["id"]] if "id" in cm else None,
            })
    return rows


def fmt(r):
    flag = "ELIGIBLE" if r["eligible"] else "NOT ELIGIBLE (read-only)"
    extra = " | model: %s" % r["model"] if r["model"] else ""
    return "%s | %s | ISSN %s | %s%s | areas: %s" % (
        r["publisher"], r["title"], "/".join(r["issn"]) or "n/a", flag, extra, "; ".join(r["areas"]) or "n/a")


def cmd_check(a, rows):
    by_title = {}
    by_issn = {}
    for r in rows:
        by_title.setdefault(norm(r["title"]), []).append(r)
        for i in r["issn"]:
            by_issn.setdefault(i.replace("-", "").lower(), []).append(r)
    titles = list(by_title)
    out = []
    for q in a.names:
        key = q.replace("-", "").lower()
        hit, how = [], None
        if key in by_issn:
            hit, how = by_issn[key], "issn"
        elif norm(q) in by_title:
            hit, how = by_title[norm(q)], "exact"
        else:
            m = difflib.get_close_matches(norm(q), titles, n=3, cutoff=0.86)
            if m:
                hit, how = [r for t in m for r in by_title[t]], "fuzzy (confirm manually)"
        out.append({"query": q, "match": how or "none", "records": hit})
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    for o in out:
        print("\n> %s  [%s]" % (o["query"], o["match"]))
        if not o["records"]:
            print("  NOT in any CAPES list (Elsevier / Wiley / Springer Nature / ACM).")
        for r in o["records"]:
            print("  " + fmt(r))


def cmd_candidates(a, rows):
    pool = [r for r in rows if r["eligible"] and (not a.publisher or norm(a.publisher) in norm(r["publisher"]))]
    docs = []
    for r in pool:
        d = Counter()
        for t in tokens(r["title"]):
            d[t] += 3
        for ar in r["areas"]:
            for t in tokens(ar):
                d[t] += 1
        docs.append(d)
    df = Counter(t for d in docs for t in d)
    n = len(docs)
    idf = {t: math.log((n + 1) / (c + 1)) + 1 for t, c in df.items()}
    q = Counter()
    for kw in (a.keywords or "").replace(";", ",").split(","):
        for t in tokens(kw):
            q[t] += 3          # domain concepts chosen by the caller: strongest signal
    for t in tokens(a.title):
        q[t] += 1
    for t in tokens(a.abstract):
        q[t] += 0.3            # abstract words are noisy: low weight
    scored = []
    for r, d in zip(pool, docs):
        s = sum(idf[t] * min(q[t], 6) * w for t, w in d.items() if t in q)
        s /= 1 + 0.12 * len(tokens(r["title"]))
        if s > 0:
            scored.append((s, r))
    scored.sort(key=lambda x: -x[0])
    top = scored[: a.top]
    if a.json:
        print(json.dumps([dict(r, lexical_score=round(s, 2)) for s, r in top], ensure_ascii=False, indent=2))
        return
    print("Top %d lexical candidates (candidate generation only; verify scope, selectivity and metrics):" % len(top))
    for i, (s, r) in enumerate(top, 1):
        print("%2d. [%.1f] %s" % (i, s, fmt(r)))


def cmd_search(a, rows):
    terms = [norm(t) for t in a.terms]
    n = 0
    for r in rows:
        hay = norm(r["title"] + " " + " ".join(r["areas"]))
        if all(t in hay for t in terms) and (not a.publisher or norm(a.publisher) in norm(r["publisher"])):
            print(fmt(r)); n += 1
            if n >= a.limit:
                break
    print("-- %d shown" % n)


def cmd_stats(a, rows):
    c = Counter((r["publisher"], r["eligible"]) for r in rows)
    for (p, e), v in sorted(c.items()):
        print("%-16s %-22s %d" % (p, "eligible" if e else "read-only (not eligible)", v))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("check"); c.add_argument("names", nargs="+", help="journal names or ISSNs"); c.add_argument("--json", action="store_true")
    k = sp.add_parser("candidates"); k.add_argument("--title", required=True); k.add_argument("--abstract", required=True)
    k.add_argument("--keywords", help="comma-separated domain concepts extracted from the manuscript (strongly recommended)")
    k.add_argument("--publisher"); k.add_argument("--top", type=int, default=40); k.add_argument("--json", action="store_true")
    s = sp.add_parser("search"); s.add_argument("terms", nargs="+"); s.add_argument("--publisher"); s.add_argument("--limit", type=int, default=50)
    sp.add_parser("stats")
    a = p.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    rows = load()
    {"check": cmd_check, "candidates": cmd_candidates, "search": cmd_search, "stats": cmd_stats}[a.cmd](a, rows)


if __name__ == "__main__":
    main()

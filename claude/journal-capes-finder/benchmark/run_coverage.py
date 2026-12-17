#!/usr/bin/env python3
"""Automatic layer of the benchmark: coverage / leakage of the CAPES lists.

For each case in cases.csv, tries every journal-name variant (and the ISSN, if given) against
the lists in ../references/data and compares with the expected label (capes_expected).

Usage:  python benchmark/run_coverage.py [--cases benchmark/cases.csv] [--out coverage_report.md] [--strict]
Metrics: accuracy, recall on supported (1 - FN rate), leakage on unsupported (FP rate), and the
         number of cases resolved only by fuzzy match (uncertain -> not counted as a hit).
Exit code 1 when --strict and accuracy < 0.95 or any false positive (leakage) exists.
"""
import argparse, csv, difflib, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import capes_lookup as c   # noqa: E402

def build_index(rows):
    by_title, by_issn = {}, {}
    for r in rows:
        by_title.setdefault(c.norm(r["title"]), []).append(r)
        for i in r["issn"]:
            by_issn.setdefault(i.replace("-", "").lower(), []).append(r)
    return by_title, by_issn

def predict(variants, issns, by_title, by_issn, titles):
    """returns (status, how, publisher). status: yes | no | uncertain"""
    for i in issns:
        k = i.replace("-", "").lower()
        if k in by_issn:
            r = by_issn[k][0]; return ("yes" if r["eligible"] else "readonly"), "issn", r["publisher"]
    for v in variants:
        k = c.norm(v)
        if k in by_title:
            r = by_title[k][0]; return ("yes" if r["eligible"] else "readonly"), "exact", r["publisher"]
    for v in variants:
        m = difflib.get_close_matches(c.norm(v), titles, n=1, cutoff=0.86)
        if m:
            return "uncertain", "fuzzy:" + by_title[m[0]][0]["title"], by_title[m[0]][0]["publisher"]
    return "no", "none", "none"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default=os.path.join(HERE, "cases.csv"))
    ap.add_argument("--out", default=os.path.join(HERE, "coverage_report.md"))
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    rows = c.load(); by_title, by_issn = build_index(rows); titles = list(by_title)
    cases = [r for r in csv.DictReader(open(a.cases, encoding="utf-8-sig"))
             if r.get("variant", "original") == "original" and r["capes_expected"] in ("yes", "no")]
    res = []
    for r in cases:
        variants = [v.strip() for v in r["name_variants"].split(";") if v.strip()] or [r["journal_actual"]]
        issns = [r["issn_in_list"]] if False else []   # ISSN of the *list* is not an input; only names are tested
        st, how, pub = predict(variants, issns, by_title, by_issn, titles)
        got = "yes" if st in ("yes",) else "no"
        res.append(dict(case=r["case_id"], journal=r["journal_actual"], expected=r["capes_expected"], exp_pub=r["publisher_list"],
                        status=st, how=how, pub=pub, ok=(got == r["capes_expected"] and (r["capes_expected"] == "no" or pub == r["publisher_list"])),
                        fuzzy=(st == "uncertain")))
    n = len(res); ok = sum(x["ok"] for x in res)
    S = [x for x in res if x["expected"] == "yes"]; U = [x for x in res if x["expected"] == "no"]
    fn = [x for x in S if not x["ok"]]; fp = [x for x in U if x["status"] == "yes"]; fz = [x for x in res if x["fuzzy"]]
    by_pub = collections.defaultdict(lambda: [0, 0])
    for x in S:
        by_pub[x["exp_pub"]][0] += 1; by_pub[x["exp_pub"]][1] += x["ok"]
    L = ["# Coverage report (automatic layer)", "",
         "| Metric | Value | Target |", "|---|---|---|",
         "| Cases evaluated | %d (S=%d, U=%d) | - |" % (n, len(S), len(U)),
         "| Accuracy | %.1f%% (%d/%d) | >= 95%% |" % (100 * ok / n, ok, n),
         "| Recall on supported (FN = %d) | %.1f%% | >= 95%% |" % (len(fn), 100 * (len(S) - len(fn)) / max(len(S), 1)),
         "| Leakage on unsupported (FP = %d) | %.1f%% | 0%% |" % (len(fp), 100 * len(fp) / max(len(U), 1)),
         "| Resolved only by fuzzy match (needs manual check) | %d | 0 |" % len(fz), "",
         "## Recall per publisher", "", "| Publisher | Cases | Correct |", "|---|---|---|"]
    for p, (t, g) in sorted(by_pub.items()): L.append("| %s | %d | %d |" % (p, t, g))
    L += ["", "## Per-case detail", "", "| Case | Journal | Expected | Got | How | OK |", "|---|---|---|---|---|---|"]
    for x in res:
        L.append("| %s | %s | %s %s | %s %s | %s | %s |" % (x["case"], x["journal"], x["expected"], x["exp_pub"] if x["expected"] == "yes" else "",
                 x["status"], x["pub"] if x["status"] != "no" else "", x["how"], "OK" if x["ok"] else "**FAIL**"))
    L += ["", "Note: expected labels were produced with `capes_lookup.py check` against the same lists, so this layer tests the",
          "lookup/matching pipeline (name variants, normalization, fuzzy handling), not the lists' correctness. Verify labels on",
          "the publisher pages (see ../references/data-sources.md) before publishing results."]
    open(a.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[:14]))
    if a.strict and (ok / n < 0.95 or fp):
        sys.exit(1)

if __name__ == "__main__":
    main()

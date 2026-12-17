---
name: journal-capes-finder
description: Given only a manuscript title and abstract, finds journals where open access publication is covered by the Brazilian CAPES agreements (Elsevier, Springer Nature, Wiley, ACM), scores the fit of each one from 0 to 100 with a deliberately critical rubric, checks impact factor trends, and writes a tiered report (Sprint, Robust, Safe) with a final ranking. Use it when a researcher wants APC-free target journals, a journal shortlist, or an honest read on how publishable a manuscript is.
---

# Journal CAPES Finder

One skill that replaces three: **journal-matchmaker** (scope matching), **journal-recommender** (Sprint / Robust / Safe tiers) and **journal-impact-factor-trend** (5-year impact factor trend). Everything is restricted to journals where the CAPES agreements waive the APC, and every recommendation carries a score.

## Input

Required, and normally all you get:

- `title`: manuscript title
- `abstract`: manuscript abstract

Everything else (field, article type, design, target impact factor, constraints) is **inferred** from the title and abstract, and each inference is stated as an assumption in the report. Do not interrogate the user. Ask a question only if the title or the abstract is missing, or the abstract is too short to judge (under about 80 words).

Optional, used only if the user volunteers them: article type, target journal tier, language, deadline, journals to exclude.

## Hard rules

1. **CAPES coverage is a gate.** A journal enters the main tiers only if `scripts/capes_lookup.py check` finds it in `references/data/` as ELIGIBLE. Never rely on memory for coverage. Springer Nature rows marked NOT ELIGIBLE (read-only) are excluded.
2. **Non-CAPES free options** (diamond or no-fee open access) may appear only in a separate "Outside CAPES (backup)" list of at most 3 journals, clearly labelled, and never inside the three tiers.
3. **No invented metrics.** Impact factor, quartile, review time and acceptance rate must come from a source you actually read in this session (publisher journal page, journal website, BioxBio, Scimago, JCR when reachable). Write the source and year. If you could not find it, write `n.d.`. Never estimate an acceptance rate. The Wiley spreadsheet impact factor is often outdated: treat it as a hint and re-check.
4. **Be critical.** The recommended tier follows the manuscript's real strength, not the author's hopes. A weak manuscript gets Safe journals only, or an explicit "not ready" verdict. A strong manuscript gets ambitious journals. Do not flatter, and do not pad a tier to reach a count.
5. **Scores are fit scores, not probabilities.** Never state a percentage chance of acceptance.
6. **Respect article type.** If the journal accepts reviews by invitation only, or does not take the manuscript's design, exclude it.
7. **Unverified eligibility conditions go in Pending checks.** The agreements normally apply only to the corresponding author, affiliated with a participating Brazilian institution, who chooses the open access option (CC BY). Say so in the report; do not assert the user is eligible.
8. **Research integrity.** Exclude journals on the CAS Warning List or with predatory red flags. If you could not cross-check a journal against the list, say so; do not claim it is clean.

## Workflow

### Step 1. Profile the manuscript
Extract: research field and sub-field, 6 to 12 domain keywords, article type (original research, scoping/systematic review, narrative review, case series, methods, etc.), study design, sample or data size, main result, claimed contribution, and population or setting.

### Step 2. Score manuscript strength (MSS, 0 to 100)
Use `references/scoring-rubric.md`, part A. Score the six criteria from evidence in the abstract only, apply the red-flag caps, and write one sentence of justification per criterion. List the 3 to 5 weaknesses a reviewer would attack and the cheapest fixes that would raise the score. Typical manuscripts land between 45 and 65; 80 or more is rare.

### Step 3. Set the target band
Map the MSS to a field-relative band (quartile, with an indicative impact factor), using part B of the rubric. This decides which tiers exist:

| MSS | Readiness verdict | Tiers allowed |
|---|---|---|
| 80-100 | Submit | Sprint, Robust, Safe |
| 65-79 | Submit | Sprint, Robust, Safe |
| 50-64 | Submit after targeted fixes | Sprint (limited), Robust, Safe |
| 35-49 | Improve before submitting | Robust (limited), Safe |
| 0-34 | Not ready | Safe only, with a warning |

### Step 4. Build the candidate pool
1. List 15 to 30 journals from your knowledge of the field where this kind of paper is published.
2. Run `python scripts/capes_lookup.py check "<name>" "<name>" ...` on them (names or ISSNs). Keep only ELIGIBLE ones; note the publisher list they came from.
3. Add journals you did not think of:
   `python scripts/capes_lookup.py candidates --keywords "kw1, kw2, ..." --title "<title>" --abstract "<abstract>" --top 40`
   and `python scripts/capes_lookup.py search <term> [--publisher Wiley]`.
   These are lexical matches over journal titles and coarse subject areas. A match shown on one generic word in `matched` is noise. They supplement your field knowledge; they never replace it.
4. For non-biomedical or computing topics, remember that ACM covers computing only.

### Step 5. Verify each finalist
For the 12 to 20 strongest candidates, use web search to confirm and record: aims and scope fit, accepted article types, latest impact factor with its year, quartile if available, median time to first decision, acceptance or desk-rejection data if published, indexing (JCR/SCIE/SSCI, Scopus, ESCI), and any integrity warning. Open the journal's own page when search snippets are thin. For the tiered table, always cite the metric year.

### Step 6. Score each journal (fit score, 0 to 100)
Use `references/scoring-rubric.md`, part C: scope fit (30), quality-selectivity match (25), article type and method fit (15), metric health and trend (10), practicalities (10), integrity and risk (10), then the caps. Show the sub-scores in the appendix.

### Step 7. Assign tiers and rank
- **Sprint**: journal band is one level above the manuscript's band. Never two levels above.
- **Robust**: same band.
- **Safe**: one or more levels below.
Within a tier, sort by fit score. Only journals with a fit score of 55 or more are recommended. Up to 6 per tier when the manuscript supports it, fewer when not (state why). Then build the final ranking of the top 3 to 5 across tiers, with framing advice for each.

### Step 8. Impact factor trend
For the finalists (all in the final ranking plus the best of each tier), build a 5-year table of impact factor and, where found, quartile. Label each journal rising (rise of 10% or more over the period), stable, volatile or declining (fall of 15% or more). Mark missing years with a dash. If a source disagrees with another, show both.

### Step 9. Write the report
Follow `references/report-template.md` exactly. Save it as `journal-capes-finder_<short-slug>_<YYYY-MM-DD>.md` in the working directory, and summarize the verdict, the MSS and the top 3 in chat. Write the report in the language the user used (English by default); keep journal names, column names of the lists and metric labels unchanged.

## Fallbacks

- **No web access:** use your knowledge for scope and approximate metrics, prefix every number with `~`, mark the trend table `not verified`, and say clearly at the top that metrics were not checked.
- **Python unavailable:** read the Markdown tables in `references/data/` directly (search by title or ISSN).
- **Journal not found in the lists but you believe it is covered:** it is not recommended in the main tiers until found. Say that the lists may be outdated (see `references/data-sources.md`).
- **Abstract too vague to score:** give the MSS as a range, say what is missing, and recommend only Safe and Robust journals.

## Files

- `references/scoring-rubric.md`: manuscript strength, band mapping, journal fit score, caps, calibration examples
- `references/report-template.md`: required report structure
- `references/data-sources.md`: where each list came from, dates, known limitations, how to refresh
- `references/data/*.md`: the four CAPES lists (Elsevier 1,616; Wiley 1,292; Springer Nature 1,738 eligible plus 38 read-only; ACM 73)
- `scripts/capes_lookup.py`: `check`, `candidates`, `search`, `stats` (standard library only)

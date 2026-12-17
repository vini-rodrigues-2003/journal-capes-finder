---
name: journal-capes-finder
description: Find CAPES-covered open access journals (Elsevier, Springer Nature, Wiley, ACM) from a manuscript title and abstract, score manuscript strength (0-100) and journal fit (0-100) with a critical rubric, verify 5-year impact factor trends, and write a tiered Markdown report (Sprint, Robust, Safe). Use when a researcher asks for APC-free target journals, a CAPES journal shortlist, where to publish without paying APC, or an honest publishability assessment.
---

# Journal CAPES Finder

Find open access journals where Brazilian CAPES agreements waive the APC, critically score manuscript strength and journal fit, verify 5-year impact factor trends, and output a tiered submission report. This single workflow replaces three separate steps: scope matching, tiered journal recommendation (Sprint, Robust, Safe), and 5-year impact factor trend analysis.

## When to Use

- The user provides a manuscript title and abstract and asks where to publish without paying APC under CAPES agreements.
- The user wants a tiered journal shortlist (Sprint, Robust, Safe) restricted to CAPES-covered Elsevier, Springer Nature, Wiley, or ACM journals.
- The user asks for a critical publishability assessment (Manuscript Strength Score) paired with verified journal metrics and 5-year impact factor trends.

## Input

Required (and normally all you receive):

- `title`: manuscript title
- `abstract`: manuscript abstract

Infer everything else (field, article type, study design, target impact factor, constraints) from the title and abstract, and state each inference explicitly as an assumption in the report. Do not interrogate the user. Ask a clarifying question only if the title or abstract is missing, or if the abstract is too short to judge (under about 80 words).

Use optional inputs only if the user volunteers them: article type, target journal tier, language, deadline, or journals to exclude.

## Hard Rules

1. **CAPES coverage is a strict gate.** A journal enters the main tiers (Sprint, Robust, Safe) only if `scripts/capes_lookup.py check` confirms it as `ELIGIBLE` in `references/data/`. Never rely on memory for CAPES coverage. Exclude Springer Nature rows marked `NOT ELIGIBLE (read-only)`.
2. **Non-CAPES free options stay separate.** Diamond or no-fee open access journals outside the CAPES lists may appear only in a separate "Outside CAPES (backup)" section of at most 3 journals, clearly labelled, and never inside the three main tiers.
3. **Never invent metrics.** Impact factor, quartile, review time, and acceptance rate must come from a source verified in the current session (publisher journal page, journal website, BioxBio, Scimago, or JCR when reachable). Always write the source and year. Write `n.d.` if a metric cannot be confirmed. Never estimate acceptance rates. Treat Wiley spreadsheet impact factors as outdated hints and re-check them.
4. **Stay deliberately critical.** Match the recommended tiers to the manuscript's actual strength, not the author's aspirations. Assign a weak manuscript to Safe journals only, or give an explicit "Not ready" verdict. Do not flatter and do not pad a tier to reach a target count.
5. **Fit scores are not acceptance probabilities.** Never present a score as a percentage chance of acceptance.
6. **Respect article types.** Exclude journals that accept reviews by invitation only or do not publish the manuscript's study design.
7. **Flag unverified eligibility conditions.** CAPES agreements typically require the corresponding author to be affiliated with a participating Brazilian institution and to select the open access (CC BY) option at submission. List these under Pending checks without asserting that the user qualifies.
8. **Enforce research integrity.** Exclude journals on the CAS Warning List or showing predatory red flags. If you cannot verify a journal against the CAS Warning List, state that explicitly instead of claiming it is clean.

## Workflow

Before starting, read the bundled reference files (`references/scoring-rubric.md`, `references/report-template.md`, and `references/data-sources.md`) and verify that `scripts/capes_lookup.py` and `references/data/*.md` are available in the workspace.

### Step 1. Profile the manuscript

Extract: research field and sub-field, 6 to 12 domain keywords, article type (original research, scoping/systematic review, narrative review, case series, methods, etc.), study design, sample or data size, main result, claimed contribution, and population or setting.

### Step 2. Score manuscript strength (MSS, 0 to 100)

Apply Part A of `references/scoring-rubric.md`. Score all six criteria strictly from evidence present in the abstract, apply red-flag caps, and write one sentence of justification per criterion. List 3 to 5 weaknesses a reviewer will attack along with the cheapest concrete fixes to raise the score. Typical manuscripts score between 45 and 65; scores of 80 or above are rare.

### Step 3. Set the target band

Map the MSS to a field-relative target band (quartile and indicative impact factor) using Part B of `references/scoring-rubric.md`. This determines which tiers are allowed:

| MSS | Readiness verdict | Tiers allowed |
|---|---|---|
| 80-100 | Submit | Sprint, Robust, Safe |
| 65-79 | Submit | Sprint, Robust, Safe |
| 50-64 | Submit after targeted fixes | Sprint (limited), Robust, Safe |
| 35-49 | Improve before submitting | Robust (limited), Safe |
| 0-34 | Not ready | Safe only, with a warning |

### Step 4. Build the CAPES-verified candidate pool

1. List 15 to 30 field-appropriate journals from domain knowledge.
2. Run the deterministic CAPES check using Python 3:
   `python3 scripts/capes_lookup.py check "<name1>" "<name2>" ...`
   Keep only journals marked `ELIGIBLE` and record their publisher list.
3. Expand the pool with lexical matching to catch covered journals you did not think of:
   `python3 scripts/capes_lookup.py candidates --keywords "kw1, kw2, ..." --title "<title>" --abstract "<abstract>" --top 40`
   and targeted searches when needed:
   `python3 scripts/capes_lookup.py search <term> [--publisher Wiley]`
   Filter out noise (matches driven by a single generic word). Lexical matches supplement domain judgment; they never replace it.
4. Remember that the ACM list covers computing topics only.

### Step 5. Verify each finalist on the web

For the 12 to 20 strongest eligible candidates, search the web and browse the journal's official page whenever search snippets are incomplete. Verify and record:

- Aims and scope fit
- Accepted article types (check for invitation-only review policies)
- Latest Journal Impact Factor (JIF) with year and source
- Quartile (JCR or SJR, stating which and the year)
- Median time to first decision and acceptance/desk-rejection rate (if officially published)
- Indexing (SCIE, SSCI, ESCI, Scopus)
- Integrity checks (CAS Warning List or predatory flags)

### Step 6. Score journal fit (0 to 100)

Apply Part C of `references/scoring-rubric.md`: scope fit (30), quality-selectivity match (25), article type and method fit (15), metric health and trend (10), practicalities (10), and integrity and risk (10), followed by any applicable caps. Include the full sub-score breakdown in the report appendix.

### Step 7. Assign tiers and build the final ranking

- **Sprint:** journal band is one level above the manuscript's band (never two levels above).
- **Robust:** journal band matches the manuscript's band.
- **Safe:** journal band is one or more levels below the manuscript's band.

Sort each tier by fit score. Recommend only journals with a fit score of 55 or higher. Include up to 6 journals per tier when supported by the pool, or fewer if not (state why in one sentence). Build the final top 3 to 5 cross-tier ranking with specific framing advice and a submission cascade.

### Step 8. Compile 5-year impact factor trends

For all finalists (the final ranking plus the top entries in each tier), build a 5-year table of impact factor and, where available, quartile. Label each trend as:

- `rising` (increase of 10% or more over the period)
- `stable`
- `volatile`
- `declining` (drop of 15% or more)

Mark missing years with `-`. When two sources disagree, report both.

### Step 9. Write and deliver the report

Follow `references/report-template.md` verbatim in section order and table structure. Save the completed report as `journal-capes-finder_<short-slug>_<YYYY-MM-DD>.md` and present it to the user as a downloadable file (or export to Google Docs if the user explicitly asks for a Doc). In chat, summarize only the readiness verdict, the MSS, and the top 3 ranked journals. Write the report in the user's language (English by default), keeping journal titles, CAPES list column names, and metric labels unchanged.

## Fallbacks

- **Web search unavailable:** rely on domain knowledge for scope and approximate metrics, prefix every metric with `~`, mark the 5-year trend table `not verified`, and state clearly at the top of the report that metrics were not verified online.
- **Python execution unavailable:** read the Markdown tables in `references/data/` directly and verify exact titles or ISSNs manually before including any journal.
- **Journal missing from lists:** do not place it in the main tiers even if you believe it is CAPES-covered. Note that the lists may need refreshing (see `references/data-sources.md`).
- **Abstract too vague to score reliably:** report MSS as a range, list what is missing, and restrict recommendations to Safe and Robust tiers.

## Gotchas

- **Fuzzy matches are not confirmation:** `capes_lookup.py check` flags fuzzy hits (for example, "Neurology" vs. "Urology"). Never treat a fuzzy match as `ELIGIBLE` without exact title or ISSN verification.
- **Springer Nature read-only titles:** the Springer Nature file contains a `NOT ELIGIBLE` section of read-only journals; never recommend them as APC-free.
- **Thin abstracts:** do not invent methods, sample sizes, or statistical results that are not in the abstract. Penalize missing evidence per the rubric.

## Bundled Files

- `references/scoring-rubric.md`: MSS rubric, target band mapping, fit score criteria, caps, and calibration examples
- `references/report-template.md`: mandatory Markdown report structure and style rules
- `references/data-sources.md`: origins, dates, limitations, and refresh instructions for each CAPES list
- `references/data/*.md`: the four CAPES lists (Elsevier 1,616; Wiley 1,292; Springer Nature 1,738 eligible + 38 read-only; ACM 73)
- `scripts/capes_lookup.py`: deterministic CLI (`check`, `candidates`, `search`, `stats`; Python 3.8+ standard library only)

# journal-capes-finder (Gemini)

A Gemini skill that takes a manuscript **title and abstract** and returns a scored, tiered shortlist of journals where the **Brazilian CAPES agreements cover the open access fee** (Elsevier, Springer Nature, Wiley, ACM). It is deliberately critical: weak manuscripts get modest targets or a "Not ready" verdict, while strong manuscripts get ambitious targets.

It merges three workflows into one skill:

| Component | What it contributes |
|---|---|
| Scope matching | Matches title and abstract against CAPES-eligible journals (`capes_lookup.py` + domain judgment) |
| Tiered recommendation | Sprint, Robust, and Safe tiers with a 0-100 fit score |
| Impact factor trend | 5-year JIF trend table and direction (`rising`, `stable`, `volatile`, `declining`) |

## What you get

A Markdown report (`journal-capes-finder_<slug>_<date>.md`) with:

- Readiness verdict and Manuscript Strength Score (0-100) with reviewer-style weaknesses and fixes
- Tiered journal tables (Sprint, Robust, Safe) with 0-100 fit scores, verified metrics, and risk level
- 5-year impact factor trend table
- Final top 3-5 ranking with framing advice and a submission cascade
- Pending eligibility and verification checks

See `references/report-template.md` for the exact structure and `references/scoring-rubric.md` for the full rubric.

## Install

### Option 1: Gemini CLI

Copy or symlink `gemini/journal-capes-finder` into your Gemini skills directory (keep `benchmark/` out of the installed skill folder if you want a smaller bundle):

```bash
mkdir -p ~/.gemini/skills/journal-capes-finder
cp -r SKILL.md references scripts ~/.gemini/skills/journal-capes-finder/
```

Or per-project inside `.gemini/skills/journal-capes-finder/`.

### Option 2: Gemini app (Skills)

Zip `SKILL.md`, `references/`, and `scripts/` (with `SKILL.md` at the root of the archive, excluding `benchmark/`) and import it via the Gemini Skills UI, or ask Gemini directly to import the skill from the uploaded archive.

## Use

Prompt example:

> Find CAPES-covered journals for this paper.
> Title: ...
> Abstract: ...

No extra parameters are required. Web access is strongly recommended so impact factors, quartiles, article-type policies, and review times are verified live; without web access, metrics are marked as unverified.

## Script

Requires Python 3.8+ (standard library only):

```bash
python3 scripts/capes_lookup.py stats
python3 scripts/capes_lookup.py check "Neurobiology of Aging" "1876-2859"
python3 scripts/capes_lookup.py candidates --keywords "alzheimer, biomarkers" --title "..." --abstract "..."
python3 scripts/capes_lookup.py search neuro --publisher Wiley
```

`candidates` performs lexical IDF-weighted overlap over journal titles and coarse subject areas; it proposes candidates only and never replaces scope verification.

## Benchmark

The `benchmark/` folder contains the same 32-case core set (+ 4 truncated stress tests) and 32-case random set used in the Claude version so both platforms can be evaluated side by side:

```bash
python3 benchmark/run_coverage.py --strict
python3 benchmark/run_coverage.py --cases benchmark/cases_random.csv --out benchmark/coverage_random.md --strict
```

See `benchmark/README.md` for the full automatic and manual evaluation protocol.

## Data & Limits

- `references/data/` holds the four CAPES lists as Markdown tables. See `references/data-sources.md` for origins, dates, and refresh instructions (refresh yearly).
- Fit and strength scores are structured judgments from a title and abstract, not acceptance probabilities.
- Impact factors are Clarivate data; quartiles depend on JCR/SJR availability. Unconfirmed metrics are marked `n.d.`.
- Confirm institutional eligibility, corresponding-author rules, and CC BY terms directly with CAPES and the publisher.

## Credits and License

MIT License (see `LICENSE`). Adapted from the Claude version in this repository; the tier structure and trend concept derive from `journal-matchmaker`, `journal-recommender`, and `journal-impact-factor-trend` in https://github.com/aipoch/medical-research-skills (MIT, Copyright (c) 2026 AIpoch).

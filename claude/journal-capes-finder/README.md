# journal-capes-finder

A Claude skill that takes a manuscript **title and abstract** and returns a scored, tiered shortlist of journals where the **CAPES agreements cover the open access fee** (Elsevier, Springer Nature, Wiley, ACM). It is deliberately critical: weak manuscripts get modest targets or a "not ready" verdict, strong ones get ambitious targets.

It merges three upstream skills into one workflow:

| Upstream skill | What it contributes here |
|---|---|
| journal-matchmaker | Scope matching of the abstract against journals (lexical script plus judgement) |
| journal-recommender | Sprint / Robust / Safe tiers |
| journal-impact-factor-trend | 5-year impact factor trend and direction |

## What you get
A Markdown report (`journal-capes-finder_<slug>_<date>.md`) with: a readiness verdict and Manuscript Strength Score (0-100) with a reviewer-style list of weaknesses; journals by tier with a 0-100 fit score, metrics and risk; a 5-year impact factor trend table; a final top-3 ranking with a submission plan; and pending checks. The exact structure is in `references/report-template.md`; scoring in `references/scoring-rubric.md`.

## Install
Claude Code (personal skills):
```bash
git clone https://github.com/<you>/journal-capes-finder ~/.claude/skills/journal-capes-finder
```
Claude.ai: zip the folder (keeping `SKILL.md` at its top) and upload it under Settings, Capabilities, Skills.

## Use
Ask, for example: *"Find CAPES-covered journals for this paper. Title: ... Abstract: ..."*. Nothing else is required. Web access is strongly recommended so that impact factors, quartiles and review times can be verified; without it the report marks every metric as unverified.

## Script
Needs only Python 3.8+.
```bash
python scripts/capes_lookup.py stats
python scripts/capes_lookup.py check "Neurobiology of Aging" "1876-2859"
python scripts/capes_lookup.py candidates --keywords "alzheimer, biomarkers" --title "..." --abstract "..."
python scripts/capes_lookup.py search neuro --publisher Wiley
```
`candidates` is lexical and only proposes names (the lists carry titles and coarse areas, not aims and scope).

## Data
`references/data/` holds the four lists as Markdown tables. See `references/data-sources.md` for origins, dates, limitations and how to refresh. The lists change; refresh them yearly. Eligibility conditions (corresponding author, affiliation, CC BY option, quotas) must be confirmed with CAPES and the publisher.

## Limits
- Fit and strength scores are structured judgements from a title and an abstract, not predictions of acceptance. Editors decide.
- Impact factors are Clarivate data; quartiles need JCR. The skill reports only what it could read and marks the rest `n.d.`.
- Brazilian CAPES agreements apply to institutions that participate; check yours.

## Credits and license
MIT (see `LICENSE`). The tier structure and trend idea derive from `journal-matchmaker`, `journal-recommender` and `journal-impact-factor-trend` in https://github.com/aipoch/medical-research-skills (MIT, Copyright (c) 2026 AIpoch); that copyright notice is kept in `LICENSE`. The publisher lists are public documents from CAPES and the publishers; keep their source links.

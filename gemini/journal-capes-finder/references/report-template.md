# Report template

Write the report in Markdown, in the user's language. Keep every section, in this order. Replace each placeholder; do not leave template text in the output. Use `n.d.` for a metric you could not find, and cite its source and year.

```
# Journal shortlist (CAPES agreements): <short manuscript title>

<One paragraph: date; manuscript title; article type; what was checked and where. State the versions of the lists used (see references/data-sources.md), the sources and years of the metrics, and any limitation (for example: quartiles need JCR access; acceptance rates mostly not published).>

**Inclusion criterion:** journal found as ELIGIBLE in the CAPES list of Elsevier, Springer Nature, Wiley or ACM (checked with scripts/capes_lookup.py). Journals outside the lists appear only under "Outside CAPES (backup)".

## 0. Verdict
| Item | Result |
|---|---|
| Manuscript Strength Score (MSS) | NN / 100 |
| Target band | <band number and field-relative meaning, with indicative impact factor> |
| Readiness | Submit / Submit after targeted fixes / Improve before submitting / Not ready |
| Best fit | <Journal> (<fit score>) |

<Two or three sentences, direct, saying why. If the manuscript is weak, say so plainly.>

## 1. Manuscript assessment
- **Field and sub-field:**
- **Article type and design:**
- **Keywords used for matching:**
- **Contribution hook:**
- **Assumptions made from the title and abstract:**

### Strength score
| Criterion | Score | Justification |
|---|:-:|---|
| Novelty and contribution | x/25 | |
| Design and methodological rigor | x/25 | |
| Evidence base | x/20 | |
| Claim calibration and consistency | x/10 | |
| Reporting quality | x/10 | |
| Relevance and audience | x/10 | |
| Caps and deductions applied | -x | <which and why, or "none"> |
| **MSS** | **NN/100** | |

### What a reviewer will attack
1. <weakness> (fix: <cheapest fix>)
2. ...

## 2. Recommendation by tier

### Overview
| Tier | Journals | Strategy |
|---|:-:|---|
| Sprint | n | Band above the manuscript; needs strong framing |
| Robust | n | Band matches the manuscript |
| Safe | n | Band below the manuscript; high chance |

<If a tier has fewer than 5, say why, in one sentence. Do not pad.>

### Sprint
| Journal | Publisher (CAPES list) | JIF (year) | Quartile | First decision (median) | Acceptance | Fit score | Reason for fit | Risk |
|---|---|:-:|:-:|:-:|:-:|:-:|---|:-:|

### Robust
(same columns)

### Safe
(same columns)

### Outside CAPES (backup, at most 3)
| Journal | Route | JIF (year) | Fit score | Note |
|---|---|:-:|:-:|---|

### Alerts and exclusions
<Journals excluded and why: not in CAPES lists, read-only on Springer, invitation-only, wrong article type, CAS warning, band too high. One line each.>

## 3. Impact factor trend
| Journal | Y-4 | Y-3 | Y-2 | Y-1 | Y | Trend |
|---|:-:|:-:|:-:|:-:|:-:|---|

<Name the source of the series. Flag sources that disagree. Journals without a series: list them below the table with their latest value.>

## 4. Final ranking
1. **<Journal>** (<publisher>, fit <score>, <verdict band>). <Why it ranks here. How to frame the manuscript. Main risk.>
2. ...
3. ...

**Suggested submission plan:** <ordered cascade: first attempt, fallback, safe harbor; with the trigger for moving to the next one.>

## 5. Pending checks
- Eligibility under the agreements: corresponding author affiliated with a participating institution, open access option chosen at submission, current quota or terms.
- <Metrics to confirm in JCR: which journals and why.>
- <Anything not found: acceptance rates, review times, indexing.>
- <Manuscript fixes that would change the verdict.>

## Appendix: score breakdown
| Journal | Scope /30 | Selectivity /25 | Type & method /15 | Metrics /10 | Practical /10 | Integrity /10 | Caps | Total |
|---|:-:|:-:|:-:|:-:|:-:|:-:|---|:-:|

### Considered, not recommended
| Journal | Score | Reason |
|---|:-:|---|
```

## Style rules
- Direct and specific. No generic praise, no hedging filler.
- Each "Reason for fit" cites something concrete (a topic the journal publishes, a recent comparable paper, a section of the journal).
- Risk is Low, Medium or High, with a short reason when Medium or High.
- Round impact factors to one decimal and state the year of the value.
- Never present a score as a probability of acceptance.

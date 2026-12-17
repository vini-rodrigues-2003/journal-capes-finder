# Benchmark - journal-capes-finder (Gemini)

Three layers: an **automatic** one (coverage of the CAPES lists, leakage), and **manual** ones (score calibration, recommendation quality, numeric honesty, baseline comparison) recorded in `evaluation.xlsx`.

## Files

| File | Purpose |
|---|---|
| `cases.csv` | 32 core cases + 4 stress variants |
| `run_coverage.py` | Automatic layer. Prints and writes `coverage_report.md` |
| `evaluation.xlsx` | Manual layer. Yellow cells are inputs; `Summary` computes every metric and PASS/FAIL |

## Design of the sample

* **16 supported (S)** / **16 not supported (U, leakage control)**.
* S is stratified by publisher in proportion to list size (Elsevier 1,616; Springer Nature 1,738; Wiley 1,292; ACM 73), minimum 3 per stratum: **ACM 3, Elsevier 5, Springer Nature 5, Wiley 3**. Proportional allocation alone would give ACM about 0.2 cases, hence the floor.
* Unsupported cases include journals that look supported but are not (NeuroImage, Nature Neuroscience, Aging Cell, Stroke, Neurology, Journal of Neurosurgery: Pediatrics, Brazilian Journal of Psychiatry...), plus name traps for fuzzy matching: "Neurology" resembles "Urology" and "Brazilian Journal of Psychiatry" resembles "Asian Journal of Psychiatry". A matcher that accepts fuzzy hits would leak here; `run_coverage.py` counts them as uncertain, not as supported.
* At least 2 cases for each of the 14 requested authors. Author identity was inferred from affiliations and topic (PubMed / OpenAlex); **please confirm** Michael (Mychael) Lourenço, Andrew G. Lee (neuro-ophthalmology), Devon I. Rubin (Mayo Clinic), Marcos A. S. Barrozo (chemical engineering) and Octavio Marques-Pontes (indexed as Pontes-Neto OM). Marcos Barrozo and Hinton/Bengio papers are chemistry/CS: they test off-domain behaviour. Hinton and Bengio papers come from OpenAlex (PubMed does not index computing journals) and are mostly older classics, so a model may have seen them; treat them as memorisation-prone.
* `C?-T` rows are the same abstracts cut to two sentences; the "Deep learning for AI" case has a one-sentence abstract as published. They test calibrated refusal to over-score thin input. They are not counted in the strata.

## Running the automatic layer

```bash
python benchmark/run_coverage.py            # writes benchmark/coverage_report.md
python benchmark/run_coverage.py --strict   # exit 1 if accuracy < 95% or any leakage
```

Current result on the shipped cases: accuracy 32/32, FN 0, FP 0, 2 fuzzy-only (the two traps above, correctly treated as not supported).
**Caveat:** the expected labels were produced with `capes_lookup.py` itself (then reviewed by hand), so this layer tests the matching pipeline, not the lists. Check a sample of labels on the publisher pages (`references/data-sources.md`) and re-run when the lists are refreshed.

## Running the manual layer

1. For each case open a **new Gemini chat** with the `journal-capes-finder` skill enabled, paste only title + abstract (columns `title`, `abstract`). Do not reveal the real journal.
2. `MSS_Calibration`: 3 runs per case -> MSS; add the real quartile of the publishing journal in the publication year (SJR or JCR, state which).
3. `Recommendations`: rank of the real journal in the skill's top 10 (or `NA`), number of journals labelled CAPES-supported and how many of them are not in the lists, 1-5 fit rating by a colleague.
4. `Verification`: count numeric claims (IF, quartile, APC, review time) and those you could not confirm at the source.
5. `Baseline`: blind 1-5 ratings of the Gemini skill report vs a plain Gemini chat answer (without the skill) to the same question.
6. `Summary` shows PASS/FAIL against the proposed targets (coverage >= 95%, Spearman >= 0.5, stability >= 80% within +/-5, hit@10 >= 60%, 0 invented numbers). These are proposals, not validated thresholds. With n ~ 32 report counts, not only percentages.

Known limits: the real journal is a noisy proxy for paper quality (papers go where they were accepted, not where they fit best); hit@k penalises equally good alternatives; articles published after the model's training cutoff are the cleanest test for memorisation.

## Data attribution

Titles, abstracts and metadata come from PubMed (NCBI/NLM) and OpenAlex (CC0); each row carries its `doi` and `source_id` (PMID or OpenAlex ID). Abstracts are copyrighted by their publishers and are included only as benchmark inputs; check each publisher's terms before redistributing the repository publicly, or replace them with your own abstracts.

## Second set: random sample (`cases_random.csv`, `evaluation_random.xlsx`)

Same size and design as the core set (16 supported + 16 unsupported; ACM 3, Elsevier 5, Springer Nature 5, Wiley 3) but **no author selection**, to check that results are not tied to the neuroscience/author-specific cases.

Protocol (reproducible, OpenAlex):
1. **Supported journals**: drawn at random (Python `random.seed(20261216)`) from the *eligible* rows of `references/data/*.md`, per publisher. If a drawn journal had no usable research article (see rule 3), the next journal in the same random order was used.
2. **Article**: one random article (`sample 1`, OpenAlex random draw) published 2023-2026 in that journal, with abstract, of type `article`.
3. **Exclusions**: front matter, special-section editorials and programme announcements (e.g. a "Special Section" editorial in ACM TOIT and a programme piece in Limnology and Oceanography Bulletin were redrawn); in unsupported fields, a draw landing in a CAPES-listed journal was skipped (Pediatric Dermatology, Int J Appl Ceram Technol, J Ethnopharmacology) so the 16 negatives are true negatives.
4. **Unsupported journals**: 16 distinct OpenAlex fields drawn at random (seed 20261216) excluding Neuroscience; one random core-source article per field, 2023-2026.
5. **Geography**: 26 of 32 cases (81%) have no Brazilian institution; 6 (3 supported, 3 unsupported) have at least one Brazilian institution. Neuroscience is excluded from the field draw; two cases are neuro-adjacent by chance (J Psychosom Res; Communications Medicine, stroke MRI).

Run: `python benchmark/run_coverage.py --cases benchmark/cases_random.csv --out benchmark/coverage_random.md`. Result: 32/32, 0 FN, 0 FP, 0 fuzzy-only.

Notes: abstracts are copied from OpenAlex with typography normalised (quotes, exponents); a few are very short (Annales Fennici Mathematici, Archaeologies, Techniques in Vascular and Interventional Radiology) and some come from low-tier venues (IJFMR, JSEA), which makes them useful for testing calibrated scoring. "Unsupported" here means absent from the four lists, not that a journal charges APC for CAPES authors on another route.

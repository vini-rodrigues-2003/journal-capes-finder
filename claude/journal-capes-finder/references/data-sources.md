# Data sources and limitations

The lists in `references/data/` were extracted from the official CAPES-agreement lists. They are snapshots; publishers update them (usually yearly). Check the dates before relying on them.

| File | Publisher | Source | Rows | Snapshot |
|---|---|---|---:|---|
| `elsevier.md` | Elsevier | https://agreements.journals.elsevier.com/capes (site API, filtered to one institution: USP) | 1,616 | 2026 |
| `wiley.md` | Wiley | https://assets.wiley.com/raw/upload/v1783001305/2026-periodicos-elegiveis-capes-wiley.xlsx | 1,292 | 2026 list |
| `springer_nature.md` | Springer Nature | https://www.periodicos.capes.gov.br/images/documents/Eligible+journals%2031122025_Springer%20Nature.pdf | 1,738 eligible + 38 read-only | 31 Dec 2025 |
| `acm.md` | ACM | https://www.periodicos.capes.gov.br/images/documents/Peri%C3%B3dicos%20para%20Publica%C3%A7%C3%A3o%20ACM.pdf | 73 | CAPES PDF |

## Known limitations
- **Elsevier** is a per-institution list. The file holds the USP view. The lists for the other CAPES institutions are probably identical, but this was not verified. Another institution can check theirs on the agreement site.
- **Elsevier** has one row (Journal of the Indian Chemical Society, ISSN 0019-4522) with missing areas and model in the source.
- **Wiley** impact factors in the spreadsheet are outdated; never use them as the metric of record.
- **Springer Nature** has 38 journals in the list that are read-only (no publish right). They sit under "Not eligible" and the script reports them as NOT ELIGIBLE. 13 journals labelled "Fully Open Access" carry a publish right in the source and were kept.
- **ACM** covers computing journals only.
- Every list covers **hybrid** journals. Eligibility applies to the corresponding author affiliated with a participating institution, who selects the open access option (CC BY). Check the current CAPES terms and any quota.
- Journal names can differ between sources (abbreviations, "&" vs "and", subtitles). `check` normalises case, accents and punctuation and tries a fuzzy match; always confirm fuzzy matches manually.

## Refreshing
1. Download the new list from the source above.
2. Convert it to a Markdown table with the same columns as the existing file (the parser reads rows that start with `| <number>`; Springer Nature uses the headings "Eligible" and "Not eligible" to separate sections).
3. Replace the file, run `python scripts/capes_lookup.py stats` and compare the counts.

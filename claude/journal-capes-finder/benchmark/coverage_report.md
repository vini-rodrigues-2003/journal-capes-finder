# Coverage report (automatic layer)

| Metric | Value | Target |
|---|---|---|
| Cases evaluated | 32 (S=16, U=16) | - |
| Accuracy | 100.0% (32/32) | >= 95% |
| Recall on supported (FN = 0) | 100.0% | >= 95% |
| Leakage on unsupported (FP = 0) | 0.0% | 0% |
| Resolved only by fuzzy match (needs manual check) | 2 | 0 |

## Recall per publisher

| Publisher | Cases | Correct |
|---|---|---|
| ACM | 3 | 3 |
| Elsevier | 5 | 5 |
| Springer Nature | 5 | 5 |
| Wiley | 3 | 3 |

## Per-case detail

| Case | Journal | Expected | Got | How | OK |
|---|---|---|---|---|---|
| C01 | Communications of the ACM | yes ACM | yes ACM | exact | OK |
| C02 | Journal of Neurosurgery: Pediatrics | no  | no  | none | OK |
| C03 | Communications of the ACM | yes ACM | yes ACM | exact | OK |
| C04 | NeuroImage | no  | no  | none | OK |
| C05 | Communications of the ACM | yes ACM | yes ACM | exact | OK |
| C06 | Brazilian Journal of Psychiatry (Revista Brasileira de Psiquiatria) | no  | uncertain Elsevier | fuzzy:Asian Journal of Psychiatry | OK |
| C07 | Magnetic Resonance in Medicine | yes Wiley | yes Wiley | exact | OK |
| C08 | Journal of psychopharmacology (Oxford, England) | no  | no  | none | OK |
| C09 | Muscle & Nerve | yes Wiley | yes Wiley | exact | OK |
| C10 | Stroke | no  | no  | none | OK |
| C11 | Epilepsia | yes Wiley | yes Wiley | exact | OK |
| C12 | Neurology | no  | uncertain Elsevier | fuzzy:Urology | OK |
| C13 | Behavioural Brain Research | yes Elsevier | yes Elsevier | exact | OK |
| C14 | The Lancet. Microbe | no  | no  | none | OK |
| C15 | Neuroscience Letters | yes Elsevier | yes Elsevier | exact | OK |
| C16 | Einstein (Sao Paulo, Brazil) | no  | no  | none | OK |
| C17 | Survey of Ophthalmology | yes Elsevier | yes Elsevier | exact | OK |
| C18 | Aging Cell | no  | no  | none | OK |
| C19 | Clinical Neurophysiology | yes Elsevier | yes Elsevier | exact | OK |
| C20 | Nature Neuroscience | no  | no  | none | OK |
| C21 | Molecular and cellular endocrinology | yes Elsevier | yes Elsevier | exact | OK |
| C22 | Frontiers in Ophthalmology | no  | no  | none | OK |
| C23 | Journal of Neuro-Oncology | yes Springer Nature | yes Springer Nature | exact | OK |
| C24 | Journal of Alzheimer's Disease | no  | no  | none | OK |
| C25 | Brain Topography | yes Springer Nature | yes Springer Nature | exact | OK |
| C26 | Journal of Alzheimer's Disease | no  | no  | none | OK |
| C27 | Molecular psychiatry | yes Springer Nature | yes Springer Nature | exact | OK |
| C28 | Molecules | no  | no  | none | OK |
| C29 | Journal of Food Science and Technology | yes Springer Nature | yes Springer Nature | exact | OK |
| C30 | Journal of Machine Learning Research | no  | no  | none | OK |
| C31 | Journal of Endocrinological Investigation | yes Springer Nature | yes Springer Nature | exact | OK |
| C32 | IEEE Transactions on Pattern Analysis and Machine Intelligence | no  | no  | none | OK |

Note: expected labels were produced with `capes_lookup.py check` against the same lists, so this layer tests the
lookup/matching pipeline (name variants, normalization, fuzzy handling), not the lists' correctness. Verify labels on
the publisher pages (see ../references/data-sources.md) before publishing results.

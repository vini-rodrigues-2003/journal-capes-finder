# Coverage report (automatic layer)

| Metric | Value | Target |
|---|---|---|
| Cases evaluated | 32 (S=16, U=16) | - |
| Accuracy | 100.0% (32/32) | >= 95% |
| Recall on supported (FN = 0) | 100.0% | >= 95% |
| Leakage on unsupported (FP = 0) | 0.0% | 0% |
| Resolved only by fuzzy match (needs manual check) | 0 | 0 |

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
| R01 | ACM Transactions on Internet Technology | yes ACM | yes ACM | exact | OK |
| R02 | ACS Infectious Diseases | no  | no  | none | OK |
| R03 | ACM Journal of Experimental Algorithmics | yes ACM | yes ACM | exact | OK |
| R04 | Journal of Materials Research and Technology | no  | no  | none | OK |
| R05 | Proceedings of the ACM on Computer Graphics and Interactive Techniques | yes ACM | yes ACM | exact | OK |
| R06 | Journal of Software Engineering and Applications | no  | no  | none | OK |
| R07 | Polyhedron | yes Elsevier | yes Elsevier | exact | OK |
| R08 | Frontiers of Nursing | no  | no  | none | OK |
| R09 | Techniques in Vascular and Interventional Radiology | yes Elsevier | yes Elsevier | exact | OK |
| R10 | Communications Medicine | no  | no  | none | OK |
| R11 | Journal of the American Society of Cytopathology | yes Elsevier | yes Elsevier | exact | OK |
| R12 | Annales Fennici Mathematici | no  | no  | none | OK |
| R13 | Journal of Psychosomatic Research | yes Elsevier | yes Elsevier | exact | OK |
| R14 | Physical Review D | no  | no  | none | OK |
| R15 | Computers in Biology and Medicine | yes Elsevier | yes Elsevier | exact | OK |
| R16 | Organic Letters | no  | no  | none | OK |
| R17 | Archaeologies | yes Springer Nature | yes Springer Nature | exact | OK |
| R18 | PLoS ONE | no  | no  | none | OK |
| R19 | Medicinal Chemistry Research | yes Springer Nature | yes Springer Nature | exact | OK |
| R20 | International Journal For Multidisciplinary Research | no  | no  | none | OK |
| R21 | PalZ | yes Springer Nature | yes Springer Nature | exact | OK |
| R22 | Journal of Infrastructure Policy and Development | no  | no  | none | OK |
| R23 | Applied Composite Materials | yes Springer Nature | yes Springer Nature | exact | OK |
| R24 | Wind Energy Science | no  | no  | none | OK |
| R25 | Journal of Electrical Engineering & Technology | yes Springer Nature | yes Springer Nature | exact | OK |
| R26 | Sustainability | no  | no  | none | OK |
| R27 | The Canadian Journal of Statistics/La revue canadienne de statistique | yes Wiley | yes Wiley | exact | OK |
| R28 | Emerging Science Journal | no  | no  | none | OK |
| R29 | Journal of Cellular Physiology | yes Wiley | yes Wiley | exact | OK |
| R30 | International Journal of Environmental Research and Public Health | no  | no  | none | OK |
| R31 | American Journal of Biological Anthropology | yes Wiley | yes Wiley | exact | OK |
| R32 | Computer Modeling in Engineering & Sciences | no  | no  | none | OK |

Note: expected labels were produced with `capes_lookup.py check` against the same lists, so this layer tests the
lookup/matching pipeline (name variants, normalization, fuzzy handling), not the lists' correctness. Verify labels on
the publisher pages (see ../references/data-sources.md) before publishing results.

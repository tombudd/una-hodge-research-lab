# UNA Hodge Conjecture Research Lab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tombudd/una-hodge-research-lab/blob/main/una_hodge_research_lab.ipynb)

> **Authorship Provenance:** `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`  
> **Epistemic Status:** `LEFSCHETZ_1_1_AND_EXACT_HYPERSURFACE_HODGE_DIAMONDS_VERIFIED_WHILE_GENERAL_CODIMENSION_GE_2_HODGE_CONJECTURE_REMAINS_OPEN`

A self-contained, zero-dependency Python 3 standard-library and Lean 4 formal-verification research laboratory for the **Hodge Conjecture** (Clay Millennium Prize Problem #7).

---

## Epistemic Boundary (Important)

- **This repository does NOT prove the Hodge Conjecture for codimension $p \ge 2$.**
- Exact Griffiths Jacobian-ring Hodge diamonds, Betti numbers, Euler characteristics, Hodge symmetry, and Poincaré/Serre duality are verified for smooth projective hypersurfaces $X_d \subset \mathbb{CP}^n$, paired with 6 kernel-verified Lean 4 theorems.

---

## Key Verified Results (4/4 Python Tests in `0.000s` · 6/6 Lean 4 Theorems)

| Smooth Hypersurface $X_d \subset \mathbb{CP}^n$ | Complex Dim $m$ | Middle Hodge Row | Euler $\chi$ |
|---|---:|---|---:|
| Cubic Surface ($X_3 \subset \mathbb{CP}^3$) | 2 | `[0, 7, 0]` | `9` |
| Fermat Quartic K3 ($X_4 \subset \mathbb{CP}^3$) | 2 | `[1, 20, 1]` | `24` |
| Quintic Surface ($X_5 \subset \mathbb{CP}^3$) | 2 | `[4, 45, 4]` | `55` |
| Quintic Calabi–Yau 3-fold ($X_5 \subset \mathbb{CP}^4$) | 3 | `[1, 101, 101, 1]` | `-200` |
| Cubic 4-fold ($X_3 \subset \mathbb{CP}^5$, codim-2 arena) | 4 | `[0, 1, 21, 1, 0]` | `27` |

- **Lean 4 Proofs (`hodge_sublemmas.lean`):** **6/6 theorems kernel-verified** (zero `sorryAx`): `fermat_k3_b2_and_chi`, `fermat_k3_noether_formula`, `quintic_cy3_b3_and_chi`, `cubic_4fold_b4_and_chi`, `cy3_universal_euler_formula`, `hodge_symmetry_b3_even`.

---

## Reproduction

```bash
python3 test_hodge_research_lab.py
lean hodge_sublemmas.lean
```

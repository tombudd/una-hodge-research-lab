"""
UNA Hodge Conjecture Research Lab — Cubic 4-Fold Hassett Divisors C_d (V0.1)
=============================================================================
Authorship Provenance: EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA
Epistemic Status:      COMPUTED_EXACT_HASSETT_DISCRIMINANT_AND_ADMISSIBILITY_CLASSIFICATION

100% Pure Python 3 Standard Library:
Implements Hassett's (2000) classification of special cubic 4-folds X subset CP^5
(h^{2,2}(X) = 21 — the premier testing ground for codimension-2 Hodge classes):
1. Noether-Lefschetz divisor C_d exists iff d > 6 and d == 0 or 2 (mod 6),
   corresponding to a rank-2 saturated sublattice K_d = <h^2, T> subset H^{2,2}(X, Z)
   with intersection matrix:
     - d = 6k     (d == 0 mod 6): [[3, 0], [0, 2k]],   det = 6k = d
     - d = 6k - 1? No: [[3, 1], [1, 2k]] has det = 6k - 1 (impossible by parity? Wait:
       on cubic 4-fold, T^2 is EVEN when T.h^2 == 0 mod 3, and T^2 is ODD when T.h^2 == 1,2 mod 3!
       Specifically, Hassett Prop 3.2.4:
         - d == 0 (mod 6): M = [[3, 0], [0, 2k]],      det = 6k
         - d == 2 (mod 6): M = [[3, 1], [1, 2k + 1]],  det = 6k + 2!
   Notice det(M) > 0 on H^{2,2} (positive definite signature (+,+) on algebraic (2,2)-classes,
   matching Hodge-Riemann bilinear relations on a 4-fold!).
2. Hassett Admissibility Criterion (existence of an associated polarized K3 surface):
   d is admissible iff d > 6, d == 0 or 2 (mod 6), 4 does not divide d, 9 does not
   divide d, and no odd prime p == 2 (mod 3) divides d to an odd power.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from hodge_research_engine import AUTHORSHIP_PROVENANCE, EPISTEMIC_ABSTENTION


def is_hassett_special(d: int) -> bool:
    """Hassett (2000) Theorem 1.0.1: C_d is nonempty iff d > 6 and d mod 6 in {0, 2}."""
    return d > 6 and (d % 6 in (0, 2))


def hassett_gram_matrix(d: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Exact rank-2 Gram matrix of <h^2, T> subset H^{2,2}(X, Z) with det == d."""
    if not is_hassett_special(d):
        raise ValueError(f"d={d} is not a valid Hassett discriminant (need d > 6, d mod 6 in {{0, 2}})")
    if d % 6 == 0:
        return ((3, 0), (0, d // 3))
    # d == 2 (mod 6) => d = 6k + 2 => [[3, 1], [1, (d+1)//3]] has det = 3*(d+1)//3 - 1 = d
    return ((3, 1), (1, (d + 1) // 3))


def is_hassett_admissible_k3(d: int) -> bool:
    """
    Hassett admissibility (**) for associated polarized K3 surface:
    d > 6, d == 0 or 2 (mod 6), 4 !| d, 9 !| d, and every odd prime p == 2 (mod 3)
    dividing d appears to an EVEN exponent.
    """
    if not is_hassett_special(d):
        return False
    if d % 4 == 0 or d % 9 == 0:
        return False
    n = d
    p = 2
    while p * p <= n:
        if n % p == 0:
            exp = 0
            while n % p == 0:
                n //= p
                exp += 1
            if p % 3 == 2 and p != 2 and (exp % 2 == 1):
                return False
        p = 3 if p == 2 else p + 2
    if n > 1 and n % 3 == 2 and n != 2:
        return False
    return True


def classify_hassett_divisors(max_d: int = 100) -> Dict[str, object]:
    """Classify all Hassett discriminants 6 < d <= max_d."""
    if max_d < 8:
        raise ValueError("max_d must be >= 8")
    special = [d for d in range(8, max_d + 1) if is_hassett_special(d)]
    admissible = [d for d in special if is_hassett_admissible_k3(d)]
    non_admissible = [d for d in special if not is_hassett_admissible_k3(d)]

    # Verify exact Gram determinants and positive-definiteness (Hodge-Riemann on H^{2,2})
    all_gram_ok = True
    for d in special:
        M = hassett_gram_matrix(d)
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        if det != d or M[0][0] <= 0 or det <= 0:
            all_gram_ok = False

    return {
        "schema": "UNA_HODGE_CUBIC_FOURFOLD_HASSETT_V0_1",
        "authorship_provenance": AUTHORSHIP_PROVENANCE,
        "epistemic_abstention": EPISTEMIC_ABSTENTION,
        "max_d": max_d,
        "special_count": len(special),
        "admissible_k3_discriminants": admissible,
        "first_10_non_admissible": non_admissible[:10],
        "landmark_gram_matrices": {
            "C_8_contains_plane": hassett_gram_matrix(8),
            "C_14_pfaffian_k3": hassett_gram_matrix(14),
            "C_26_admissible_k3": hassett_gram_matrix(26),
        },
        "all_hodge_riemann_gram_verified": all_gram_ok,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(classify_hassett_divisors(100), indent=2))

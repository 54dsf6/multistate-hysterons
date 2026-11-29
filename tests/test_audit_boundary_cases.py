#!/usr/bin/env python3
"""Regression tests for the exact counterexamples discovered during independent audit
(docs/reaudit_T1a_v2.md §§2–3) plus positive sanity checks for v3 proof lemmas.
"""
from fractions import Fraction


def test_p0a_non_monotone_1d_non_uniqueness():
    """Audit §2: S={0,1,2}, d=(2,-1), a=(3,0), H=1 -> state 1 has BOTH up & down enabled,
    reaching two distinct strictly stable final states (2 and 0)!
    Demonstrates why Lemma 4a MUST start from a state strictly stable at H0 before monotone H-change.
    """
    S = [0, 1, 2]
    d = [Fraction(2), Fraction(-1)]
    a = [Fraction(3), Fraction(0)]
    H = Fraction(1)
    # Link hysteresis holds: d_k < a_k
    assert d[0] < a[0] and d[1] < a[1]
    # From state 1 at H=1:
    assert H < d[0], "1 -> 0 must be enabled"
    assert H > a[1], "1 -> 2 must be enabled"
    # Both endpoints 0 and 2 are strictly stable at H=1:
    assert H < a[0], "0 must be strictly stable at H=1"
    assert H > d[1], "2 must be strictly stable at H=1"
    print("[PASS] P0-A audit counterexample verified: state 1 at H=1 reaches both stable 0 and stable 2.")


def test_p0b_unidirectional_simultaneous_trigger_ambiguity():
    """Audit §3: C12=0, C21=-2, G-turn holds but G-cross fails at U=0.
    At U=0+eps (eps=1/100), (0,0) has two deterministic relaxation paths ending in
    (1,0) vs (1,2), demonstrating why G-cross (Theta1 cap Theta2 = empty) is required for Lemma 4b.
    """
    d1 = [Fraction(-1, 2)]
    a1 = [Fraction(0)]
    d2 = [Fraction(-1), Fraction(-3)]
    a2 = [Fraction(0), Fraction(0)]
    C21 = Fraction(-2)
    U_min, U_max = Fraction(-3, 4), Fraction(1, 2)
    # Verify G-turn: all external thresholds are {-3,-1,-1/2,0,1,2}, neither U_min nor U_max is in set
    all_th = {d1[0], a1[0]} | {th - C21 * s1 for th in d2 + a2 for s1 in (0, 1)}
    assert U_min not in all_th and U_max not in all_th
    # Verify G-cross FAILS: 0 in Theta1 cap Theta2
    theta1 = {d1[0], a1[0]}
    theta2 = {th - C21 * s1 for th in d2 + a2 for s1 in (0, 1)}
    assert Fraction(0) in (theta1 & theta2)

    eps = Fraction(1, 100)
    U = eps

    def enabled_moves(s):
        s1, s2 = s
        h1 = U
        h2 = U + C21 * s1
        moves = []
        if s1 == 0 and h1 > a1[0]: moves.append((1, s2))
        if s1 == 1 and h1 < d1[0]: moves.append((0, s2))
        if s2 < 2 and h2 > a2[s2]: moves.append((s1, s2 + 1))
        if s2 > 0 and h2 < d2[s2 - 1]: moves.append((s1, s2 - 1))
        return moves

    # Path A: (0,0) -> (1,0) (stable)
    assert (1, 0) in enabled_moves((0, 0))
    assert enabled_moves((1, 0)) == []
    # Path B: (0,0) -> (0,1) -> (0,2) -> (1,2) (stable)
    assert (0, 1) in enabled_moves((0, 0))
    assert (0, 2) in enabled_moves((0, 1))
    assert (1, 2) in enabled_moves((0, 2))
    assert enabled_moves((1, 2)) == []
    print("[PASS] P0-B audit counterexample verified: (0,0) at U=0+ reaches both stable (1,0) and (1,2).")


if __name__ == "__main__":
    test_p0a_non_monotone_1d_non_uniqueness()
    test_p0b_unidirectional_simultaneous_trigger_ambiguity()

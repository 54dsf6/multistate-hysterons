#!/usr/bin/env python3
"""Regression tests for:
1. Historical audit counterexamples (docs/reaudit_T1a_v2.md §§2–3)
2. Positive forward verification of T1a v3.1 lemmas (docs/audit_round3_T1a_v3_T3.md §3):
   - Lemma 4a(3): non-monotone 1D partial-relaxation invariance from a strictly stable state
   - Branch B: G-cross unidirectional interleaving invariance across ALL valid schedules
   - Branch C: Decoupled simultaneous trigger tie-invariance under MODEL_SPEC v1.2 (W, D)
"""
from fractions import Fraction


def test_p0a_non_monotone_1d_non_uniqueness():
    d = [Fraction(2), Fraction(-1)]
    a = [Fraction(3), Fraction(0)]
    H = Fraction(1)
    assert d[0] < a[0] and d[1] < a[1]
    assert H < d[0] and H > a[1]
    assert H < a[0] and H > d[1]
    print("[PASS] Historical counterexample P0-A: unstable state 1 at H=1 reaches both 0 and 2.")


def test_p0b_unidirectional_simultaneous_trigger_ambiguity():
    d1, a1 = [Fraction(-1, 2)], [Fraction(0)]
    d2, a2 = [Fraction(-1), Fraction(-3)], [Fraction(0), Fraction(0)]
    C21 = Fraction(-2)
    U_min, U_max = Fraction(-3, 4), Fraction(1, 2)
    theta1 = {d1[0], a1[0]}
    theta2 = {th - C21 * s1 for th in d2 + a2 for s1 in (0, 1)}
    assert U_min not in (theta1 | theta2) and U_max not in (theta1 | theta2)
    assert Fraction(0) in (theta1 & theta2)
    U = Fraction(1, 100)

    def enabled_moves(s):
        s1, s2 = s
        h1, h2 = U, U + C21 * s1
        mv = []
        if s1 == 0 and h1 > a1[0]: mv.append((1, s2))
        if s1 == 1 and h1 < d1[0]: mv.append((0, s2))
        if s2 < 2 and h2 > a2[s2]: mv.append((s1, s2 + 1))
        if s2 > 0 and h2 < d2[s2 - 1]: mv.append((s1, s2 - 1))
        return mv

    assert (1, 0) in enabled_moves((0, 0)) and enabled_moves((1, 0)) == []
    assert (0, 1) in enabled_moves((0, 0)) and (0, 2) in enabled_moves((0, 1))
    assert (1, 2) in enabled_moves((0, 2)) and enabled_moves((1, 2)) == []
    print("[PASS] Historical counterexample P0-B: G-cross violation yields two stable outcomes (1,0) vs (1,2).")


def test_forward_lemma4a3_partial_relaxation_nonmonotone():
    """Positive forward test: 5-state NON-MONOTONE 1D hysteron starting from strictly stable state at H0,
    exhaustively testing ALL possible partial-relaxation step counts at intermediate fields H1 < H2 < H3."""
    q = 5
    # Strongly non-monotone thresholds (with d_k < a_k on every link):
    d = [Fraction(-2), Fraction(1), Fraction(-1), Fraction(3)]
    a = [Fraction(1), Fraction(2), Fraction(0), Fraction(5)]
    assert all(d[k] < a[k] for k in range(q - 1))
    H_seq = [Fraction(-3), Fraction(3, 2), Fraction(5, 2), Fraction(4)]
    # Start at s=0 (strictly stable at H0=-3 since -3 < a[0]=1)
    assert H_seq[0] < a[0]

    def enabled_1d(s, H):
        mv = []
        if s < q - 1 and H > a[s]: mv.append(s + 1)
        if s > 0 and H < d[s - 1]: mv.append(s - 1)
        return mv

    # DFS over ALL partial relaxation choices at H1, H2, followed by full relaxation at H3
    finals = set()
    def dfs(stage, s):
        H = H_seq[stage]
        if stage < len(H_seq) - 1:
            # Option 0: stop relaxing at this intermediate stage and advance to stage+1
            dfs(stage + 1, s)
            # Option 1: take any enabled step at this stage
            for nxt in enabled_1d(s, H):
                assert nxt > s, f"Downward move should never be enabled during monotone increase! {s}->{nxt}"
                dfs(stage, nxt)
        else:
            mvs = enabled_1d(s, H)
            if not mvs:
                finals.add(s)
            else:
                for nxt in mvs:
                    assert nxt > s
                    dfs(stage, nxt)

    dfs(1, 0)
    # Expected unique outcome: smallest m >= 0 with a[m] > H3=4 -> m=3 (a[3]=5 > 4, while a[0]=1,a[1]=2,a[2]=0 < 4)
    assert finals == {3}, f"Expected unique outcome {{3}}, got {finals}"
    print("[PASS] Forward test Lemma 4a(3): ALL partial-relaxation schedules on 5-state non-monotone 1D converge uniquely to s=3.")


def test_forward_branchB_gcross_all_interleavings():
    """Positive forward test: Unidirectional C12=0, C21=-2 with non-monotone 3-state unit 1 & 4-state unit 2
    satisfying G-cross; exhaustively verify ALL interleaving schedules at a unit-1 cascade yield the exact same outcome."""
    # Unit 1 (3-state non-monotone): a1=(1, 0), d1=(-1, -2) -> at U*=1+, s1 cascades 0 -> 1 -> 2
    a1, d1 = [Fraction(1), Fraction(0)], [Fraction(-1), Fraction(-2)]
    # Unit 2 (4-state non-monotone): choose thresholds avoiding 1 + C21*s1 = {1, -1, -3}
    a2 = [Fraction(1, 2), Fraction(-3, 2), Fraction(2)]
    d2 = [Fraction(-1, 2), Fraction(-5, 2), Fraction(-7, 2)]
    C21 = Fraction(-2)
    theta1 = set(a1 + d1)
    theta2 = {th - C21 * s1 for th in a2 + d2 for s1 in (0, 1, 2)}
    assert theta1.isdisjoint(theta2), f"G-cross violated: {theta1 & theta2}"

    # At U = 1 + eps (eps = 1/100), start from (0, 3) which is strictly stable at U=1- (h2 = 1 > d2[2] = -7/2)
    U = Fraction(101, 100)
    assert Fraction(1) > d2[2]

    def enabled(s):
        s1, s2 = s
        h1, h2 = U, U + C21 * s1
        mv = []
        if s1 < 2 and h1 > a1[s1]: mv.append((s1 + 1, s2))
        if s1 > 0 and h1 < d1[s1 - 1]: mv.append((s1 - 1, s2))
        if s2 < 3 and h2 > a2[s2]: mv.append((s1, s2 + 1))
        if s2 > 0 and h2 < d2[s2 - 1]: mv.append((s1, s2 - 1))
        return mv

    finals = set()
    def dfs(s):
        mvs = enabled(s)
        if not mvs:
            finals.add(s)
        else:
            for nxt in mvs:
                dfs(nxt)

    dfs((0, 3))
    # Final h2 at s1=2 is 1 - 4 = -3. From s2=3: d2[2]=-7/2 < -3, so s2 stays 3! Wait: let's also test s2=2 (d2[1]=-5/2 > -3 -> drops to 1 -> d2[0]=-1/2 > -3 -> drops to 0!)
    assert len(finals) == 1
    finals2 = set()
    # Test from (0, 2): strictly stable at U=1 (h2=1 > d2[1]=-5/2, h2=1 < a2[2]=2)
    assert d2[1] < Fraction(1) < a2[2]
    def dfs2(s):
        mvs = enabled(s)
        if not mvs: finals2.add(s)
        else:
            for nxt in mvs: dfs2(nxt)
    dfs2((0, 2))
    assert finals2 == {(2, 0)}, f"Expected unique outcome {{(2,0)}}, got {finals2}"
    print("[PASS] Forward test Branch B (G-cross): ALL interleaving schedules from (0,2) converge uniquely to (2,0).")


def test_forward_branchC_decoupled_simultaneous_trigger():
    """Positive forward test (Audit §2.3): Two decoupled binary units S_i={0,1}, b=0, C=0, a_i=0, d_i=-1,
    drive [-2, 1]. At U=0+ both units trigger simultaneously; ALL interleavings yield (1,1), and T=1."""
    U_up = Fraction(1, 100)
    U_dn = Fraction(-101, 100)
    def reach(s0, U):
        finals = set()
        def dfs(s):
            s1, s2 = s
            mvs = []
            if s1 == 0 and U > 0: mvs.append((1, s2))
            if s1 == 1 and U < -1: mvs.append((0, s2))
            if s2 == 0 and U > 0: mvs.append((s1, 1))
            if s2 == 1 and U < -1: mvs.append((s1, 0))
            if not mvs: finals.add(s)
            else:
                for nx in mvs: dfs(nx)
        dfs(s0)
        return finals

    assert reach((0, 0), U_up) == {(1, 1)}
    assert reach((1, 1), U_dn) == {(0, 0)}
    print("[PASS] Forward test Branch C (decoupled simultaneous trigger): ALL tie orders yield (0,0)->(1,1)->(0,0), T=1.")


if __name__ == "__main__":
    test_p0a_non_monotone_1d_non_uniqueness()
    test_p0b_unidirectional_simultaneous_trigger_ambiguity()
    test_forward_lemma4a3_partial_relaxation_nonmonotone()
    test_forward_branchB_gcross_all_interleavings()
    test_forward_branchC_decoupled_simultaneous_trigger()

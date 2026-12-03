#!/usr/bin/env python3
"""Independent-implementation equivalence test (transcription check).

Purpose (registered in VERIFICATION-LOG Addendum 14): `test_rationality_ratio.py`
verifies that `rationality_ratio.py` is internally consistent — code against its
own stated properties. That cannot catch a *transcription* divergence, where the
code and the paper both look right but differ from each other. This file closes
that gap: the functions below were written as a direct, naive transcription of
the equations as the paper states them (v2.3, §3.7) —

    Z(t) = (1/V) * [ (Δc + U) * g(N) - Fₛ - (Cᵢ/τ) * e^(−t/τ) ]
    g(N) = (N/N_crit)^γ / (1 + (N/N_crit)^γ)
    P(t) = 1 / (1 + e^(−Z(t)))
    R    = (Δc + U) / (Fₛ + Cᵢ/τ)

— deliberately WITHOUT the production module's overflow guards, log-space gate,
or refusal logic, and without copying any line of it. The harness then compares
the two implementations over a large random sample of the registered domain
(restricted to moderate magnitudes, where the naive transcription is itself
numerically exact; extreme-magnitude behavior is the production module's own
test suite's job).

Agreement bound: relative difference ≤ 1e-12 on R, g, Z and P for every draw.
Any disagreement means the production code and the paper's equations have
diverged, and is a defect regardless of which side is "right".

Run:  python3 test_independent_implementation.py   (exit 0 = all pass)
"""

import math
import random
import sys

# --- Independent (naive) transcription of Paper v2.3 §3.7 --------------------

def R_paper(dc, u, fs, ci, tau):
    return (dc + u) / (fs + ci / tau)


def g_paper(n, n_crit, gamma):
    x = (n / n_crit) ** gamma
    return x / (1 + x)


def Z_paper(dc, u, fs, ci, tau, v, n, n_crit, gamma, t):
    return (1 / v) * ((dc + u) * g_paper(n, n_crit, gamma)
                      - fs - (ci / tau) * math.exp(-t / tau))


def P_paper(z):
    return 1 / (1 + math.exp(-z))


# --- Harness ------------------------------------------------------------------

def main() -> int:
    from rationality_ratio import (rationality_ratio, network_gate,
                                   adoption_pressure, sigmoid)

    rng = random.Random(20261107)
    failures = 0
    N_DRAWS = 50_000

    def rel(a, b):
        scale = max(abs(a), abs(b), 1e-30)
        return abs(a - b) / scale

    worst = 0.0
    for i in range(N_DRAWS):
        # Moderate-magnitude sample of the registered domain (A6 honored).
        dc = rng.uniform(0.0, 5_000.0)
        u = rng.uniform(-dc, 5_000.0)          # dc + U >= 0
        fs = rng.uniform(0.0, 5_000.0)
        ci = rng.uniform(0.0, 50_000.0)
        tau = rng.uniform(0.5, 48.0)
        if fs + ci / tau <= 1e-9:               # R defined
            fs += 1.0
        v = rng.uniform(0.5, 5_000.0)
        n = rng.uniform(0.0, 2_000_000.0)       # includes a neighborhood of 0
        n_crit = rng.uniform(1.0, 2_000_000.0)
        gamma = rng.uniform(0.1, 4.0)
        t = rng.uniform(0.0, 120.0)

        r_a = rationality_ratio(dc, u, fs, ci, tau)
        r_b = R_paper(dc, u, fs, ci, tau)

        g_a = network_gate(n, n_crit, gamma)
        g_b = g_paper(n, n_crit, gamma)  # 0.0**gamma = 0.0 for gamma > 0, so n = 0 agrees too

        z_a, p_a, _ = adoption_pressure(dc, u, fs, ci, tau, v, n, n_crit, gamma, t)
        z_b = Z_paper(dc, u, fs, ci, tau, v, n, n_crit, gamma, t)
        if abs(z_b) <= 700.0:
            p_diff = rel(p_a, P_paper(z_b))
        else:
            # The naive transcription overflows here; mathematically P saturates.
            # The production module must agree with the mathematical limit.
            p_diff = 0.0 if p_a == (1.0 if z_b > 0 else 0.0) else 1.0

        d = max(rel(r_a, r_b), rel(g_a, g_b), rel(z_a, z_b), p_diff)
        worst = max(worst, d)
        if d > 1e-12:
            failures += 1
            if failures <= 5:
                p_b_print = P_paper(z_b) if abs(z_b) <= 700.0 else float("nan")
                print(f"DIVERGENCE at draw {i}: rel={d:.3e} "
                      f"(R {r_a} vs {r_b}; g {g_a} vs {g_b}; Z {z_a} vs {z_b}; P {p_a} vs {p_b_print})")

    status = "PASS" if failures == 0 else "FAIL"
    print(f"{status}  independent transcription vs production module: "
          f"{N_DRAWS} draws, {failures} divergences, worst rel diff {worst:.3e}")

    # Boundary pins, computed from the paper's equations alone:
    checks = [
        ("g(N_crit) = 1/2 (paper §3.7)", abs(g_paper(123.0, 123.0, 2.7) - 0.5) < 1e-15),
        ("g(0) = 0 on the registered domain", g_paper(0.0, 10.0, 1.5) == 0.0
         and network_gate(0.0, 10.0, 1.5) == 0.0),
        ("docstring example from paper equations: Z(1) = -2.815",
         abs(Z_paper(800, 400, 500, 2000, 3, 300, 50000, 200000, 1.5, 1) - (-2.815)) < 0.001),
        ("docstring example from paper equations: P = 0.057",
         abs(P_paper(Z_paper(800, 400, 500, 2000, 3, 300, 50000, 200000, 1.5, 1)) - 0.057) < 0.001),
        ("Z(0)>0 <=> R>1/g on the independent implementation (5k draws)", all(
            ((Z_paper(dc, u, fs, ci, tau, v, n, nc, gm, 0.0) > 0)
             == (R_paper(dc, u, fs, ci, tau) > 1 / g_paper(n, nc, gm)))
            for dc, u, fs, ci, tau, v, n, nc, gm in (
                (rng.uniform(0, 1000), rng.uniform(0, 1000), rng.uniform(0.1, 1000),
                 rng.uniform(0.1, 10000), rng.uniform(0.5, 48), rng.uniform(0.5, 1000),
                 rng.uniform(0.1, 1e6), rng.uniform(0.1, 1e6), rng.uniform(0.1, 4))
                for _ in range(5000)))),
    ]
    ok = failures == 0
    for name, passed in checks:
        print(("PASS  " if passed else "FAIL  ") + name)
        ok = ok and passed

    print("\nALL TESTS PASS" if ok else "\nFAILURES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

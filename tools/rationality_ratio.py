#!/usr/bin/env python3
"""PED cardinal-only calculator: Rationality Ratio R and adoption pressure P(t).

Model form: the corrected October 2026 specification (Paper v2.3, §3.7) —
bounded network gate, flow-consistent cost term:

    R    = (dc + U) / (Fs + Ci / tau)
    g(N) = (N / N_crit)**gamma / (1 + (N / N_crit)**gamma)        # gate in [0,1); g(0) = 0
    Z(t) = (1/V) * [ (dc + U) * g(N) - Fs - (Ci / tau) * exp(-t / tau) ]
    P(t) = 1 / (1 + exp(-Z(t)))

Under this form the correspondence is exact at every point of the domain with
N > 0:  Z(0) > 0  <=>  R > 1/g(N)  (verified over 20,000 random draws by the
accompanying test suite). In the saturation limit (g -> 1) this reduces to
R > 1 <=> Z(0) > 0. Away from saturation the gate discounts the benefit side
(g = 1/2 at N = N_crit), so R > 1 with low P is not a contradiction — it is the
early-stage configuration the paper describes (fundamentals favorable, network
position suppressing adoption). This tool prints that explanation rather than
leaving the two numbers to be narrated apart.

================================ THE ORDINAL RULE ================================
These formulas are defined ONLY for CARDINAL inputs: quantities measured in
natural units (e.g., cost savings per user-period, implementation cost in the
same unit's stock equivalent, counts of quality-filtered users).

PED's 0-4 anchored rubric scores are ORDINAL. Addition, subtraction, and
division are not defined on ordinal data: the "distance" between Fs=2 and
Fs=3 has no stable meaning. Plugging rubric scores into these formulas
produces numbers that look precise and mean nothing. This is the most common
error made with the framework (documented repeatedly in the project's own
history, by humans and AI assistants alike).

Ordinal path  -> directional verdicts (MIGRATE / SPLIT / RETAIN) + sensitivity
                 sweep, per methodology/rubrics-and-anchors.md. Not this tool.
Cardinal path -> this tool, with every input sourced per integrity rule R1.

As a guard, inputs where dc, U, Fs, and Ci are ALL integers in {0,1,2,3,4}
are refused unless --not-rubric-scores is passed, because that pattern is
almost always rubric scores being misused.
==================================================================================

Domain restrictions (Paper §3.7): V > 0, gamma > 0, tau > 0, N >= 0 with
N_crit > 0, t >= 0, Fs + Ci/tau > 0, and dc + U >= 0 (assumption A6).
Violations are refused, not silently computed.

Example (illustrative values only, labeled per R1 -- not measurements):

    python3 rationality_ratio.py --dc 800 --u 400 --fs 500 --ci 2000 \
        --tau 3 --v 300 --n 50000 --n-crit 200000 --gamma 1.5 --t 1
"""

import argparse
import math
import sys


def _require_finite(**kwargs):
    bad = [k for k, v in kwargs.items() if not math.isfinite(v)]
    if bad:
        raise ValueError(f"non-finite input(s) {', '.join(bad)} — every input must be a finite number.")


def rationality_ratio(dc: float, u: float, fs: float, ci: float, tau: float) -> float:
    _require_finite(dc=dc, u=u, fs=fs, ci=ci, tau=tau)
    if tau <= 0:
        raise ValueError("tau must be positive (domain restriction, paper §3.7).")
    # R is invariant to a common positive rescaling of (dc, u, fs, ci); rescale
    # internally near float limits so that invariance holds over the full finite domain.
    s = max(abs(dc), abs(u), abs(fs), abs(ci), 1.0)
    if s > 1e150:
        dc, u, fs, ci = dc / s, u / s, fs / s, ci / s
    denom = fs + ci / tau
    if denom <= 0:
        raise ValueError("Fs + Ci/tau must be positive (costs cannot be zero or negative).")
    if dc + u < 0:
        raise ValueError("dc + U must be >= 0 (assumption A6, paper §3.7).")
    return (dc + u) / denom


def network_gate(n: float, n_crit: float, gamma: float) -> float:
    """Bounded gate g(N) in [0,1): g(0) = 0, g = 1/2 at N = N_crit (assumption A3)."""
    _require_finite(n=n, n_crit=n_crit, gamma=gamma)
    if n_crit <= 0 or n < 0:
        raise ValueError("N must be >= 0 and N_crit > 0.")
    if gamma <= 0:
        raise ValueError("gamma must be positive (domain restriction, paper §3.7).")
    if n == 0 or n / n_crit == 0.0:
        return 0.0  # exact zero, or underflow of N/N_crit at extreme magnitudes: gate numerically closed
    # Compute in log space to avoid overflow for extreme N/N_crit ratios.
    log_x = gamma * math.log(n / n_crit)
    if log_x > 700:
        return 1.0
    x = math.exp(log_x)
    return x / (1.0 + x)


def sigmoid(z: float) -> float:
    """Overflow-safe logistic function."""
    if math.isnan(z):
        raise ValueError("Z is NaN — an input is not a finite number.")
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))  # exp(-z) cannot overflow for z >= 0
    ez = math.exp(z) if z > -709 else 0.0
    return ez / (1.0 + ez)


def adoption_pressure(dc, u, fs, ci, tau, v, n, n_crit, gamma, t):
    _require_finite(dc=dc, u=u, fs=fs, ci=ci, tau=tau, v=v, t=t)
    if tau <= 0:
        raise ValueError("tau must be positive (domain restriction, paper §3.7).")
    if fs + ci / tau <= 0:
        raise ValueError("Fs + Ci/tau must be positive (domain restriction, methodology model-form note).")
    if v <= 0:
        raise ValueError("V must be positive (domain restriction, paper §3.7).")
    if t < 0:
        raise ValueError("t must be >= 0 (domain restriction, paper §3.7).")
    if dc + u < 0:
        raise ValueError("dc + U must be >= 0 (assumption A6, paper §3.7).")
    g = network_gate(n, n_crit, gamma)
    # Z is invariant to a common rescaling of (dc, u, fs, ci, v) (paper §3.7);
    # rescale internally near float limits so the identity holds over the full
    # finite domain, and divide the bracket by v (never multiply by 1/v, which
    # overflows for tiny valid v and turns a zero bracket into NaN).
    s = max(abs(dc), abs(u), abs(fs), abs(ci), abs(v), 1.0)
    if s > 1e150:
        dc, u, fs, ci, v = dc / s, u / s, fs / s, ci / s, v / s
    z = ((dc + u) * g - fs - (ci / tau) * math.exp(-t / tau)) / v
    return z, sigmoid(z), g


def looks_like_rubric_scores(*values) -> bool:
    return all(float(v).is_integer() and 0 <= v <= 4 for v in values)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="PED cardinal-only calculator (see module docstring: THE ORDINAL RULE).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    ap.add_argument("--dc", type=float, required=True,
                    help="Efficiency gradient, net utility per user-period (cardinal, sourced)")
    ap.add_argument("--u", type=float, required=True,
                    help="Non-efficiency utility, same unit per user-period (cardinal, sourced; "
                         "durability classified separately)")
    ap.add_argument("--fs", type=float, required=True,
                    help="Resistance, same unit per user-period (cardinal, sourced)")
    ap.add_argument("--ci", type=float, required=True,
                    help="Implementation cost, stock equivalent of the same unit (cardinal, sourced); "
                         "measured as the launch-date stock, entering Z as the flow Ci/tau")
    ap.add_argument("--tau", type=float, required=True,
                    help="Amortization time in periods (> 0). No default: METHODOLOGY §8.2 registers "
                         "segment-specific defaults (retail 6, professional/institutional 12, builders 24 "
                         "months) — pass the applicable one explicitly.")
    ap.add_argument("--v", type=float, default=None,
                    help="Uncertainty (noise) scale, same unit (required for P(t)); "
                         "V=1 is the registered normalization when no volatility measure is used")
    ap.add_argument("--n", type=float, default=None, help="Quality-filtered adoption (R4)")
    ap.add_argument("--n-crit", type=float, default=None, help="Critical-mass threshold, same unit as --n")
    ap.add_argument("--gamma", type=float, default=None,
                    help="Network-effect exponent (> 0, assumption A3). No default: gamma is "
                         "category-specific (paper §3.7) — required whenever P(t) is computed.")
    ap.add_argument("--t", type=float, default=None,
                    help="Time since availability (periods). No default: evaluation time is "
                         "registered per case (paper §3.7) — required whenever P(t) is computed.")
    ap.add_argument("--not-rubric-scores", action="store_true",
                    help="Affirm that dc/u/fs/ci are cardinal measurements that merely "
                         "happen to be small integers, not 0-4 rubric scores.")
    args = ap.parse_args()

    finiteness = {"--dc": args.dc, "--u": args.u, "--fs": args.fs, "--ci": args.ci,
                  "--tau": args.tau, "--v": args.v, "--n": args.n,
                  "--n-crit": args.n_crit, "--gamma": args.gamma, "--t": args.t}
    bad = [k for k, x in finiteness.items() if x is not None and not math.isfinite(x)]
    if bad:
        sys.stderr.write(f"REFUSED: non-finite input(s) {', '.join(bad)} — every input must be a finite number.\n")
        return 2
    if args.dc + args.u < 0:
        sys.stderr.write("REFUSED: dc + U must be >= 0 (assumption A6, paper §3.7) — "
                         "this binds R as well as P(t).\n")
        return 2

    if looks_like_rubric_scores(args.dc, args.u, args.fs, args.ci) and not args.not_rubric_scores:
        sys.stderr.write(
            "REFUSED: dc, u, fs, ci are all integers in 0-4 - this pattern is almost always\n"
            "ordinal rubric scores, on which these formulas are undefined (see THE ORDINAL RULE\n"
            "in this file and in README.md). Use the directional path for rubric scores.\n"
            "If these truly are cardinal measurements, re-run with --not-rubric-scores.\n"
        )
        return 2

    try:
        r = rationality_ratio(args.dc, args.u, args.fs, args.ci, args.tau)
    except ValueError as e:
        sys.stderr.write(f"REFUSED: {e}\n")
        return 2
    print(f"Rationality Ratio R = {r:.3f}   "
          f"({'per-period benefits exceed per-period switching costs' if r > 1 else 'costs exceed benefits'})")

    if args.v is not None and args.n is not None and args.n_crit is not None:
        if args.gamma is None or args.t is None:
            sys.stderr.write("REFUSED: P(t) requires explicit --gamma and --t — gamma is "
                             "category-specific and the evaluation time is registered per case "
                             "(paper §3.7, methodology §8.2); no defaults are supplied.\n")
            return 2
        try:
            z, p, g = adoption_pressure(args.dc, args.u, args.fs, args.ci, args.tau,
                                        args.v, args.n, args.n_crit, args.gamma, args.t)
        except ValueError as e:
            sys.stderr.write(f"REFUSED: {e}\n")
            return 2
        print(f"g(N) = {g:.3f}   Z(t={args.t:g}) = {z:.3f}   P(adoption pressure) = {p:.3f}")
        if r > 1 and p < 0.5:
            print("Note: R > 1 with P < 0.5 is not a contradiction — the network gate "
                  f"(g = {g:.3f}) is discounting favorable fundamentals. R > 1 <=> Z(0) > 0 "
                  "only at gate saturation (g -> 1). See paper §3.7.")
        print("Reminder (R3): report P as a range under stated assumptions, never as a "
              "point estimate with implied precision. P is an instantaneous pressure index, "
              "not a cumulative 'migrated by t' probability.")
    else:
        print("P(t) not computed: provide --v, --n and --n-crit for the full model.")

    print("R1 check: every input above must have a named source+date or be labeled "
          "an assumption in the accompanying analysis.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

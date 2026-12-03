#!/usr/bin/env python3
"""Automated equivalence tests for rationality_ratio.py against the paper's §3.7.
Run: python3 test_rationality_ratio.py  (exits non-zero on any failure)."""
import math, os, subprocess, sys
SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rationality_ratio.py")
from rationality_ratio import rationality_ratio, network_gate, adoption_pressure, sigmoid, looks_like_rubric_scores

def close(a, b, tol=1e-9): return abs(a - b) <= tol
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL "), name)
    if not cond: fails.append(name)

# gate properties (paper §3.7 / A3)
check("g(0)=0", network_gate(0, 100, 1.5) == 0.0)
check("g(N_crit)=1/2 exactly, any gamma", all(close(network_gate(7, 7, g), 0.5) for g in (0.3, 1, 2.7, 10)))
check("g bounded [0,1) and monotone", 0 < network_gate(1, 100, 2) < network_gate(50, 100, 2) < network_gate(1e6, 100, 2) <= 1.0)
check("g overflow-safe at 1e300/1e-300", close(network_gate(1e300, 1e-300, 5), 1.0))
# cost integral: ∫(Ci/τ)e^(-t/τ)dt = Ci (numeric)
ci, tau = 2000.0, 3.0
integral = sum((ci/tau)*math.exp(-t/tau)*0.001 for t in [i*0.001 for i in range(200000)])
check("cost flow integrates to Ci (±0.1%)", abs(integral - ci) / ci < 1e-3)
# R <-> Z(0) correspondence: Z(0)>0 iff R>1/g (paper §3.7, V1 item 1)
import random
random.seed(7); ok = True
for _ in range(20000):
    dc,u,fs,cv = random.uniform(0,100), random.uniform(0,100), random.uniform(0.1,100), random.uniform(0.1,50)
    citau = random.uniform(0.1,100); n, ncrit, gam = random.uniform(0.01,1000), random.uniform(0.01,1000), random.uniform(0.1,4)
    g = network_gate(n, ncrit, gam)
    z,_,_ = adoption_pressure(dc,u,fs,citau* tau,tau,cv,n,ncrit,gam,0.0)
    r = rationality_ratio(dc,u,fs,citau*tau,tau)
    if (z > 1e-12) != (r > 1.0/g + 1e-12) and abs(z) > 1e-9: ok = False; break
check("Z(0)>0 <=> R>1/g(N) over 20k random draws", ok)
# sigmoid safety
check("sigmoid extremes", close(sigmoid(1e308),1.0) and close(sigmoid(-1e308),0.0) and close(sigmoid(0),0.5))
try: sigmoid(float('nan')); check("sigmoid NaN refused", False)
except ValueError: check("sigmoid NaN refused", True)
# domain guards
for kwargs, name in [ (dict(v=-1,t=1), "V<=0"), (dict(v=1,t=-5), "t<0") ]:
    try: adoption_pressure(10,1,1,3,1,kwargs["v"],10,5,1,kwargs["t"]); check(f"refuses {name}", False)
    except ValueError: check(f"refuses {name}", True)
try: network_gate(5,10,-1); check("refuses gamma<=0", False)
except ValueError: check("refuses gamma<=0", True)
try: adoption_pressure(-5,2,1,3,1,1,10,5,1,1); check("refuses dc+U<0 (A6)", False)
except ValueError: check("refuses dc+U<0 (A6)", True)
# ordinal guard (CLI-level)
r = subprocess.run([sys.executable, SCRIPT,"--dc","2","--u","3","--fs","1","--ci","4","--tau","3"], capture_output=True, text=True)
check("CLI refuses rubric-score pattern (exit 2)", r.returncode == 2 and ("ordinal" in r.stderr.lower()))
r = subprocess.run([sys.executable, SCRIPT,"--dc","nan","--u","1","--fs","1","--ci","3","--tau","3"], capture_output=True, text=True)
check("CLI refuses NaN (exit 2)", r.returncode == 2 and "REFUSED" in r.stderr)
# API-level A6 (external review I-3: the importable function must enforce the domain itself)
try: rationality_ratio(-2,1,1,0,1); check("API refuses dc+U<0 (A6) in rationality_ratio()", False)
except ValueError: check("API refuses dc+U<0 (A6) in rationality_ratio()", True)
r = subprocess.run([sys.executable, SCRIPT,"--dc","800","--u","400","--fs","500","--ci","2000","--tau","3","--v","300","--n","50000","--n-crit","200000"], capture_output=True, text=True)
check("CLI refuses P-path without explicit --gamma/--t (exit 2)", r.returncode == 2 and "gamma" in r.stderr)
# API finiteness guards (referee S-pass: public functions refuse non-finite inputs)
for f_name, call in [("rationality_ratio NaN", lambda: rationality_ratio(float("nan"),1,1,1,1)),
                     ("network_gate inf", lambda: network_gate(float("inf"),1,1)),
                     ("adoption_pressure denom<=0", lambda: adoption_pressure(2,1,0,0,1,1,10,5,1,0))]:
    try: call(); check(f"API refuses {f_name}", False)
    except ValueError: check(f"API refuses {f_name}", True)
check("gate underflow returns 0.0, not an error", network_gate(1e-300, 1e300, 1.0) == 0.0)
# E-02 regression (terminal audit): common-rescaling invariance at float extremes
r_base = rationality_ratio(0.8, 0.4, 0.8, 0.6, 1.0)
r_scaled = rationality_ratio(1.2e308, 6e307, 1.2e308, 9e307, 1.0)
check("R invariant under common rescaling at 1e308 scale", abs(r_base - r_scaled) < 1e-9)
zb, pb, _ = adoption_pressure(0.8, 0.4, 0.8, 0.6, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0)
zs, ps, _ = adoption_pressure(1.2e308, 6e307, 1.2e308, 9e307, 1.0, 1.5e308, 1.0, 1.0, 1.0, 0.0)
check("Z and P invariant under common rescaling incl. V", abs(zb - zs) < 1e-9 and abs(pb - ps) < 1e-9)
z0, p0, _ = adoption_pressure(2, 0, 0.5, 0.5, 1, 1e-309, 1, 1, 1, 0)
check("zero net-benefit bracket with tiny valid V gives Z=0, P=0.5", z0 == 0.0 and p0 == 0.5)
# docstring example reproduces V1's recorded values
z,p,g = adoption_pressure(800,400,500,2000,3,300,50000,200000,1.5,1)
check("docstring example: g=0.111, Z=-2.815, P=0.057", abs(g-0.1111)<5e-4 and abs(z+2.8145)<5e-3 and abs(p-0.0566)<5e-3)
print(f"\n{len(fails)} failures" if fails else "\nALL TESTS PASS")
sys.exit(1 if fails else 0)

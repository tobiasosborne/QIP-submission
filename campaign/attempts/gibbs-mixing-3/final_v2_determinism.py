#!/usr/bin/env python3
"""
final_v2_determinism.py -- provenance check for the repairs round.

Runs the V5/V6 instance sweep of final_v2_checks.py TWICE, under two different
PYTHONHASHSEED values, and asserts the summary statistics are bit-identical.

Reason: the first draft of V5/V6 seeded its random Hamiltonians with
`np.random.default_rng(hash((kind, n, ...)))`.  Python randomises `hash` per
process for tuples containing strings, so two runs of the same script produced
different instances (max ||D||/n of 2.779 and 2.786).  The seed is now
deterministic; this script proves it.
"""
import os
import subprocess
import sys
import json

DRIVER = r'''
import numpy as np, json, sys
src = open("final_v2_checks.py").read()
head = src.split("# ======================================================================= V1")[0]
tail = src.split("# ======================================================================= V5/V6")[1]
ns = {}
exec(compile(head, "head", "exec"), ns)
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(tail, "tail", "exec"), ns)
res = ns["res"]
out = dict(
    n_instances=len(res),
    ours_min=min(x[4] for x in res),  ours_max=max(x[4] for x in res),
    pern_min=min(x[5] for x in res),  pern_max=max(x[5] for x in res),
    sub_min=min(x[6] for x in res),   sub_max=max(x[6] for x in res),
)
sys.stderr.write(json.dumps(out, sort_keys=True) + "\n")
'''

here = os.path.dirname(os.path.abspath(__file__))
results = []
for hs in ("0", "12345"):
    env = dict(os.environ, PYTHONHASHSEED=hs)
    p = subprocess.run([sys.executable, "-c", DRIVER], cwd=here, env=env,
                       capture_output=True, text=True)
    line = p.stderr.strip().splitlines()[-1]
    results.append(json.loads(line))
    print(f"PYTHONHASHSEED={hs:>6} : {line}")

a, b = results
print()
if a == b:
    print("PASS -- the V5/V6 sweep is reproducible across PYTHONHASHSEED values.")
    print(f"       112 instances, ||D||/((1/4)||T||+||T^dag[I]||) in "
          f"[{a['ours_min']:.3f}, {a['ours_max']:.3f}], "
          f"||D||/n in [{a['pern_min']:.3f}, {a['pern_max']:.3f}], "
          f"||S_c[D]||/||T^dag[I]|| in [{a['sub_min']:.4f}, {a['sub_max']:.4f}].")
else:
    print("FAIL -- results differ between hash seeds:")
    for k in sorted(a):
        if a[k] != b[k]:
            print(f"   {k}: {a[k]} vs {b[k]}")
    sys.exit(1)

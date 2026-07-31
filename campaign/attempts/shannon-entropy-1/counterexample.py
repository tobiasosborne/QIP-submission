"""
COUNTEREXAMPLE to the conjectured sharp modulus  g_{r^2}(delta) = h2(delta) + delta*log(r^2-1)
for quantum mutual information, r = min(dA,dB).

Explicit CLASSICAL (hence quantum, diagonal) family on [d] x [d]:

    P(0,0) = delta,   P(i,i) = (1-delta)/(d-1)   for i = 1..d-1,   all other cells 0.
    Q(i,i) = (1-delta)/(d-1)  for i = 1..d-1,     Q(i,j) = delta/(d(d-1))  for all i != j,
    Q(0,0) = 0.

Then TV(P,Q) = delta exactly, and for d >= 3 and delta small,
    I(X:Y)_P - I(X:Y)_Q  >  h2(delta) + delta*log(d^2-1).

Verified here in float and (independently) in 60-digit mpmath arithmetic.

Also: asymptotic slope check,  Delta I / (delta*log(1/delta)) -> 2(1 - 1/d).
"""
import numpy as np
from mpmath import mp, mpf, log as mlog

mp.dps = 60


# ---------- float implementation ----------
def Hf(p):
    p = np.asarray(p, float).ravel()
    p = p[p > 0]
    return float(-np.sum(p * np.log(p)))


def MIf(P):
    return Hf(P.sum(1)) + Hf(P.sum(0)) - Hf(P)


def tvf(P, Q):
    return 0.5 * float(np.abs(P - Q).sum())


def h2f(t):
    return 0.0 if t <= 0 or t >= 1 else float(-t * np.log(t) - (1 - t) * np.log(1 - t))


def gKf(delta, K):
    if K <= 1:
        return 0.0
    return h2f(delta) + delta * np.log(K - 1) if delta <= 1 - 1.0 / K else float(np.log(K))


def build(d, delta):
    P = np.zeros((d, d))
    Q = np.zeros((d, d))
    P[0, 0] = delta
    for i in range(1, d):
        P[i, i] = (1 - delta) / (d - 1)
        Q[i, i] = (1 - delta) / (d - 1)
    m = d * (d - 1)
    for i in range(d):
        for j in range(d):
            if i != j:
                Q[i, j] = delta / m
    return P, Q


# ---------- independent mpmath implementation ----------
def Hm(vals):
    s = mpf(0)
    for v in vals:
        if v > 0:
            s -= v * mlog(v)
    return s


def MIm(cells, d):
    """cells: dict (i,j)->mpf"""
    rows = [mpf(0)] * d
    cols = [mpf(0)] * d
    for (i, j), v in cells.items():
        rows[i] += v
        cols[j] += v
    return Hm(rows) + Hm(cols) - Hm(list(cells.values()))


def build_m(d, delta):
    delta = mpf(delta)
    P = {}
    Q = {}
    P[(0, 0)] = delta
    for i in range(1, d):
        P[(i, i)] = (1 - delta) / (d - 1)
        Q[(i, i)] = (1 - delta) / (d - 1)
    m = d * (d - 1)
    for i in range(d):
        for j in range(d):
            if i != j:
                Q[(i, j)] = delta / m
    return P, Q


def h2m(t):
    t = mpf(t)
    if t <= 0 or t >= 1:
        return mpf(0)
    return -t * mlog(t) - (1 - t) * mlog(1 - t)


def gKm(delta, K):
    delta = mpf(delta)
    if delta <= 1 - mpf(1) / K:
        return h2m(delta) + delta * mlog(K - 1)
    return mlog(K)


if __name__ == '__main__':
    print('=== explicit counterexample family, comparison with g_{d^2} ===')
    print(f'{"d":>3} {"delta":>10} {"DeltaI(float)":>15} {"DeltaI(mpmath)":>20} {"g_{d^2}":>14} '
          f'{"excess":>13} {"ratio":>8}')
    for d in [2, 3, 4, 5, 8]:
        for delta in [0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 1e-4]:
            P, Q = build(d, delta)
            assert abs(tvf(P, Q) - delta) < 1e-12, tvf(P, Q)
            val = MIf(P) - MIf(Q)
            Pm, Qm = build_m(d, delta)
            valm = MIm(Pm, d) - MIm(Qm, d)
            g = gKf(delta, d * d)
            gm = gKm(delta, d * d)
            print(f'{d:3d} {delta:10.5g} {val:15.9f} {str(valm)[:18]:>20} {g:14.9f} '
                  f'{float(valm-gm):13.3e} {val/g:8.4f}')
        print()

    print('=== asymptotic slope  DeltaI / (delta log(1/delta))  vs  2(1-1/d) ===')
    print(f'{"d":>3} ' + ' '.join(f'{e:>10}' for e in ['1e-3', '1e-5', '1e-8', '1e-12', '1e-20']) + f'{"2(1-1/d)":>12}')
    for d in [2, 3, 4, 6, 10]:
        row = []
        for delta in [mpf('1e-3'), mpf('1e-5'), mpf('1e-8'), mpf('1e-12'), mpf('1e-20')]:
            Pm, Qm = build_m(d, delta)
            v = MIm(Pm, d) - MIm(Qm, d)
            row.append(float(v / (delta * mlog(1 / delta))))
        print(f'{d:3d} ' + ' '.join(f'{x:10.5f}' for x in row) + f'{2*(1-1.0/d):12.5f}')

"""Monday Range round analysis. R = net P&L / $500 risk (fees and slippage included)."""
import json, sys, datetime as dt
from collections import defaultdict, Counter
RISK = 500.0
def load(path):
    out = []
    for c, ep, et, xc, xp, xt, q, pnl, ru, dd in json.load(open(path)):
        parts = c.split("|"); d = {"dir": parts[0]}
        for p in parts[1:]:
            k = "rr" if p.startswith("rr") else "rp" if p.startswith("rp") else p[0]
            d[k] = float(p[len(k):])
        d.update(t=dt.datetime.utcfromtimestamp(et/1000), exit=xc, R=pnl/RISK, mfeR=ru/RISK)
        out.append(d)
    return sorted(out, key=lambda d: d["t"])
def stats(tr, label):
    n = len(tr)
    if not n: return f"{label:14s} n=0"
    Rs = [d["R"] for d in tr]; w = sum(r > 0 for r in Rs)
    gp = sum(r for r in Rs if r > 0); gl = -sum(r for r in Rs if r < 0)
    eq = pk = mdd = 0
    for r in Rs: eq += r; pk = max(pk, eq); mdd = max(mdd, pk - eq)
    return f"{label:14s} n={n:3d} WR={100*w/n:5.1f}% sumR={sum(Rs):7.2f} E={sum(Rs)/n:+.3f}R PF={gp/gl if gl else 99:4.2f} maxDD={mdd:5.1f}R"
if __name__ == "__main__":
    tr = load(sys.argv[1])
    print(f"{tr[0]['t']:%Y-%m-%d} -> {tr[-1]['t']:%Y-%m-%d}")
    print(stats(tr, "ALL"))
    for y in sorted({d['t'].year for d in tr}): print(stats([d for d in tr if d['t'].year == y], str(y)))
    print(stats([d for d in tr if d['t'].year <= 2023], "2019-2023"), "|", stats([d for d in tr if d['t'].year >= 2024], "2024-2026"))
    print("exits:", Counter(d['exit'] for d in tr))
    for k in ("L", "S"): print(stats([d for d in tr if d['dir'] == k], "dir " + k))

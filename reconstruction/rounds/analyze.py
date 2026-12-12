import json, sys, datetime as dt
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York")
PV = 2.0   # MNQ $/pt
COMM_RT = 1.24
def load(path):
    rows = json.load(open(path))
    out = []
    for c, ep, et, xc, xp, xt, q, pnl, ru, dd in rows:
        parts = c.split("|")
        d = dict(dir=parts[0], tf=parts[1])
        for p in parts[2:]:
            d[p[0]] = p[1:]
        for k in "rgbaomp":
            d[k] = float(d[k]) if d.get(k) not in (None, "", "NaN") else float("nan")
        d["k"] = int(d["k"]) if d["k"].isdigit() else -1
        t = dt.datetime.fromtimestamp(et/1000, ET)
        sgn = 1 if d["dir"] == "L" else -1
        d.update(entry=ep, t=t, exit=xc, xp=xp, q=q, pnl=pnl,
                 mfe=ru/(q*PV), mae=dd/(q*PV),
                 exitpts=(xp-ep)*sgn, hm=t.hour*100+t.minute, date=t.date())
        out.append(d)
    out.sort(key=lambda d: d["t"])
    return out

def sim(trades, T=1.0, stopR=1.0, daily_wins=1, daily_losses=2, daily_tries=3):
    """Re-simulate a fixed-R target from the 10R feature run (MFE before exit)."""
    res = []
    byday = {}
    for d in trades:
        st = byday.setdefault(d["date"], [0,0,0])
        if st[0] >= daily_wins or st[1] >= daily_losses or st[2] >= daily_tries: continue
        r = d["r"]
        if d["mfe"] >= T*r + 0.25:
            R = T
        elif d["exit"] == "stop":
            R = -1.0
        else:
            R = d["exitpts"]/r
        R -= COMM_RT/(PV*r) + 0.25/r   # commission + stop/entry slippage approx
        st[2] += 1
        if R > 0: st[0] += 1
        else: st[1] += 1
        res.append((d, R))
    return res

def stats(res, label=""):
    n = len(res)
    if not n: return f"{label:28s} n=0"
    Rs = [r for _, r in res]
    w = sum(1 for r in Rs if r > 0)
    tot = sum(Rs)
    eq = 0; peak = 0; mdd = 0
    for r in Rs:
        eq += r; peak = max(peak, eq); mdd = max(mdd, peak-eq)
    gp = sum(r for r in Rs if r>0); gl = -sum(r for r in Rs if r<0)
    pf = gp/gl if gl else float("inf")
    return f"{label:28s} n={n:4d} WR={100*w/n:5.1f}% sumR={tot:7.2f} E={tot/n:+.3f}R PF={pf:4.2f} maxDD={mdd:5.1f}R"

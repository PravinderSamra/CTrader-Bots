"""Annualised Sharpe of each live bot from daily P/L (zero on days with no closed trade), no risk-free rate."""
import sys, json, csv, math, statistics as st, importlib.util
from datetime import date, datetime, timedelta, timezone
from collections import defaultdict
R = "/home/user/CTrader-Bots/Vanessa Algo Bots/research"
def bdays(a, b):
    d = a; out = []
    while d <= b:
        if d.weekday() < 5: out.append(d)
        d += timedelta(days=1)
    return out
def sharpe(daily, a, b, name):
    xs = [daily.get(d, 0.0) for d in bdays(a, b)]
    yrs = defaultdict(float)
    for d in bdays(a, b): yrs[d.year] += daily.get(d, 0.0)
    s = st.mean(xs) / st.pstdev(xs) * math.sqrt(252)
    print(f"{name:24s} {a}..{b}  Sharpe {s:4.2f}  years up {sum(v>0 for v in yrs.values())}/{len(yrs)}  " + " ".join(f"{y}:{v:+.1f}" for y, v in sorted(yrs.items())))
# NAS (daily R)
nas = {date.fromisoformat(k): v for k, v in json.load(open(f"{R}/data/nas_bot_daily_R_2021_2026.json")).items()}
sharpe(nas, date(2021, 1, 4), date(2026, 10, 12), "NAS100 breakout (R)")
# Daily Systems A+D (H1 replica, exit after reopen), final-test period
spec = importlib.util.spec_from_file_location("ds", f"{R}/screens/ds_exit_at_close.py")
src = open(f"{R}/screens/ds_exit_at_close.py").read().split("for label, ac in")[0]
ns = {}; exec(compile(src, "ds", "exec"), ns)
ns["START"], ns["END"] = date(2024, 1, 1), date(2026, 10, 13)
T = sorted(t for m in ns["MK"] for t in ns["run"](m, False))
ds = defaultdict(float)
for d, p, _, _ in T: ds[d] += p
print(f"  (DS replica: {len(T)} trades, net ${sum(t[1] for t in T):,.0f})")
sharpe(ds, date(2024, 1, 2), date(2026, 10, 13), "Daily mean reversion ($)")
# Bollinger (factory live version BB2.5, 5-day hold)
sys.path.insert(0, f"{R}/factory")
import factory_d1 as F
F._init("IDX")
pm = {}; exec(compile(open(f"{R}/factory/portfolio_mc.py").read().split('if __name__')[0].replace("import monte_carlo as MC", ""), "pm", "exec"), pm)
TB = pm["live_trades"]("BB", 2.5, "none")
bb = defaultdict(float)
for x, r, _ in TB: bb[x] += r
print(f"  (Bollinger replica 2021-26: {sum(1 for x,_,_ in TB if x.year>=2021)} trades, {sum(r for x,r,_ in TB if x.year>=2021):+.1f}R)")
sharpe(bb, date(2021, 1, 4), date(2026, 10, 14), "Index Bollinger dip (R)")
# Pre-FOMC: long 14:00 NY day 1 -> 14:00 NY announcement day, US100 + US500 equal $
sys.path.insert(0, f"{R}/ssrn"); from fomc_drift import MEET, ny_offset
def h1(m):
    out = {}
    for r in csv.DictReader(open(f"{R}/data/factory_h1/{m}_h1.csv")):
        out[datetime.fromtimestamp(int(r["timestamp_ms"]) / 1000, timezone.utc).replace(tzinfo=None)] = float(r["open"])
    return out
fo = defaultdict(float)
for m in ("nas100", "us500"):
    P = h1(m)
    for s in MEET:
        d0 = date.fromisoformat(s); d1 = d0 + timedelta(days=1)
        if d0.year < 2021: continue
        a = P.get(datetime(d0.year, d0.month, d0.day, 14) + timedelta(hours=ny_offset(d0)))
        b = P.get(datetime(d1.year, d1.month, d1.day, 14) + timedelta(hours=ny_offset(d1)))
        if a and b: fo[d1] += 20000 * ((b - a) / a - 0.00025 - 0.05 / 365)
print(f"  (pre-FOMC replica 2021-26: {sum(1 for _ in fo)} meetings, ${sum(fo.values()):,.0f})")
sharpe(fo, date(2021, 1, 4), date(2026, 10, 14), "Pre-FOMC drift ($)")

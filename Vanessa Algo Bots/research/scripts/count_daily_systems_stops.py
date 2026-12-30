import csv, collections
rows=[]
with open("sp.csv") as f:
    for r in csv.DictReader(f):
        rows.append((r["date"], float(r["price"])))
rows.sort()
d=[x[0] for x in rows]; c=[x[1] for x in rows]; n=len(c)
ma=lambda i,k: sum(c[i-k+1:i+1])/k if i>=k-1 else None
# Wilder RSI(2)
rsi=[None]*n; ag=al=0.0
for i in range(1,n):
    ch=c[i]-c[i-1]; g=max(ch,0); l=max(-ch,0)
    if i==1: ag,al=g,l
    else: ag=(ag*1+g)/2; al=(al*1+l)/2
    rsi[i]= 100.0 if al==0 else 100-100/(1+ag/al)
def run(system, stop_pct):
    pos=None; stops=[]; trades=0
    for i in range(200,n):
        m5=ma(i,5); m200=ma(i,200)
        if pos:
            ent,eidx=pos
            if c[i] <= ent*(1-stop_pct):
                stops.append(d[i]); pos=None; continue
            if system=="A" and (c[i]>m5 or i-eidx>=4): pos=None
            elif system=="D" and rsi[i] is not None and rsi[i]>70: pos=None
            continue
        if system=="A":
            gaps=[abs(c[j]-ma(j,5)) for j in range(i-19,i+1)]
            if c[i]<m5 and (m5-c[i])>2.5*(sum(gaps)/20) and c[i]>m200:
                pos=(c[i],i); trades+=1
        else:
            if rsi[i] is not None and rsi[i]<20 and c[i]>m200:
                pos=(c[i],i); trades+=1
    return trades, stops
print(f"S&P 500 daily closes, {d[0]} to {d[-1]}  ({n} days, {n/252:.1f} years)\n")
for stop_pct,lab in [(0.04,"4%"),(0.05,"5%"),(0.06,"6%")]:
    allstops=[]; tot=0
    line=[]
    for sysname in ("A","D"):
        t,s = run(sysname, stop_pct); tot+=t; allstops+=s
        line.append(f"system {sysname}: {t} trades, {len(s)} stops ({len(s)/t:.1%})")
    yr=collections.Counter(x[:4] for x in sorted(allstops))
    print(f"stop at {lab} below entry   " + "   ".join(line))
    print(f"   {len(allstops)} emergency stops over {n/252:.1f} years = {len(allstops)/(n/252):.2f} per year")
    print(f"   by year: " + "  ".join(f"{y}:{v}" for y,v in sorted(yr.items())) + "\n")

import math, statistics
KEYS=["T10YIE","DFII10","DGS2","DGS10"]
def _vals(rows,k): return [(r["date"],float(r[k])) for r in rows if r.get(k) not in ("",None)]
def changes(rows,windows=(5,20,60),z_window=60):
    out={}
    for k in KEYS+["T5YIE","gold","dxy","spread_2s10s"]:
        v=_vals(rows,k)
        if not v: continue
        e={"latest_date":v[-1][0],"latest":v[-1][1]}
        for w in windows:
            e[f"chg_{w}d"]=round(v[-1][1]-v[-1-w][1],4) if len(v)>w else None
        hist=[x for _,x in v[-z_window:]]
        if len(hist)>=10 and statistics.pstdev(hist)>0:
            e["zscore_60d"]=round((v[-1][1]-statistics.mean(hist))/statistics.pstdev(hist),2)
        else: e["zscore_60d"]=None
        out[k]=e
    return out
def regimes(sig):
    flags=[]; g=lambda k,f: (sig.get(k) or {}).get(f)
    if (g("T10YIE","chg_20d") or 0)>0 and (g("DFII10","chg_20d") or 0)<0:
        flags.append("Inflation outpacing real-rate defense: 10Y breakeven up 20d while DFII10 real yield down (gold-supportive, inflation not fully priced via real rates).")
    if (g("T10YIE","chg_20d") or 0)<0 and (g("DFII10","chg_20d") or 0)>0:
        flags.append("Real-rate tightening priced: breakevens down, DFII10 up 20d (gold headwind).")
    if (g("spread_2s10s","chg_20d") or 0)>0 and (g("DGS10","chg_20d") or 0)>0:
        flags.append("Bear steepening: 2s10s widening driven by higher DGS10.")
    if (g("spread_2s10s","chg_20d") or 0)<0 and (g("DGS2","chg_20d") or 0)>0:
        flags.append("Bear flattening: 2s10s narrowing driven by higher DGS2 (front-end repricing).")
    for k in KEYS:
        z=g(k,"zscore_60d")
        if z is not None and abs(z)>=2: flags.append(f"{k} stretched: 60d z-score {z}.")
    return flags or ["No regime shift flagged on 20d windows."]
def priced_in(sig):
    t,d=(sig.get("T10YIE") or {}).get("chg_20d"),(sig.get("DFII10") or {}).get("chg_20d")
    if t is None or d is None: return "insufficient data"
    if t>0.05 and d<0: return "not fully priced in (breakevens rising, real yields falling)"
    if t<-0.05 and d>0.05: return "largely priced in / tightening priced (breakevens falling, real yields rising)"
    return "mixed / broadly priced in at current levels"

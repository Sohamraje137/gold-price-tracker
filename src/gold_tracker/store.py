import csv, json
from pathlib import Path
FIELDS=["date","T5YIE","T10YIE","DFII10","DGS10","DGS2","gold","gld","dxy","spread_2s10s"]
def merge(series_by_name):
    dates=sorted(set().union(*[set(v) for v in series_by_name.values()])) if series_by_name else []
    rows=[]
    for d in dates:
        r={"date":d}
        for k in FIELDS[1:]:
            if k=="spread_2s10s":
                a,b=series_by_name.get("DGS10",{}).get(d),series_by_name.get("DGS2",{}).get(d)
                r[k]=round(a-b,4) if a is not None and b is not None else ""
            else:
                v=series_by_name.get(k,{}).get(d); r[k]="" if v is None else v
        rows.append(r)
    return rows
def write(rows,data_dir="data"):
    p=Path(data_dir); p.mkdir(parents=True,exist_ok=True)
    # dedupe by date, new wins, keep sorted (idempotent reruns)
    existing={}
    f=p/"macro_tracker.csv"
    if f.exists():
        for r in csv.DictReader(f.open()): existing[r["date"]]=r
    for r in rows: existing[r["date"]]={k:str(r.get(k,"")) for k in FIELDS}
    merged=[existing[d] for d in sorted(existing)]
    with f.open("w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=FIELDS); w.writeheader(); w.writerows(merged)
    latest=merged[-1] if merged else {}
    (p/"latest.json").write_text(json.dumps({"latest":latest,"rows":len(merged)},indent=2)+"\n")
    return merged

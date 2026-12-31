import csv, io, json, os, urllib.parse, urllib.request
from datetime import date, timedelta
UA={"User-Agent":"gold-price-tracker/0.1 (+https://github.com/Sohamraje137/gold-price-tracker)"}
def _get(url,timeout=30):
    last=None
    for _ in range(3):
        try:
            req=urllib.request.Request(url,headers={**UA,"Accept":"text/csv,*/*"})
            with urllib.request.urlopen(req,timeout=timeout) as r: return r.read().decode("utf-8","replace")
        except Exception as e: last=e
    raise last
def parse_fred_csv(text,series):
    out={}
    for row in csv.DictReader(io.StringIO(text)):
        d=row.get("observation_date") or row.get("DATE"); v=row.get(series)
        if d and v not in (None,"","."):
            try: out[d]=float(v)
            except ValueError: pass
    return out
def fetch_fred(series,days=400):
    start=(date.today()-timedelta(days=days)).isoformat(); key=os.getenv("FRED_API_KEY")
    if key:
        q=urllib.parse.urlencode({"series_id":series,"api_key":key,"file_type":"json","observation_start":start})
        try:
            data=json.loads(_get(f"https://api.stlouisfed.org/fred/series/observations?{q}"))
            return {o["date"]:float(o["value"]) for o in data.get("observations",[]) if o.get("value") not in (".","",None)}
        except Exception: pass  # CSV fallback
    q=urllib.parse.urlencode({"id":series,"cosd":start})
    return parse_fred_csv(_get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?{q}"),series)
def parse_stooq_csv(text):
    out={}
    for row in csv.DictReader(io.StringIO(text)):
        if row.get("Date") and row.get("Close") not in (None,"","N/D"):
            try: out[row["Date"]]=float(row["Close"])
            except ValueError: pass
    return out
def fetch_market(cfg):
    """Configurable: source stooq (no key) or url_template with {symbol}. Failures -> {} per asset."""
    out={}
    for name,spec in cfg.get("market",{}).items():
        try:
            if spec.get("url_template"): url=spec["url_template"].format(**spec)
            else: url=f"https://stooq.com/q/d/l/?s={spec.get('stooq_symbol',spec['symbol'].lower())}&i=d"
            out[name]=parse_stooq_csv(_get(url))
        except Exception as e: out[name]={}; print(f"warn market {name}: {e}")
    return out

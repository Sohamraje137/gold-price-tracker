import json, os
from pathlib import Path
DEFAULT={"fred_series":["T5YIE","T10YIE","DFII10","DGS10","DGS2"],
"market":{"gold":{"symbol":"GC=F","source":"stooq","stooq_symbol":"gc.f"},
"gld":{"symbol":"GLD","source":"stooq","stooq_symbol":"gld.us"},
"dxy":{"symbol":"DX-Y.NYB","source":"stooq","stooq_symbol":"dx.f"}},
"allowlist":["fred.stlouisfed.org","api.stlouisfed.org","stooq.com"],
"windows":[5,20,60],"zscore_window":60}
def load(path=None):
    cfg=json.loads(json.dumps(DEFAULT))
    p=Path(path or os.getenv("GOLD_TRACKER_CONFIG","config.json"))
    if p.exists(): cfg.update(json.loads(p.read_text()))
    return cfg

import argparse, json
from pathlib import Path
from .config import load
from .fetch import fetch_fred, fetch_market
from .store import merge, write
from .signals import changes, regimes, priced_in
from .report import markdown
from .llm import interpret
from .notify import slack
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--config"); ap.add_argument("--data-dir",default="data")
    ap.add_argument("--no-market",action="store_true"); ap.add_argument("--llm",action="store_true",help="Qwen interpretation")
    ap.add_argument("--slack",action="store_true"); a=ap.parse_args()
    cfg=load(a.config); series={s:fetch_fred(s) for s in cfg["fred_series"]}
    if not a.no_market: series.update(fetch_market(cfg))
    rows=write(merge(series),a.data_dir); sig=changes(rows,tuple(cfg["windows"]),cfg["zscore_window"])
    flags,verdict=regimes(sig),priced_in(sig); text=markdown(sig,flags,verdict)
    payload={"signals":sig,"flags":flags,"verdict":verdict}
    if a.llm:
        note=interpret(payload)
        if note: text+="\n## Qwen interpretation (local LLM, numbers from JSON above)\n"+note+"\n"
    Path(a.data_dir,"summary.md").write_text(text); Path(a.data_dir,"signals.json").write_text(json.dumps(payload,indent=2)+"\n")
    print(text)
    if a.slack: slack(text)
if __name__=="__main__": main()

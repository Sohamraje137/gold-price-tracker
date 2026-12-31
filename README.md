# Gold Price Tracker
Daily macro & gold tracker: is inflation already priced in?
Deterministic Python (stdlib only) computes; local Qwen/OpenClaw only interprets.

## Quick start
```sh
PYTHONPATH=src python3 -m gold_tracker            # FRED + Stooq gold/GLD/DXY
PYTHONPATH=src python3 -m gold_tracker --llm      # + Qwen interpretation
sh scripts/run_local.sh
python3 -m pytest -q   # or: PYTHONPATH=src python3 -m unittest discover -s tests
```
Env: `FRED_API_KEY` (optional, CSV fallback), `QWEN_BASE_URL` (default http://localhost:11434/v1 Ollama),
`QWEN_MODEL` (default qwen2.5:7b-instruct), `SLACK_WEBHOOK_URL` (optional, --slack).

## Data
FRED daily: T5YIE, T10YIE, DFII10, DGS10, DGS2. Market (config.json, Stooq no-key, url_template pluggable):
gold GC=F, GLD, DXY. 2s10s = DGS10-DGS2 computed.
Outputs: data/macro_tracker.csv (deduped by date, idempotent), data/latest.json, data/signals.json, data/summary.md.

## Signals
5/20/60d changes + 60d z-scores (T10YIE, DFII10, DGS2, DGS10 + extras).
Regimes: breakevens up + DFII10 down = inflation outpacing real-rate defense; bear steepening/flattening; |z|>=2 stretched.

## Automation
GitHub Actions `.github/workflows/daily.yml`: 22:00 UTC daily + manual, commits data/ back.
Local OpenClaw: see openclaw/AGENT.md (allowlisted browsing, fetch-plan schema, LLM never invents numbers).

Not Financial Advice. Check Rates Futures.

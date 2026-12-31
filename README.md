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
Env: `FRED_API_KEY` (optional, CSV fallback), `LLM_BASE_URL` (default http://localhost:11434/v1 Ollama),
`LLM_MODEL` (default qwen3.8:27b), `SLACK_WEBHOOK_URL` (optional, --slack).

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

## Model choice (any OpenAI-compatible)
Default `qwen3.8:27b` (24-32GB). Smaller: `qwen3.5:9b` (8GB), `gpt-oss:20b` (16GB), `glm-4.7-flash` (24-32GB).
Cloud/server: `deepseek-v4.1-flash:cloud`, `glm-5.3-flash:cloud` via Ollama cloud or provider API: set LLM_BASE_URL, LLM_MODEL, LLM_API_KEY. Cloud sends signals.json off-device.
QWEN_* env names still work as aliases.

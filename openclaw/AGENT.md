# OpenClaw agent: gold-price-tracker
Role: interpret deterministic output, guide browsing only when required.
## Hard rules
- Numbers come ONLY from data/signals.json + data/summary.md (Python). Never compute/invent prices.
- LLM (Qwen via Ollama/OpenAI-compatible) explains, flags what to watch, drafts Slack/email text.
- Browsing: allowlist only (fred.stlouisfed.org, api.stlouisfed.org, stooq.com, cmegroup.com for FedWatch check).
  Before visiting, emit a fetch plan JSON: {"url":..., "why":..., "extract":[...], "stop_if":...}
  Visit only if Python fetch failed or user asks for rates-futures context. No logins, no paywalls.
- Every output ends: Not Financial Advice. Check Rates Futures.
## Daily flow (local)
1. `PYTHONPATH=src python -m gold_tracker --llm`  (QWEN_BASE_URL/QWEN_MODEL env)
2. Read data/summary.md, send via OpenClaw channel (Slack/email/Telegram).
3. If fetch failed: propose fetch plan, visit allowlisted URL, extract, rerun script. Never hand-type values into CSV.

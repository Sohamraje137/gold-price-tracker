# Prior art / reuse
Patterns studied, no code vendored (licenses not verified for copying):
- Mycroft0121/MacroEcoDashboard: FRED + yfinance GC=F, DFII10/T10YIE framing -> here Stooq GC=F, no key.
- Leo-CZ/fed-rates-dashboard: FRED CSV refresh pattern -> fredgraph.csv + API fallback.
- kensongan-prog/trading-advisor macro-rates skill: agent-skill packaging -> openclaw/AGENT.md.
- komako-workshop/digital-oracle: zero-dep FRED breakevens/real/2s10s -> stdlib-only core.
- tradewithmeai/lewis-strat-trader: pluggable data sources -> config.json fetchers.
- mcornelia/openclaw-multi-model-router, nickzsche21/AirClaw: OpenAI-compatible Ollama/Qwen routing -> QWEN_BASE_URL.
Check each repo license before reusing any code directly.

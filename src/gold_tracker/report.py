def markdown(sig,flags,verdict):
    lines=["# Macro & Gold Tracker","",f"**Inflation priced in?** {verdict}","","| Series | Latest | Date | 5d | 20d | 60d | z60 |","|---|---:|---|---:|---:|---:|---:|"]
    for k,e in sig.items():
        f=lambda x:"-" if x is None else f"{x:+.3f}" if isinstance(x,float) else str(x)
        lines.append(f"| {k} | {e['latest']} | {e['latest_date']} | {f(e.get('chg_5d'))} | {f(e.get('chg_20d'))} | {f(e.get('chg_60d'))} | {f(e.get('zscore_60d'))} |")
    lines+=["","## Regime flags"]+[f"- {x}" for x in flags]
    lines+=["","_Not Financial Advice. Check Rates Futures (CME FedWatch / SOFR futures) before acting._"]
    return "\n".join(lines)+"\n"

import json, os, urllib.request
PROMPT="""You are a macro analyst assistant. Interpret ONLY the structured JSON provided.
Never invent, alter, or estimate numbers. Cite series names and values exactly as given.
If data is missing, say so. Output: 3 bullets (priced-in verdict, gold implication, what to watch).
End with: Not Financial Advice. Check Rates Futures."""
def interpret(payload):
    """OpenClaw/Qwen via Ollama or any OpenAI-compatible endpoint. Offline -> None (deterministic fallback)."""
    base=os.getenv("QWEN_BASE_URL","http://localhost:11434/v1").rstrip("/")
    model=os.getenv("QWEN_MODEL","qwen2.5:7b-instruct")
    body=json.dumps({"model":model,"temperature":0.2,"messages":[{"role":"system","content":PROMPT},{"role":"user","content":json.dumps(payload)}]}).encode()
    req=urllib.request.Request(base+"/chat/completions",data=body,headers={"Content-Type":"application/json","Authorization":"Bearer "+os.getenv("QWEN_API_KEY","ollama")})
    try:
        with urllib.request.urlopen(req,timeout=int(os.getenv("QWEN_TIMEOUT","60"))) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"warn LLM offline ({e}); deterministic summary only"); return None

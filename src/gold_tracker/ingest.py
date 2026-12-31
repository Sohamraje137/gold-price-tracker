"""Local ingest: TinyASR STT, PDF text, OCR/chart vision via Ollama. Optional, stdlib only.
Digital PDF: pdftotext if installed. Scanned PDF/image/chart: render page to PNG externally
(pdftoppm) then OCR_MODEL (glm-ocr default) or VISION_MODEL (qwen3-vl:8b) via Ollama /api/chat images.
STT: TINYASR_CMD external binary (Telegram TinyASR, Apache-2.0) else whisper-cli if present."""
import base64, json, os, shutil, subprocess, urllib.request
from pathlib import Path
def pdf_text(path):
    if shutil.which("pdftotext"):
        return subprocess.run(["pdftotext","-layout",str(path),"-"],capture_output=True,text=True,check=True).stdout
    raise RuntimeError("install poppler: brew install poppler (digital PDF text, no OCR needed)")
def _ollama_image(path,prompt,model):
    base=os.getenv("OLLAMA_URL","http://localhost:11434").rstrip("/")
    body=json.dumps({"model":model,"stream":False,"messages":[{"role":"user","content":prompt,"images":[base64.b64encode(Path(path).read_bytes()).decode()]}]}).encode()
    req=urllib.request.Request(base+"/api/chat",data=body,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=300) as r: return json.loads(r.read())["message"]["content"]
def ocr_image(path): return _ollama_image(path,"Transcribe all text, tables and chart labels exactly to Markdown. Do not invent values.",os.getenv("OCR_MODEL","glm-ocr"))
def analyze_chart(path): return _ollama_image(path,"Analyze this chart/graph: axes, units, series, trend, key values visible, anomalies. Quote only visible values, mark estimates.",os.getenv("VISION_MODEL","qwen3-vl:8b"))
def transcribe(path):
    cmd=os.getenv("TINYASR_CMD")
    if cmd: return subprocess.run(cmd.split()+[str(path)],capture_output=True,text=True,check=True).stdout
    if shutil.which("whisper-cli"): return subprocess.run(["whisper-cli","-f",str(path),"-nt"],capture_output=True,text=True,check=True).stdout
    raise RuntimeError("set TINYASR_CMD to your TinyASR binary, or install whisper.cpp")

import json, os, urllib.request
def slack(text):
    url=os.getenv("SLACK_WEBHOOK_URL")
    if not url: return False
    req=urllib.request.Request(url,data=json.dumps({"text":text}).encode(),headers={"Content-Type":"application/json"})
    urllib.request.urlopen(req,timeout=15); return True
# Email: use your provider/SMTP in scripts/ or OpenClaw channel; summary.md is the payload.

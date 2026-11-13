# One-off live check of every external source URL (needs network). Not part of validate.py.
import json, subprocess
bad=False
BOT_BLOCKED={"autodesk":"403 to curl (bot protection); page content verified with a browser-style fetch on 2026-10-15",
 "ms_physai":"403 to the short curl user-agent; HTTP 200 with a full browser user-agent and quote verified on 2026-10-24",
 "a3":"403 Cloudflare challenge to the checker user-agent on 2026-11-13; URL unchanged",
 "p1_li_article":"403 Cloudflare challenge to the checker user-agent on 2026-11-13; URL unchanged",
 "p2_li_article":"403 Cloudflare challenge to the checker user-agent on 2026-11-13; URL unchanged",
 "p3_li_article":"403 Cloudflare challenge to the checker user-agent on 2026-11-13; URL unchanged",
 "cadence_nokia":"403 Cloudflare challenge to the checker user-agent on 2026-11-13; URL unchanged",
 "p4_foundry_bw":"checker user-agent gets HTTP/2 INTERNAL_ERROR (000); a browser user-agent gets Akamai 403. Same URL confirmed by search on 2026-11-13 as the Foundry Robotics Series A release"}
for k,u in json.load(open("sources.json"))["sources"].items():
    r=subprocess.run(["curl","-s","-L","-m","25","-A","Mozilla/5.0","-o","/dev/null","-w","%{http_code} %{url_effective}",u],capture_output=True,text=True)
    out=r.stdout.strip() or r.stderr.strip()
    if not out.startswith("200") and k in BOT_BLOCKED: out="OK* "+out+" ["+BOT_BLOCKED[k]+"]"
    elif not out.startswith("200"): bad=True
    print(k,out)
import sys; sys.exit(1 if bad else 0)

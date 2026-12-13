#!/usr/bin/env python3 -I
import json,sys,os
slug=sys.argv[1]; d=f"reports/tool_output/{slug}"
def load(n):
    try: return json.load(open(f"{d}/{n}"))
    except Exception as e: return None
g=load("gitleaks.json")
print("gitleaks:", "ERR/none" if g is None else len(g))
for x in (g or [])[:12]: print("  ",x.get("RuleID"),x.get("File","").split(slug+"/",1)[-1],x.get("StartLine"))
s=load("semgrep.json")
if s is None: print("semgrep: none/ERR")
else:
    r=s.get("results",[]); print("semgrep ERROR findings:",len(r),"errors:",len(s.get("errors",[])))
    for x in r[:12]: print("  ",x["check_id"].split(".")[-1][:60],x["path"].split(slug+"/",1)[-1],x["start"]["line"])
c=load("scc.json")
if c:
    tot=sum(l["Code"] for l in c); print("scc code lines:",tot,[(l["Name"],l["Code"]) for l in sorted(c,key=lambda l:-l["Code"])[:5]])
o=load("osv.json")
if o is None: print("osv: none/ERR", open(f"{d}/osv.err").read()[-200:] if os.path.exists(f"{d}/osv.err") else "")
else:
    n=0; hi=[]
    for res in o.get("results",[]):
        for p in res.get("packages",[]):
            for v in p.get("vulnerabilities",[]):
                sev=[g_.get("database_specific",{}).get("severity") for g_ in p.get("groups",[])]
                n+=1
                ds=v.get("database_specific",{}).get("severity","")
                if ds in("HIGH","CRITICAL"): hi.append((p["package"]["name"],p["package"]["version"],v["id"],ds))
    print("osv vulns:",n,"high/crit:",len(hi)); 
    for h in hi[:8]: print("  ",h)

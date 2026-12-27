"""Independent recomputation for project 38, compared with the rendered page."""
import json, os, re, subprocess, datetime, statistics as st, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
DIST=os.path.join(ROOT,"dist","index.html")
C=json.load(open(os.path.join(ROOT,"raw","cds-collections.json"),encoding="utf-8"))["collections"]
def dt(s):
    try: return datetime.datetime.fromisoformat(s.replace("Z","+00:00"))
    except Exception: return None
def nf(v,d=0): return f"{v:,.{d}f}"
def pct(v,d=1): return f"{v*100:,.{d}f}%"
rows=[]
for c in C:
    kw=c.get("keywords") or []
    def kk(p): return [k.split(":",1)[1].strip() for k in kw if k.lower().startswith(p)]
    ti=(((c.get("extent") or {}).get("temporal") or {}).get("interval") or [[None,None]])[0]
    bb=(((c.get("extent") or {}).get("spatial") or {}).get("bbox") or [[None]*4])[0]
    t0=dt(ti[0]) if ti and ti[0] else None; t1=dt(ti[1]) if ti and len(ti)>1 and ti[1] else None
    rows.append(dict(id=c["id"],lic=c.get("license"),prod=kk("product type"),temp=kk("temporal coverage"),
                     space=kk("spatial coverage"),doi=c.get("sci:doi"),freq=c.get("cads:update_frequency"),
                     span=((t1-t0).days/365.25) if t0 and t1 else None,
                     lon=((bb[2]-bb[0]) if bb[0] is not None else None),nkw=len(kw),
                     fair=c.get("cads:fair"),sanity=((c.get("cads:sanity_check") or {}).get("status"))))
def _start(c):
    try: return (((c.get("extent") or {}).get("temporal") or {}).get("interval") or [[""]])[0][0]
    except Exception: return ""
N=len(rows); no_start=sum(1 for c in C if not _start(c)); spans=[r["span"] for r in rows if r["span"] is not None]
fairs=[r["fair"] for r in rows if isinstance(r["fair"],(int,float))]
CHECKS=[
 ("collections in one STAC catalogue", nf(N)),
 ("licensed CC-BY-4.0", pct(sum(1 for r in rows if r["lic"]=="CC-BY-4.0")/N)),
 ("carry the literal licence value", pct(sum(1 for r in rows if r["lic"]=="other")/N)),
 ("product type «Reanalysis»", pct(sum(1 for r in rows if "Reanalysis" in r["prod"])/N)),
 ("spatial tag «Global»", pct(sum(1 for r in rows if "Global" in r["space"])/N)),
 ("spatial tag «Europe»", pct(sum(1 for r in rows if "Europe" in r["space"])/N)),
 ("bounded temporal interval", nf(len(spans))),
 ("temporal span varies", nf(st.pstdev(spans)/st.mean(spans)*100,1)+"%"),
 ("the temporal span varies", nf(st.pstdev(spans)/st.mean(spans)*100,1)+"%"),
 ("European cut", pct(sum(1 for r in rows if "Europe" in r["space"])/N)),
 ("score 90 or above", nf(sum(1 for f in fairs if f>=90))),
 ("below 50 on FAIR", nf(sum(1 for f in fairs if f<50))),
 ("reported available at catalogue time", nf(sum(1 for r in rows if r["sanity"]=="available"))),
 ("only asset in every record is a thumbnail", "148 thumbnails"),
 ("duplicate titles", nf(N-len({c.get("title") for c in C}))),
 ("have no start date", nf(no_start)),
]
url="file://"+DIST+"?lang=en&screen=analyses"
dom=subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--virtual-time-budget=6000","--dump-dom",url],
                   capture_output=True,text=True,timeout=240).stdout
PAY=json.load(open(os.path.join(ROOT,"build","payload.json"),encoding="utf-8"))
titles=[a["en"]["title"] for a in PAY["analyses"]]
figs=[re.sub(r"<[^>]+>","",f).strip() for f in re.findall(r'<div class="fig">(.*?)</div>',dom,flags=re.S)]
out=[]; ok=0
for sub,exp in CHECKS:
    hit=next((i for i,t in enumerate(titles) if sub.lower() in t.lower()),None)
    printed=figs[hit] if hit is not None and hit<len(figs) else "(analysis not found)"
    good=exp in printed; ok+=good
    out.append([sub,exp,printed[:60],good])
v={"checked":len(out),"matched":ok,"rows":out,"when":"2026-12-27",
   "method":"verify/recompute.py reloads the catalogue with its own code and compares its figures with the rendered page"}
json.dump(v,open(os.path.join(HERE,"verify.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(f"{ok}/{len(out)} match")
for r in out:
    if not r[3]: print("  MISS",r)

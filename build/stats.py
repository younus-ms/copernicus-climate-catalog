"""Compute every figure for the Copernicus Climate Datasets Catalogue project (row 38)."""
import json, os, re, math, hashlib, datetime, collections
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "..", "raw")
NOW = datetime.datetime(2026, 12, 27, tzinfo=datetime.timezone.utc)
d = json.load(open(os.path.join(RAW, "cds-collections.json"), encoding="utf-8"))
C = d["collections"]
def dt(s):
    try: return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception: return None
rows = []
for c in C:
    kw = c.get("keywords") or []
    def kk(prefix):
        return [k.split(":", 1)[1].strip() for k in kw if k.lower().startswith(prefix.lower())]
    ti = (((c.get("extent") or {}).get("temporal") or {}).get("interval") or [[None, None]])[0]
    bb = (((c.get("extent") or {}).get("spatial") or {}).get("bbox") or [[None]*4])[0]
    t0, t1 = dt(ti[0]) if ti and ti[0] else None, dt(ti[1]) if ti and len(ti) > 1 and ti[1] else None
    rows.append(dict(id=c["id"], title=c.get("title"), licence=c.get("license"), doi=c.get("sci:doi"),
                     prod=kk("Product type"), temp=kk("Temporal coverage"), space=kk("Spatial coverage"),
                     domain=kk("Variable domain"), prov=kk("Provider"),
                     t0=t0.date().isoformat() if t0 else None, t1=t1.date().isoformat() if t1 else None,
                     span_years=(t1 - t0).days / 365.25 if t0 and t1 else None,
                     bbox=bb, lon_span=(bb[2] - bb[0]) if bb and bb[0] is not None else None,
                     lat_span=(bb[3] - bb[1]) if bb and bb[1] is not None else None,
                     updated=c.get("updated"), published=c.get("published"),
                     freq=c.get("cads:update_frequency"), disabled=c.get("cads:disabled_reason"),
                     nkw=len(kw), nlinks=len(c.get("links") or []), nassets=len(c.get("assets") or {}),
                     desc_len=len(c.get("description") or "")))
S = {}
S["n"] = len(rows)
S["keys"] = collections.Counter(k for r in rows for k in ("prod","temp","space","domain","prov"))
def cnt(field):
    c = collections.Counter()
    for r in rows:
        v = r[field]
        if isinstance(v, list):
            for x in v: c[x] += 1
        elif v is not None: c[v] += 1
    return dict(c.most_common())
S["prod"] = cnt("prod"); S["temp"] = cnt("temp"); S["space"] = cnt("space")
S["domain"] = cnt("domain"); S["prov"] = cnt("prov"); S["licence"] = cnt("licence"); S["freq"] = cnt("freq")
S["no_doi"] = sum(1 for r in rows if not r["doi"]); S["doi_domains"] = dict(collections.Counter(
    (r["doi"].split("/")[0] if r["doi"] else "none") for r in rows).most_common())
S["disabled"] = [r["id"] for r in rows if r["disabled"]]
S["spans"] = sorted([r["span_years"] for r in rows if r["span_years"] is not None])
import statistics as st
sp = S["spans"]
S["span"] = dict(n=len(sp), mean=st.mean(sp), median=st.median(sp), sd=st.pstdev(sp), lo=min(sp), hi=max(sp))
S["global"] = sum(1 for r in rows if any("global" in s.lower() for s in r["space"]))
S["bbox_full"] = sum(1 for r in rows if r["lon_span"] is not None and r["lon_span"] >= 350)
S["starts"] = dict(collections.Counter(r["t0"][:4] if r["t0"] else "none" for r in rows).most_common())
S["ends"] = dict(collections.Counter(r["t1"][:4] if r["t1"] else "none" for r in rows).most_common(12))
S["desc"] = dict(mean=st.mean([r["desc_len"] for r in rows]), median=st.median([r["desc_len"] for r in rows]),
                 lo=min(r["desc_len"] for r in rows), hi=max(r["desc_len"] for r in rows))
S["nkw"] = dict(mean=st.mean([r["nkw"] for r in rows]), median=st.median([r["nkw"] for r in rows]),
                lo=min(r["nkw"] for r in rows), hi=max(r["nkw"] for r in rows))
S["rows"] = rows
S["files"] = {}
for f in sorted(os.listdir(RAW)):
    p = os.path.join(RAW, f)
    if os.path.isfile(p):
        S["files"][f] = dict(sha256=hashlib.sha256(open(p,"rb").read()).hexdigest(), bytes=os.path.getsize(p))
json.dump(S, open(os.path.join(HERE, "stats.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: S[k] for k in ["n","licence","prod","temp","space","disabled","no_doi","global","bbox_full","span","desc","nkw"]}, ensure_ascii=False)[:2200])

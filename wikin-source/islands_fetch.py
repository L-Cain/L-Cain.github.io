import os
import re, json, csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from wp import api
LIST="List of islands by area"
t=open("wikitext.txt").read()
sec=t[t.index("==Islands with areas"):t.index("==Other areas of note==")]
ents=[]
for row in sec.split("\n|-")[2:]:
    cells=re.split(r"\n\|(?!\|)|\|\|", row)
    cells=[c for c in cells if c.strip()]
    if len(cells)<3: continue
    m=re.search(r"\[\[([^\]|#]+)(?:\|([^\]]*))?\]\]", cells[1])
    if m:
        disp=re.sub(r"<[^>]*>.*","",(m.group(2) or m.group(1))).strip(); tgt=m.group(1).strip()
        if tgt.startswith("Geography of") and m.group(2): tgt=disp
        ents.append((disp,tgt))
seen=set(); uniq=[]
for d,p in ents:
    if p not in seen: seen.add(p); uniq.append((d,p))
print("entries",len(uniq),uniq[:6],flush=True)
# resolve redirects/normalize
canon={}
for i in range(0,len(uniq),50):
    ch=[p for _,p in uniq[i:i+50]]
    q=api(action="query",titles="|".join(ch),redirects=1)["query"]
    nm={n["from"]:n["to"] for n in q.get("normalized",[])}; rd={r["from"]:r["to"] for r in q.get("redirects",[])}
    for p in ch: x=nm.get(p,p); canon[p]=rd.get(x,x)
targets=sorted(set(canon.values())); print("targets",len(targets),flush=True)
linkers={}
for n,p in enumerate(targets):
    s=set(); cont={}
    while True:
        d=api(action="query",list="backlinks",bltitle=p,blnamespace=0,blfilterredir="all",blredirect=1,bllimit="max",**cont)
        for b in d["query"]["backlinks"]:
            if b.get("redirect"):
                for r in b.get("redirlinks",[]): s.add(r["title"])
            else: s.add(b["title"])
        if "continue" in d: cont=d["continue"]
        else: break
    s.discard(LIST); s.discard(p); linkers[p]=s
    if n%10==0: print("linkers",n,len(targets),flush=True)
json.dump({k:sorted(v) for k,v in linkers.items()},open("linkers.json","w"))
# templates linking to each island
tpl={p:set() for p in targets}
for i in range(0,len(targets),50):
    ch=targets[i:i+50]; cont={}
    while True:
        d=api(action="query",titles="|".join(ch),prop="linkshere",lhnamespace=10,lhlimit="max",**cont)
        for pg in d["query"]["pages"]:
            for l in pg.get("linkshere",[]): tpl[pg["title"]].add(l["title"])
        if "continue" in d: cont=d["continue"]
        else: break
    print("tpl",i,flush=True)
emb={}
for T in sorted(set().union(*tpl.values())):
    s=set(); cont={}
    while True:
        d=api(action="query",list="embeddedin",eititle=T,einamespace=0,eilimit="max",**cont)
        s|={e["title"] for e in d["query"]["embeddedin"]}
        if "continue" in d: cont=d["continue"]
        else: break
    emb[T]=s; print("emb",T,len(s),flush=True)
with open("islands_inlinks.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["entry","page","raw_inlinks","navbox_transclusions","adjusted_inlinks"])
    for d,p in uniq:
        c=canon[p]; sub=set()
        for T in tpl[c]: sub|=emb.get(T,set())
        raw=linkers[c]; w.writerow([d,c,len(raw),len(raw&sub),len(raw-sub)])
print("done",flush=True)

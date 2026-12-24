import os
import sys, json, csv, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from wp import api
def canon_map(titles):
    out={}
    for i in range(0,len(titles),50):
        ch=titles[i:i+50]
        q=api(action="query",titles="|".join(ch),redirects=1)["query"]
        nm={n["from"]:n["to"] for n in q.get("normalized",[])}; rd={r["from"]:r["to"] for r in q.get("redirects",[])}
        for p in ch: x=nm.get(p,p); out[p]=rd.get(x,x)
    return out
def linksto(title):
    for _ in range(300):
        d=api(action="query",list="search",srsearch=f'linksto:"{title}"',srnamespace=0,srlimit=1,srinfo="totalhits",srwhat="text")
        if "error" in d: time.sleep(5); continue
        return d["query"]["searchinfo"]["totalhits"]
    raise RuntimeError(title)
def run(pairs, outcsv):  # pairs: [(display, target)]
    cm=canon_map([t for _,t in pairs]); done={}
    with open(outcsv,"w",newline="") as f:
        w=csv.writer(f); w.writerow(["entry","page","raw_inlinks"])
        cache={}
        for n,(d,t) in enumerate(pairs):
            c=cm[t]
            if c not in cache: cache[c]=linksto(c)
            w.writerow([d,c,cache[c]]); f.flush()
            if n%10==0: print(n,len(pairs),d,cache[c],flush=True)
    print("done",flush=True)

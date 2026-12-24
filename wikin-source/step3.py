import csv, json
from wp import api
tpls = [x["title"] for x in api(action="query",list="categorymembers",cmtitle="Category:Dinosaur navigational boxes",cmlimit=500,cmnamespace=10)["query"]["categorymembers"]]
print(tpls, flush=True)
info = {}
for t in tpls:
    links=set(); cont={}
    while True:
        d=api(action="query",titles=t,prop="links",pllimit="max",plnamespace=0,**cont)
        for p in d["query"]["pages"]: links |= {l["title"] for l in p.get("links",[])}
        if "continue" in d: cont=d["continue"]
        else: break
    emb=set(); cont={}
    while True:
        d=api(action="query",list="embeddedin",eititle=t,einamespace=0,eilimit="max",**cont)
        emb |= {e["title"] for e in d["query"]["embeddedin"]}
        if "continue" in d: cont=d["continue"]
        else: break
    info[t]={"links":sorted(links),"emb":sorted(emb)}
    print(t,len(links),len(emb),flush=True)
json.dump(info,open("navboxes.json","w"))
rows=list(csv.DictReader(open("dinosaur_inlinks.csv")))
out=[]
for r in rows:
    pg=r["page"]; sub=set()
    for t,i in info.items():
        if pg in i["links"]: sub|=set(i["emb"])
    adj=max(int(r["inbound_links"])-len(sub),0)
    out.append({**r,"navbox_transclusions":len(sub),"adjusted_inlinks":adj})
with open("dinosaur_inlinks_adjusted.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print("done",flush=True)

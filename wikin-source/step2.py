import re, json, csv, collections
from wp import api
LIST = "List of dinosaur genera"
lines = open("dino_wikitext.txt").read().splitlines()
start = next(i for i,l in enumerate(lines) if l.startswith("* ''[[Aachenosaurus"))
ents = []
for l in lines[start:]:
    m = re.match(r"^\* *'*\[\[([^\]|#]+)(?:\|([^\]]*))?\]\]", l)
    if m: ents.append((m.group(2) or m.group(1), m.group(1).strip()))
seen=set(); uniq=[]
for disp,t in ents:
    if t not in seen: seen.add(t); uniq.append((disp,t))
print("entries with pages:", len(uniq), flush=True)
# resolve redirects so entry -> canonical page
canon = {}
for i in range(0, len(uniq), 50):
    chunk = [t for _,t in uniq[i:i+50]]
    d = api(action="query", titles="|".join(chunk), redirects=1)
    q = d["query"]
    mp = {}
    for n in q.get("normalized", []): mp[n["from"]] = n["to"]
    rd = {r["from"]: r["to"] for r in q.get("redirects", [])}
    for t in chunk:
        x = mp.get(t, t); canon[t] = rd.get(x, x)
    print("resolved", i, flush=True)
targets = sorted(set(canon.values()))
counts = collections.Counter({t:0 for t in targets})
for i in range(0, len(targets), 50):
    chunk = targets[i:i+50]
    cont = {}
    while True:
        d = api(action="query", titles="|".join(chunk), prop="linkshere", lhnamespace=0, lhprop="title|redirect", lhlimit="max", **cont)
        for p in d["query"]["pages"]:
            for l in p.get("linkshere", []):
                if not l.get("redirect") and l["title"] != LIST:
                    counts[p["title"]] += 1
        if "continue" in d: cont = d["continue"]
        else: break
    print("counted", i, flush=True)
with open("dinosaur_inlinks.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["entry","page","inbound_links"])
    for disp,t in uniq: w.writerow([disp, canon[t], counts[canon[t]]])
print("done", flush=True)

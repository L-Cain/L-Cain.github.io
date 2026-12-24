# VERSION holds the version of the next push. Last digit: +1 every push. Middle: +1 per new category (last resets to 0). First: major changes.
import csv, json
rows = list(csv.DictReader(open("../dinosaur_inlinks_adjusted.csv")))
pages, idx, aliases = [], {}, []
for r in rows:
    if r["page"].startswith(("List of", "Lists of")): continue
    p = r["page"]
    if p not in idx:
        idx[p] = len(pages); pages.append([p, int(r["adjusted_inlinks"])])
    aliases.append([r["entry"], idx[p]])
data = {"dinosaurs": {"list":"List_of_dinosaur_genera","title":"Dinosaurs","plural":"dinosaurs","label":"dinosaur genera","noun":"dinosaur genus","ph":"a dinosaur genus","note":"Data: Wikipedia inbound links, excluding navbox transclusions.","pages": pages, "aliases": aliases}}
import os
def load_cat(path, col, title, plural, label, noun, ph, extra_alias=None):
    if not os.path.exists(path): return None
    ip, ii, ia = [], {}, []
    for r in csv.DictReader(open(path)):
        p = r["page"]
        if p not in ii: ii[p] = len(ip); ip.append([p, int(r[col])])
        ia.append([r["entry"], ii[p]])
    for alias, target in (extra_alias or {}).items():
        if target in ii: ia.append([alias, ii[target]])
    print(title, len(ip), "pages")
    return {"note":"Data: raw Wikipedia inbound link counts (includes links from templates and infoboxes).","title":title,"plural":plural,"label":label,"noun":noun,"ph":ph,"pages":ip,"aliases":ia}
c = load_cat("../countries/countries_inlinks.csv","raw_inlinks","Countries","countries","countries","country","a country",
     {"USA":"United States","America":"United States","UK":"United Kingdom","Britain":"United Kingdom","England":"United Kingdom","Holland":"Netherlands","Burma":"Myanmar","Czechia":"Czech Republic","Swaziland":"Eswatini","East Timor":"Timor-Leste","UAE":"United Arab Emirates","Congo":"Republic of the Congo","DRC":"Democratic Republic of the Congo","Cote d'Ivoire":"Ivory Coast","Macedonia":"North Macedonia","Turkiye":"Turkey","Vatican":"Vatican City"})
if c: data["countries"] = {**c, "list":"List_of_sovereign_states"}  # the Wikipedia page each category was taken from
i = load_cat("../islands/islands_inlinks.csv","raw_inlinks","Islands","islands","islands","island","an island")
if i: data["islands"] = {**i, "list":"List_of_islands_by_area"}
data = {k: data[k] for k in ("countries", "dinosaurs", "islands") if k in data}  # tab order; the first is the landing page
html = open("template.html").read().replace("/*FONT*/", open("libertinus700.b64").read()).replace("/*SPLOSH*/", open("splosh.b64").read().strip()).replace("/*FROG*/", open("frog.b64").read().strip()).replace("/*VERSION*/", open("VERSION").read().strip()).replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
open("wikin.html", "w").write(html)
print(len(pages), "pages", len(aliases), "aliases")

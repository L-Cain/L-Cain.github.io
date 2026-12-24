import json, re
from wp import api
d = api(action="parse", page="Lists of lists", prop="links", )
# list pages linked from "Lists of lists"
links = [l["title"] for l in d["parse"]["links"] if l["ns"] == 0 and l["title"].lower().startswith(("list of", "lists of"))]
json.dump(links, open("lists_of_lists.json", "w"), indent=1)
print(len(links)); print(links[:15])
d = api(action="parse", page="List of dinosaur genera", prop="wikitext")
open("dino_wikitext.txt", "w").write(d["parse"]["wikitext"])
print(len(d["parse"]["wikitext"]))

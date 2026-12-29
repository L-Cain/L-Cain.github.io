import json,re,sys
sys.path.insert(0,"/home/user/krillion")
from wp import api
d=api(action="parse",page="List of presidents of the United States",prop="wikitext")
w=d["parse"]["wikitext"];print(d["parse"]["title"],len(w))
out=[]
for m in re.finditer(r'scope="?row"?[^\n]*\n(.*?)(?=\n\|-)',w,re.S):
    b=re.search(r"'''\[\[([^\]|]+)(?:\|([^\]]+))?\]\]'''|\{\{sortname\|([^|}]+)\|([^|}]+)(?:\|([^|}]*))?",m[1])
    if b: 
        t=b[1] or (b[5] or f"{b[3]} {b[4]}"); 
        if t not in out: out.append(t)
print(len(out),out); json.dump(out,open("names.json","w"))
if len(out)<45: i=w.find("George Washington",3000); print(w[i-600:i+900])

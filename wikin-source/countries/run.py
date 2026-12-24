import os
import json, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from count_links import run
names=json.load(open("names.json"))
fix={"Georgia":"Georgia (country)","Ireland":"Republic of Ireland","Kingdom of Denmark":"Denmark","Kingdom of the Netherlands":"Netherlands","Palestine":"State of Palestine"}
disp={"Kingdom of Denmark":"Denmark","Kingdom of the Netherlands":"Netherlands","Georgia":"Georgia","Ireland":"Ireland","Palestine":"Palestine"}
pairs=[(disp.get(n,n),fix.get(n,n)) for n in names]
run(pairs,"countries_inlinks.csv")

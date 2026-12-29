import json, sys
sys.path.insert(0,"/home/user/krillion")
from count_links import run
run([(n,n) for n in json.load(open("names.json"))],"presidents_inlinks.csv")

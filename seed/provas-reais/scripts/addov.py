import json,sys
o=json.load(open('overrides.json')); new=json.load(open(sys.argv[1]))
for k,v in new.items(): o.setdefault(k,{}).update(v)
json.dump(o,open('overrides.json','w'),ensure_ascii=False,indent=1); print(len(o),'overrides')

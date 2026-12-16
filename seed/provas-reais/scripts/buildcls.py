import json
cls={}
for line in open('cls1.txt'):
    line=line.strip()
    if not line: continue
    ex_,rest=line.split(':',1)
    pref='vunesp-' if ex_.startswith('cetesb') else 'fcc-'
    for item in rest.split(';'):
        item=item.strip()
        if not item: continue
        n,val=item.split(' ',1); topic,_,note=val.partition('*')
        cls[f'{pref}{ex_}#{n}']={'topic':topic,'note':note or None}
for k,v in json.load(open('auto_fora.json')).items(): cls.setdefault(k,{'topic':'fora','note':None})
json.dump(cls,open('cls.json','w'),ensure_ascii=False,indent=1)

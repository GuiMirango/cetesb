import json
R=json.load(open('recur.json'))
CE=('dad','tga','ges','gpe','cor','aml','ctr','eti')
L={}
for t,v in R.items():
    h,p=v['hits'],v['provas']
    if t.split('-')[0] in CE: L[t]='alta' if (h>=4 or p>=3) else 'media' if h>=2 else 'baixa'
    else: L[t]='alta' if h>=8 else 'media' if h>=3 else 'baixa'
old=json.load(open('levels.json'))
print('changed',{k:(old.get(k),L[k]) for k in L if old.get(k)!=L[k]})
json.dump(L,open('levels.json','w'),ensure_ascii=False,indent=0)

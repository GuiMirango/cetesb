import json,sys
sys.path.insert(0,'/home/user/cetesb/seed')
import topics as T
from collections import defaultdict,Counter
R={r['id']:r for r in json.load(open('final.json'))}; C=json.load(open('cls.json'))
TOP={t['id']:t for t in T.TOPICS}
def ref(r): return f"{r['banca']} {r['orgao']} {r['ano']} ({r['cargo']}) Q{r['n']}"
by=defaultdict(list)
for k,v in C.items():
    r=R[k]
    if r['status']=='ok' and v['topic'] in TOP: by[v['topic']].append(r)
rec={}
for tid,t in TOP.items():
    qs=sorted(by.get(tid,[]),key=lambda r:(-r['ano'],r['exam'],r['n']))
    provas=sorted({(r['banca'],r['orgao'],r['ano'],r['cargo']) for r in qs},key=lambda x:-x[2])
    rec[tid]={'hits':len(qs),'provas':len(provas),'refs':[ref(r) for r in qs],'ids':[r['id'] for r in qs],
              'fcc_hits':sum(r['banca']=='FCC' for r in qs),'cetesb_hits':sum(r['orgao']=='CETESB' for r in qs)}
json.dump(rec,open('recur.json','w'),ensure_ascii=False,indent=1)
tot=Counter()
for tid,v in rec.items(): tot[TOP[tid]['s']]+=v['hits']
print('total',sum(tot.values()),tot)
for tid,v in sorted(rec.items(),key=lambda x:(TOP[x[0]]['s'],-x[1]['hits'])):
    print(f"{tid:32s} {v['hits']:3d} q  {v['provas']:2d} provas  FCC {v['fcc_hits']:3d}  CETESB {v['cetesb_hits']:2d}")

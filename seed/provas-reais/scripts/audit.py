import json,re,sys
sys.argv=sys.argv
from locate import crops
A=json.load(open('audit.json')); F={r['id']:r for r in json.load(open('final.json'))}
ex=sys.argv[1]; ns=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else A['todo'][ex]
nmax=60
if len(sys.argv)>3: crops('pdf/'+A['pdfmap'][ex]+'.pdf',ns,f'aud_{ex}.png',nmax=nmax,res=80)
for n in ns:
    r=F[f'{ex}#{n}']
    print(f"--- {n} [{r['answer']}] {re.sub(r'<[^>]+>','',r['statement'])[:700]}")
    print('   ',' | '.join(f"{k}) {re.sub(r'<[^>]+>','',v)}" for k,v in r['options'].items())[:400])

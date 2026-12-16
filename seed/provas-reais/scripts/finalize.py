import json,re
P=json.load(open('parsed.json')); G=json.load(open('gabaritos.json'))
exec(open('parse.py').read().split('NOISE=')[0].split('SRC=')[1].join(['SRC=','']) if False else '')
import importlib.util,sys
spec=importlib.util.spec_from_file_location('pp','parse.py'); pp=importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
SRC=pp.SRC
FOOT=re.compile(r"\s+(\d{1,2}\s+)?(SABESP-|SABES-|METRÔ-|METRO-|MTRSP|TRT4R-|MPREV-|CREMESP-(Conhec|Of\.)|INSS-Técnico|BBRAS-|CTSB\d|’[A-Z0-9]+’, Tipo|Prova ’|Caderno de|PROVA DISCURSIVA|DISCURSIVA-REDAÇÃO|REDAÇÃO\b|Legislação$|Atualidades$|Noções de [A-Z].*$).*$",re.S)
def fix(t):
    t=FOOT.sub('',t).strip()
    t=re.sub(r'«(/?)s»',r'<\1sup>',t); t=re.sub(r'«(/?)([ubi])»',r'<\1\2>',t)
    t=re.sub(r'<u>([^<]*\d[^<]*)</u>',lambda m:m.group(0) if len(m.group(1).split())<=3 else m.group(1),t)
    t=re.sub(r'<b>((?:<?https?:|www\.)[^<]*)</b>',r'\1',t)
    t=re.sub(r'</(u|b|i)>(\s*)<\1>',r'\2',t)        # merge adjacent spans
    t=re.sub(r'(\d+)o (parágrafo|estrofe|linha|período)',r'\1º \2',t)
    t=re.sub(r'(\d+)a (estrofe|linha|feira)',r'\1ª \2',t)
    return t
def dehy(t):
    t=re.sub(r'(\w)-(</[ubis]>)?\n(<[ubis]>)?((?:lo|la|los|las|se|me|te|lhe|lhes|nos|vos)\b)',r'\1-\2\3\4',t)  # keep clitic hyphen
    return re.sub(r'(\w)-(</[ubis]>)?\n(<[ubis]>)?([a-zà-ú]\S*)\s?',r'\1\2\3\4\n',t)

WF={'Chro-me':'Chrome','agen-te':'agente','alu-nos':'alunos','ambien-te':'ambiente','anteriormen-te':'anteriormente','consis-te':'consiste',
'corretamen-te':'corretamente','convo cá-la':'convocá-la','célu-las':'células','de-la':'dela','exis-te':'existe','financeiramen-te':'financeiramente',
'fos-se':'fosse','huma-nos':'humanos','inadimplen-te':'inadimplente','paren-te':'parente','pe-la':'pela','pe-los':'pelos','restan-te':'restante',
'sécu-lo':'século','sécu-los':'séculos','tives-se':'tivesse','títu-lo':'título','ênfa-se':'ênfase','ócu-los':'óculos','salários-decontribuição':'salários-de-contribuição',
'Madeira- Mamoré':'Madeira-Mamoré','Auto- Correção':'AutoCorreção'}
def wfix(t):
    if not t: return t
    t=re.sub(r'(\w)-\s*\n?-\s?(\w)',r'\1-\2',t)
    for a,b in WF.items(): t=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',b,t)
    return t
OVR=json.load(open('overrides.json')) if __import__('os').path.exists('overrides.json') else {}
EXCL=json.load(open('exclude.json')) if __import__('os').path.exists('exclude.json') else {}
out=[]
for k,qs in P.items():
    src=SRC[k]
    for q in qs:
        key=f"{k}#{q['n']}"
        r={'id':key,'exam':k,'banca':src[1],'orgao':src[2],'ano':src[3],'cargo':src[4],'n':q['n'],'section':q['section'],
           'support':dehy(fix(q['support'])) if q.get('support') else None,'statement':fix(q['statement']),
           'options':{a:fix(b) for a,b in q['options'].items()},'answer':G[k].get(str(q['n']))}
        if re.search(r'lacuna',r['statement'],re.I): r['statement']=re.sub(r'\s*<b>(I|II|III|IV|V)</b>\s*',r' ____(\1)____ ',r['statement'])
        r['support']=wfix(r['support']); r['statement']=wfix(r['statement']); r['options']={a:wfix(b) for a,b in r['options'].items()}
        r.update(OVR.get(key,{}))
        r['status']='anulada' if r['answer'] in ('N','X',None,'*') else ('excluida' if key in EXCL else 'ok')
        if key in EXCL: r['exclude_reason']=EXCL[key]
        out.append(r)
# DEDUP identical questions across cadernos
seen={}
MANUAL={'fcc-metro-2014-sec#18':'fcc-metro-2014-aa#25','fcc-metro-2014-sec#21':'fcc-metro-2014-aa#31','fcc-metro-2014-sec#25':'fcc-metro-2014-aa#35'}
for v in ('rh','sec'):
    for n in list(range(1,43))+[49,50]: MANUAL[f'vunesp-cetesb-2013-{v}#{n}']=f'vunesp-cetesb-2013#{n}'
MANUAL['vunesp-cetesb-2013-esc#9']='vunesp-cetesb-2013#9'
for n in range(1,31): MANUAL[f'fcc-metro-2014-almx#{n}']=f'fcc-metro-2014-sec#{n}'
byid={r['id']:r for r in out}
for r in out:
    key=re.sub(r'\W+','',(r['statement']+''.join(r['options'].values())).lower())
    if r['id'] in MANUAL:
        k2=byid[MANUAL[r['id']]]
        while k2.get('duplicate_of'): k2=byid[k2['duplicate_of']]
        r['status']='duplicada'; r['duplicate_of']=k2['id']; k2.setdefault('also',[]).append(f"{r['cargo']} – Q{r['n']}"); continue
    if key in seen and r['status']=='ok' and seen[key]['status']=='excluida':
        r['status']='excluida'; r['exclude_reason']=seen[key].get('exclude_reason'); r['duplicate_of']=seen[key]['id']; continue
    if key in seen and r['status']=='ok':
        r['status']='duplicada'; r['duplicate_of']=seen[key]['id']; seen[key].setdefault('also',[]).append(f"{r['cargo']} – Q{r['n']}")
    elif r['status'] in ('ok','excluida') and key not in seen: seen[key]=r
json.dump(out,open('final.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter((r['exam'],r['status']) for r in out))
# outlier E options
for r in out:
    o=r['options']; L=[len(o.get(x,'')) for x in 'ABCD']
    if r['status']=='ok' and len(o.get('E',''))>max(L+[20])*2.2: print('LONG E',r['id'],o['E'][-120:])

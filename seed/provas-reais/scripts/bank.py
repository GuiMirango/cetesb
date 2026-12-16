import json,sys,re,urllib.parse
sys.path.insert(0,'/home/user/cetesb/seed')
import topics as T
R=json.load(open('final.json')); C=json.load(open('cls.json')); REC=json.load(open('recur.json'))
import importlib.util
spec=importlib.util.spec_from_file_location('pp','parse.py'); pp=importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
TOP={t['id']:t for t in T.TOPICS}
EG='https://www.estudegratis.com.br/images/provas/'
URL={
 'fcc-manausprev-2021':'https://repositorio22.wordpress.com/wp-content/uploads/2026/05/fcc-2021-manausprev-tecnico-previdenciario-especialidade-administrativa-prova.pdf',
 'fcc-inss-2012':'https://repositorio22.wordpress.com/wp-content/uploads/2026/08/fcc-2012-inss-tecnico-do-seguro-social-prova.pdf',
 'fcc-cremesp-2016':'https://repositorio22.wordpress.com/wp-content/uploads/2026/11/oficial_administrativo_cremesp.pdf',
 'fcc-sabesp-2018':EG+'prova-tecnico-em-gestao-sabesp-2018.pdf',
 'fcc-metro-2014-aa':EG+'29098-fcc-2014-metro-sp-assistente-administrativo-junior-prova.pdf',
 'fcc-metro-2014-sec':EG+'29101-fcc-2014-metro-sp-assistente-administrativo-junior-secretaria-prova.pdf',
 'fcc-metro-2014-almx':EG+'29103-fcc-2014-metro-sp-oficial-logistica-almoxarifado-prova.pdf',
 'vunesp-cetesb-2013':'https://www.estudegratis.com.br/provas/vunesp-2013-cetesb-tecnico-administrativo',
 'vunesp-cetesb-2013-rh':EG+'25045-vunesp-2013-cetesb-tecnico-administrativo-recursos-humanos-prova.pdf',
 'vunesp-cetesb-2013-sec':EG+'25046-vunesp-2013-cetesb-tecnico-administrativo-secretaria-prova.pdf',
 'vunesp-cetesb-2013-esc':EG+'25062-vunesp-2013-cetesb-escriturario-prova.pdf',
}
NOTE={'fcc-metro-2014-aa':'A mesma prova (caderno idêntico) foi aplicada também aos cargos Assistente Administrativo Júnior – Gestão de Serviço Patrimonial e – Central de Informação de Manutenção.',
 'fcc-cremesp-2016':'Gabarito preliminar divulgado pela FCC.',
 'vunesp-cetesb-2009':'Banca VUNESP (não FCC) – usada por ser prova da própria CETESB.','vunesp-cetesb-2013':'Banca VUNESP (não FCC) – usada por ser prova da própria CETESB.'}
exams=[]
for k,s in pp.SRC.items():
    rs=[r for r in R if r['exam']==k]
    url=URL.get(k)
    q=f"{s[1]} {s[3]} {s[2]} {s[4]} prova pdf"
    exams.append({'id':k,'banca':s[1],'orgao':s[2],'ano':s[3],'cargo':s[4],'source_url':url,
      'search_url':'https://www.google.com/search?q='+urllib.parse.quote(q),
      'total_questions':len(rs),'used_questions':sum(1 for r in rs if r['status']=='ok' and C.get(r['id'],{}).get('topic') in TOP),
      'excluded':sum(r['status']=='excluida' for r in rs),'anuladas':sum(r['status']=='anulada' for r in rs),
      'duplicadas':sum(r['status']=='duplicada' for r in rs),
      'fora_edital':sum(1 for r in rs if r['status']=='ok' and C.get(r['id'],{}).get('topic')=='fora'),
      'notes':NOTE.get(k) or (('Banca VUNESP – prova da própria CETESB.') if s[1]=='VUNESP' else None)})
def subj(tid): return TOP[tid]['s']
def label(r): return f"{r['banca']} · {r['orgao']} {r['ano']} · {r['cargo']} · Questão {r['n']}"
qs=[]
for r in R:
    c=C.get(r['id'])
    if r['status']!='ok' or not c or c['topic'] not in TOP: continue
    tid=c['topic']; rec=REC[tid]
    note=c['note']
    corr=note if note and 'correlat' in note else None
    sup=r['support']
    if sup: sup=re.sub(r'^Atenção:.*?(abaixo|seguinte|a seguir)\.?\s*\n','',sup,flags=re.S).strip()
    qs.append({'id':r['id'],'subject_id':subj(tid),'topic_id':tid,'statement':r['statement'],'support_text':sup,
      'options':r['options'],'correct':r['answer'],'is_real':True,'exam_id':r['exam'],'question_number':r['n'],
      'source_label':label(r),'also_in':r.get('also',[]),'adapted_note':r.get('adapted'),'correlated_note':corr,
      'badge':None})
json.dump({'exams':exams,'questions':qs},open('bank.json','w'),ensure_ascii=False,indent=1)
print(len(qs),'questions'); 
for e in exams: print(e['id'],e['total_questions'],e['used_questions'],e['fora_edital'],e['excluded'],e['anuladas'],e['duplicadas'])

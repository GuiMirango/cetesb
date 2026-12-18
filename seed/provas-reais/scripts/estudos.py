import json,sys
sys.path.insert(0,'.')
from topics_real import T
from ineditas_extra import X
B=json.load(open('bank.json'));R=json.load(open('recur.json'))
Q={q['id']:q for q in B['questions']}
NEX=len(B['exams'])
from cetesb2024_data import FOCO as F24
C24={}
for q in B['questions']:
    if q['exam_id']=='fcc-cetesb-2024': C24.setdefault(q['topic_id'],[]).append(q['question_number'])
SH={'fcc-cetesb-2024':'CETESB 2024 (FCC)','fcc-trt4-2022':'TRT-4 2022','fcc-manausprev-2021':'Manausprev 2021','fcc-cremesp-2016':'CREMESP 2016','fcc-trt4-2015':'TRT-4 2015','fcc-inss-2012':'INSS 2012','fcc-bb-2013':'BB 2013','fcc-trt4-2011':'TRT-4 2011','fcc-sabesp-2018':'SABESP 2018','fcc-metro-2014-aa':'Metrô 2014','fcc-metro-2014-sec':'Metrô 2014 Secretaria','vunesp-cetesb-2013':'CETESB 2013','fcc-metro-2014-almx':'Metrô 2014 Almoxarifado','vunesp-cetesb-2013-rh':'CETESB 2013 RH','vunesp-cetesb-2013-sec':'CETESB 2013 Secretária','vunesp-cetesb-2013-esc':'CETESB 2013 Escriturário','vunesp-cetesb-2009':'CETESB 2009'}
def lab(i):
    e,n=i.split('#'); return f"{SH[e]} Q{n}"
def q(s): return 'NULL' if s is None else "'"+str(s).replace("'","''")+"'"
def arr(l): return "ARRAY["+",".join(q(x) for x in l)+"]::text[]"
def j(o): return q(json.dumps(o,ensure_ascii=False))+'::jsonb'
out=[]
NEW='nap-gestao-pessoas'
out.append(f"INSERT INTO topics (id,subject_id,name,recurrence,recurrence_hits,recurrence_sample,fcc_pattern,focus_points,sort_order,real_question_count,real_exam_count,real_refs) VALUES ({q(NEW)},'nap','Gestão de pessoas do quadro próprio e terceirizadas','baixa',0,16,'',ARRAY[]::text[],999,0,0,'[]'::jsonb) ON CONFLICT (id) DO NOTHING;")
for tid,(how,fp) in T.items():
    v=R.get(tid,{'hits':0,'provas':0,'ids':[]})
    pat=how
    n24=C24.get(tid,[])
    if n24:
        pat=(f"CAIU NA PROVA DA PRÓPRIA CETESB (FCC 2024): {len(n24)} {'questão' if len(n24)==1 else 'questões'} — "
             +"; ".join(f"Q{n}: {F24[n]}" for n in n24)+".\n\nNas outras provas analisadas: "+how)
    if v['hits']:
        pat+=f"\n\nOnde caiu ({v['hits']} questões reais em {v['provas']} das {NEX} provas): "+"; ".join(lab(i) for i in v['ids'])+"."
    else:
        pat+=f"\n\nNão há questão real deste tópico nas {NEX} provas analisadas. As questões de treino aqui são inéditas e vêm identificadas como tal."
    sets=[f"fcc_pattern={q(pat)}"]
    if fp or n24:
        pts=[F24[n]+" — caiu em: CETESB 2024 (FCC) Q"+str(n) for n in n24]
        for p,ids in fp:
            pts.append(p+(" — caiu em: "+", ".join(lab(i) for i in ids) if ids else " — está no edital 2026; não caiu nas provas analisadas"))
        sets.append(f"focus_points={arr(pts)}")
    out.append(f"UPDATE topics SET {', '.join(sets)} WHERE id={q(tid)};")
SL='Questão inédita (estilo FCC) — NÃO caiu em prova; usada só porque o tema não apareceu nas provas analisadas'
for x in [x for x in X if R.get(x['t'],{}).get('hits',0)<3]:
    out.append("INSERT INTO questions (id,subject_id,topic_id,statement,support_text,options,correct,explanation,wrong_explanations,badge,source_label,difficulty,is_real) VALUES ("+
      ",".join([q(x['id']),q(x['s']),q(x['t']),q(x['st']),'NULL',j(x['o']),q(x['c']),q(x['e']),j(x['w']),'NULL',q(SL),str(x['d']),'false'])+
      ") ON CONFLICT (id) DO UPDATE SET statement=EXCLUDED.statement,options=EXCLUDED.options,correct=EXCLUDED.correct,explanation=EXCLUDED.explanation,wrong_explanations=EXCLUDED.wrong_explanations,source_label=EXCLUDED.source_label;")
# reorder topics within subject by real count desc, keeping subject blocks
out.append("""WITH b AS (SELECT subject_id, min(sort_order) FILTER (WHERE sort_order<999) base FROM topics GROUP BY subject_id),
r AS (SELECT t.id, b.base + row_number() OVER (PARTITION BY t.subject_id ORDER BY t.real_question_count DESC, t.sort_order) - 1 AS so FROM topics t JOIN b USING (subject_id))
UPDATE topics t SET sort_order = r.so*10 FROM r WHERE r.id=t.id;""")
open('load/90.sql','w').write("\n".join(out))
print(len(out), sum(len(s) for s in out))

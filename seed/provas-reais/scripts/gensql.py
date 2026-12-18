import json,re,glob,sys
sys.path.insert(0,'/home/user/cetesb/seed'); import topics as T
D=json.load(open('bank.json')); REC=json.load(open('recur.json')); LV=json.load(open('levels.json'))
CM={}
for f in sorted(glob.glob('cm_*.json')): CM.update(json.load(open(f)))
NEX=len(D['exams'])
SUP=str.maketrans('0123456789-+n','⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ')
def disp(t):
    if t is None: return None
    t=re.sub(r'<sup>([^<]*)</sup>',lambda m:m.group(1).translate(SUP) if all(c in '0123456789-+n' for c in m.group(1)) else '^'+m.group(1),t)
    t=re.sub(r'<(b|i)>(.*?)</\1>',r'<u>\2</u>',t,flags=re.S)
    t=re.sub(r'</u>(\s*)<u>',r'\1',t)
    return t
def plain(t):
    if t is None: return None
    t=re.sub(r'<sup>([^<]*)</sup>',lambda m:m.group(1).translate(SUP),t)
    t=re.sub(r'</?(u|b|i)>','',t)
    t=re.sub(r'^Atenção:.*?(abaixo|seguinte|a seguir)\.?\s*\n','',t,flags=re.S)
    return t.strip()
def q(s): return 'NULL' if s is None else "'"+str(s).replace("'","''")+"'"
def j(o): return q(json.dumps(o,ensure_ascii=False))+'::jsonb'
EX={e['id']:e for e in D['exams']}
out=[]
# exams
vals=[]
for i,e in enumerate(D['exams']):
    vals.append(f"({q(e['id'])},{q(e['banca'])},{q(e['orgao'])},{e['ano']},{q(e['cargo'])},{q(e['source_url'])},{q(e['search_url'])},{e['total_questions']},{e['used_questions']},{e['fora_edital']},{e['excluded']},{e['anuladas']},{e['duplicadas']},{q(e['notes'])},{i})")
out.append("INSERT INTO exams (id,banca,orgao,ano,cargo,source_url,search_url,total_questions,used_questions,fora_edital,excluded,anuladas,duplicadas,notes,sort_order) VALUES\n"+",\n".join(vals)+"\nON CONFLICT (id) DO UPDATE SET banca=EXCLUDED.banca,orgao=EXCLUDED.orgao,ano=EXCLUDED.ano,cargo=EXCLUDED.cargo,source_url=EXCLUDED.source_url,search_url=EXCLUDED.search_url,total_questions=EXCLUDED.total_questions,used_questions=EXCLUDED.used_questions,fora_edital=EXCLUDED.fora_edital,excluded=EXCLUDED.excluded,anuladas=EXCLUDED.anuladas,duplicadas=EXCLUDED.duplicadas,notes=EXCLUDED.notes,sort_order=EXCLUDED.sort_order;")
keep=[t for t,v in REC.items() if v['hits']<3]
out.append("DELETE FROM questions WHERE is_real=false AND topic_id NOT IN ("+",".join(q(t) for t in keep)+");")
out.append("UPDATE questions SET source_label='Questão inédita (estilo FCC) — NÃO caiu em prova; usada só porque o tema quase não apareceu nas provas analisadas', badge=NULL WHERE is_real=false;")
def badge(tid):
    v=REC[tid]; return f"Tema caiu {v['hits']}× em {v['provas']} das {NEX} provas analisadas"
rows=[]
for x in D['questions']:
    e=EX[x['exam_id']]
    lab=x['source_label']
    if e['orgao']=='CETESB': lab+=' (prova da própria CETESB'+(', concurso anterior pela FCC' if e['banca']=='FCC' else '')+')'
    if x['also_in']: lab+=' · Também caiu em: '+'; '.join(f"{e['orgao']} {e['ano']} – {a}" for a in x['also_in'])
    cm=CM.get(x['id'])
    expl=(cm+'\n\n' if cm else '')+f"Gabarito oficial da banca: {x['correct']}."
    if x['correlated_note']: expl+=f"\nAtenção: questão correlata — {x['correlated_note']}."
    if x['adapted_note']: expl+=f"\nAdaptação: {x['adapted_note']}"
    if e['source_url']: expl+=f"\nProva original (cópia arquivada): {e['source_url']}"
    opts={k:disp(v) for k,v in x['options'].items()}
    rows.append(f"({q(x['id'])},{q(x['subject_id'])},{q(x['topic_id'])},{q(disp(x['statement']))},{q(plain(x['support_text']))},{j(opts)},{q(x['correct'])},{q(expl)},'{{}}'::jsonb,{q(badge(x['topic_id']))},{q(lab)},2,true,{q(x['exam_id'])},{x['question_number']},{j(x['also_in'])},{q(x['adapted_note'])},{q(x['correlated_note'])},{q(cm)})")
COLS="id,subject_id,topic_id,statement,support_text,options,correct,explanation,wrong_explanations,badge,source_label,difficulty,is_real,exam_id,question_number,also_in,adapted_note,correlated_note,comment"
UPD=",".join(f"{c}=EXCLUDED.{c}" for c in COLS.split(',')[1:])
for i in range(0,len(rows),40):
    out.append(f"INSERT INTO questions ({COLS}) VALUES\n"+",\n".join(rows[i:i+40])+f"\nON CONFLICT (id) DO UPDATE SET {UPD};")
# topics
ups=[]
for tid,v in REC.items():
    refs=[{'question_id':i,'label':l} for i,l in zip(v['ids'],v['refs'])]
    if v['hits']:
        pat=f"Caiu {v['hits']}× em {v['provas']} das {NEX} provas analisadas. Onde caiu: "+'; '.join(v['refs'][:8])+(f"; e mais {v['hits']-8}." if v['hits']>8 else '.')
    else:
        pat=f"Não apareceu em nenhuma das {NEX} provas analisadas. Está no edital: estude o essencial e treine com as questões inéditas."
    ups.append(f"UPDATE topics SET recurrence={q(LV[tid])}, recurrence_hits={v['provas']}, recurrence_sample={NEX}, real_question_count={v['hits']}, real_exam_count={v['provas']}, real_refs={j(refs)}, fcc_pattern={q(pat)} WHERE id={q(tid)};")
out.append("\n".join(ups))
import os
os.makedirs('load',exist_ok=True)
for f in glob.glob('load/*.sql'): os.remove(f)
for i,s in enumerate(out): open(f'load/{i:02d}.sql','w').write(s)
print(len(out),'files',[len(s) for s in out], 'comments',sum(1 for x in D['questions'] if x['id'] in CM))

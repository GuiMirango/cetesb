import json,re,sys
B=json.load(open('bank.json'))['questions']
subs=sys.argv[1].split(','); off=int(sys.argv[2]) if len(sys.argv)>2 else 0; lim=int(sys.argv[3]) if len(sys.argv)>3 else 999
sel=[q for q in B if q['subject_id'] in subs or q['topic_id'] in subs][off:off+lim]
def s(t): return re.sub(r'<[^>]+>','',t or '').replace('\n',' ')
for q in sel:
    print(f"## {q['id']} [{q['correct']}] {q['topic_id']}")
    if q['support_text']: print('  SUP:',s(q['support_text'])[:500])
    print('  ',s(q['statement'])[:900])
    for k,v in q['options'].items(): print(f"   {k}) {s(v)[:220]}")
print(len(sel),file=sys.stderr)

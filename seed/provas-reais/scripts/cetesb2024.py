"""Acrescenta a prova FCC 2024 da CETESB ao pipeline (final.json, cls.json, cm_cetesb2024.json).
Roda depois de buildcls.py; é idempotente. Confere o gabarito com o PDF oficial arquivado."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cetesb2024_data import EXAM, GAB, SUP, Q
os.chdir(os.path.join(HERE, '..'))
pdf = 'arquivos/fcc-cetesb-2024/gabarito.pdf'
if os.path.exists(pdf):
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    off = dict(re.findall(r'^\s*(\d{1,2})\s+([A-E])\s+Gabarito', txt, re.M))
    assert len(off) == 60 and all(off[str(i + 1)] == GAB[i] for i in range(60)), 'gabarito divergente do PDF oficial'
assert [q['n'] for q in Q] == list(range(1, 61))
untag = lambda t: re.sub(r'</?i>', '', t)
F = [r for r in json.load(open('final.json')) if r['exam'] != EXAM['id']]
C = json.load(open('cls.json')); CM = {}
for q in Q:
    rid = f"{EXAM['id']}#{q['n']}"
    F.append({'id': rid, 'exam': EXAM['id'], 'banca': EXAM['banca'], 'orgao': EXAM['orgao'], 'ano': EXAM['ano'], 'cargo': EXAM['cargo'],
              'n': q['n'], 'section': q['sec'], 'support': SUP.get(q.get('sup')), 'statement': untag(q['st']),
              'options': {k: untag(v) for k, v in q['o'].items()}, 'answer': GAB[q['n'] - 1], 'status': 'ok',
              **({'adapted': q['adapted']} if q.get('adapted') else {})})
    C[rid] = {'topic': q['topic'], 'note': None}
    CM[rid] = q['c']
json.dump(F, open('final.json', 'w'), ensure_ascii=False, indent=1)
json.dump(C, open('cls.json', 'w'), ensure_ascii=False, indent=1)
json.dump(CM, open('cm_cetesb2024.json', 'w'), ensure_ascii=False, indent=1)
print('CETESB 2024:', len(Q), 'questões;', sum(q['topic'] != 'fora' for q in Q), 'no edital 2026')

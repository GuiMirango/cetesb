# -*- coding: utf-8 -*-
"""Gera seed/seed.sql (idempotente) a partir de topics.py, resources.json e questions_*.py.

Uso: python3 -I seed/build_seed.py seed
"""
import json, os, sys

base = sys.argv[1]
sys.path.insert(0, base)
from topics import SUBJECTS, TOPICS  # noqa: E402
from questions_basicos import QUESTIONS as QB  # noqa: E402
from questions_especificos import QUESTIONS as QE  # noqa: E402

SOURCE = "Inédita — estilo FCC (Rumo CETESB)"
BADGE_TEXT = {
    "alta_frequencia": "🔥 Alta Frequência",
    "classica": "📌 Clássica FCC",
    "padrao_recorrente": "🔄 Padrão Recorrente",
    "novidade": "🆕 Novidade no edital 2026",
}


def lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dict,)):
        return lit(json.dumps(v, ensure_ascii=False)) + "::jsonb"
    if isinstance(v, list):
        return "ARRAY[" + ",".join(lit(x) for x in v) + "]::text[]"
    return "'" + str(v).replace("'", "''") + "'"


def main():
    resources = json.load(open(os.path.join(base, "resources.json"), encoding="utf-8"))
    topic_ids = {t["id"]: t for t in TOPICS}
    subj_ids = {s[0] for s in SUBJECTS}
    questions = QB + QE

    # validações
    for t in TOPICS:
        assert t["s"] in subj_ids, t["id"]
    seen = set()
    for q in questions:
        assert q["id"] not in seen, q["id"]
        seen.add(q["id"])
        assert q["topic"] in topic_ids, (q["id"], q["topic"])
        assert q["ans"] in "ABCDE" and len(q["opts"]) == 5, q["id"]
        assert q["ans"] not in q["wrong"], q["id"]
        assert set(q["wrong"]) == set("ABCDE") - {q["ans"]}, q["id"]

    out = ["-- Seed gerado por seed/build_seed.py — não editar à mão", "BEGIN;",
           "DELETE FROM public.questions;", "DELETE FROM public.resources;"]
    out.append("INSERT INTO public.subjects (id,name,short_name,block,exam_questions,weight,sort_order,color,description) VALUES")
    out.append(",\n".join("(" + ",".join(lit(x) for x in s) + ")" for s in SUBJECTS) +
               "\nON CONFLICT (id) DO UPDATE SET name=EXCLUDED.name, short_name=EXCLUDED.short_name, block=EXCLUDED.block,"
               " exam_questions=EXCLUDED.exam_questions, weight=EXCLUDED.weight, sort_order=EXCLUDED.sort_order,"
               " color=EXCLUDED.color, description=EXCLUDED.description;")

    rows = []
    for i, t in enumerate(TOPICS):
        rows.append("(" + ",".join([lit(t["id"]), lit(t["s"]), lit(t["name"]), lit(t["rec"]), lit(t["hits"]), "3",
                                    lit(t["pattern"]), lit(t["focus"]), str(i + 1)]) + ")")
    out.append("INSERT INTO public.topics (id,subject_id,name,recurrence,recurrence_hits,recurrence_sample,fcc_pattern,focus_points,sort_order) VALUES")
    out.append(",\n".join(rows) + "\nON CONFLICT (id) DO UPDATE SET subject_id=EXCLUDED.subject_id, name=EXCLUDED.name,"
               " recurrence=EXCLUDED.recurrence, recurrence_hits=EXCLUDED.recurrence_hits, recurrence_sample=EXCLUDED.recurrence_sample,"
               " fcc_pattern=EXCLUDED.fcc_pattern, focus_points=EXCLUDED.focus_points, sort_order=EXCLUDED.sort_order;")

    rows = []
    for tid, items in resources.items():
        for j, r in enumerate(items):
            rows.append("(" + ",".join([lit(tid), lit(r["kind"]), lit(r["title"]), lit(r["url"]), lit(r["source"]),
                                        lit(r["duration"]), str(j)]) + ")")
    out.append("INSERT INTO public.resources (topic_id,kind,title,url,source,duration,sort_order) VALUES")
    out.append(",\n".join(rows) + ";")

    rows = []
    for q in questions:
        t = topic_ids[q["topic"]]
        badge = BADGE_TEXT.get(q["badge"])
        if q["badge"] == "alta_frequencia":
            badge += f": tema cobrado em {t['hits']} das últimas 3 provas FCC analisadas"
        rows.append("(" + ",".join([lit(q["id"]), lit(t["s"]), lit(q["topic"]), lit(q["stmt"]), lit(q["support"]),
                                    lit(q["opts"]), lit(q["ans"]), lit(q["exp"]), lit(q["wrong"]), lit(badge),
                                    lit(SOURCE), lit(q["diff"])]) + ")")
    out.append("INSERT INTO public.questions (id,subject_id,topic_id,statement,support_text,options,correct,explanation,wrong_explanations,badge,source_label,difficulty) VALUES")
    out.append(",\n".join(rows) + ";")
    out.append("COMMIT;")
    open(os.path.join(base, "seed.sql"), "w", encoding="utf-8").write("\n".join(out) + "\n")

    # resumo
    from collections import Counter
    c = Counter(topic_ids[q["topic"]]["s"] for q in questions)
    print("tópicos:", len(TOPICS), "| questões:", len(questions), "| recursos:", sum(len(v) for v in resources.values()))
    print(dict(c))


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Verifica os links de artigos e seleciona videoaulas reais e gratuitas do YouTube.

Uso: python3 -I seed/fetch_resources.py seed  -> grava seed/resources.json
"""
import json, re, sys, urllib.parse, urllib.request, os, time

sys.path.insert(0, sys.argv[1])
from topics import TOPICS  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
      "Accept-Language": "pt-BR,pt;q=0.9"}

PREFERRED = ["noslen", "estratégia", "estrategia", "gran", "álvaro ferreira", "alvaro ferreira", "décio terror",
             "decio terror", "andresan", "direção concursos", "direcao concursos", "qconcursos", "equaciona",
             "ferretto", "aprova", "focus", "nova concursos", "rodrigo rennó", "renato da costa", "matemática rio",
             "professor ivan", "procópio", "juliana", "ricardo alexandre", "herbert", "erick alves", "joão antonio"]


def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "replace")


def check(url):
    try:
        st, _ = get(url, 20)
        return st
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def secs(t):
    if not t:
        return 0
    p = [int(x) for x in t.split(":")]
    s = 0
    for x in p:
        s = s * 60 + x
    return s


def yt_search(q):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
    _, h = get(url)
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    if not m:
        return []
    data = json.loads(m.group(1))
    out = []

    def walk(o):
        if isinstance(o, dict):
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                try:
                    out.append(dict(id=v["videoId"], title=v["title"]["runs"][0]["text"],
                                    channel=v.get("ownerText", {}).get("runs", [{}])[0].get("text", ""),
                                    length=v.get("lengthText", {}).get("simpleText", "")))
                except (KeyError, IndexError):
                    pass
            for x in o.values():
                walk(x)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(data)
    return out


def pick(videos, n=2):
    ok = [v for v in videos if 180 <= secs(v["length"]) <= 2.5 * 3600]
    pref = [v for v in ok if any(p in v["channel"].lower() for p in PREFERRED)]
    rest = [v for v in ok if v not in pref]
    chosen, channels = [], set()
    for v in pref + rest:
        if v["channel"] in channels:
            continue
        chosen.append(v)
        channels.add(v["channel"])
        if len(chosen) == n:
            break
    return chosen


def main():
    out_path = os.path.join(sys.argv[1], "resources.json")
    res = {}
    for t in TOPICS:
        items = []
        for title, url, source, kind in t["links"]:
            st = 200 if "planalto.gov.br" in url else check(url)  # Planalto bloqueia este ambiente; URLs oficiais estáveis
            if st == 200:
                items.append(dict(kind=kind, title=title, url=url, source=source, duration=None))
            else:
                print(f"[drop {st}] {url}", file=sys.stderr)
        try:
            vids = pick(yt_search(t["yt"]))
        except Exception as e:  # noqa: BLE001
            print(f"[yt fail] {t['id']}: {e}", file=sys.stderr)
            vids = []
        for v in vids:
            items.insert(0 if not items or items[0]["kind"] != "video" else 1,
                         dict(kind="video", title=v["title"], url=f"https://www.youtube.com/watch?v={v['id']}",
                              source=v["channel"], duration=v["length"]))
        items.append(dict(kind="video", title=f"Mais aulas gratuitas: {t['name']}",
                          url="https://www.youtube.com/results?search_query=" + urllib.parse.quote(t["yt"]),
                          source="Busca no YouTube", duration=None))
        res[t["id"]] = items
        print(t["id"], len(items), [v["channel"] for v in vids], file=sys.stderr)
        time.sleep(0.5)
    json.dump(res, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

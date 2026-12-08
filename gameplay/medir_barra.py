"""Mede a faixa preta no TOPO de cada cena (algumas cutscenes vêm com ~70–84 px de preto) e grava "barra" em gameplay/acao.json.
O curiosita.py (tela cheia) corta essa faixa e amplia a cena para preencher 1080x1920."""
import json, os, re, subprocess, collections, concurrent.futures as cf
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(BASE, "gameplay", "acao.json")
acao = json.load(open(ARQ, encoding="utf-8"))
def medir(cid):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", os.path.join(BASE, "saida", "_cenas", cid + ".mp4"), "-vf", "cropdetect=limit=20:round=2:reset=1",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ys = [int(h) and int(y) for w, h, x, y in re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr) if int(y) + int(h) >= 1916]
    if not ys:
        return cid, 0
    y, n = collections.Counter(ys).most_common(1)[0]
    return cid, y if 12 <= y <= 200 and n >= len(ys) * 0.6 else 0     # só faixa estável no topo
with cf.ThreadPoolExecutor(6) as ex:
    for cid, y in ex.map(medir, list(acao)):
        acao[cid]["barra"] = y
json.dump(acao, open(ARQ, "w", encoding="utf-8"), indent=0)
c = collections.Counter(v["barra"] > 0 for v in acao.values()); print("com faixa:", c[True], "sem:", c[False])

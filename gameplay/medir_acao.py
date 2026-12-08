"""Mede o quanto cada cena do banco é "de ação": movimento da imagem (YDIF médio entre quadros)
e barulho do jogo (pico e média de volume). Grava gameplay/acao.json {id: {mov, pico, rms, nota}}.
Usado pelo curiosita.py para escolher a cena de abertura (o "vídeo foda no começo") dos TikToks."""
import json, os, re, subprocess, sys, concurrent.futures as cf
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
banco = json.load(open(os.path.join(BASE, "gameplay", "cenas.json"), encoding="utf-8"))["itens"]
SAIDA = os.path.join(BASE, "gameplay", "acao.json")
feito = json.load(open(SAIDA, encoding="utf-8")) if os.path.exists(SAIDA) else {}

def medir(c):
    arq = os.path.join(BASE, "saida", "_cenas", c["id"] + ".mp4")
    if not os.path.exists(arq):
        return c["id"], None
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", arq, "-vf", "scale=120:214,signalstats,metadata=print:key=lavfi.signalstats.YDIF",
                        "-af", "astats=metadata=1:reset=0,ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ydif = [float(x) for x in re.findall(r"YDIF=([\d.]+)", r.stderr)]
    pico = re.findall(r"Peak level dB:\s*(-?[\d.]+|-inf)", r.stderr)
    rms = re.findall(r"RMS level dB:\s*(-?[\d.]+|-inf)", r.stderr)
    f = lambda v: -90.0 if not v or v[-1] == "-inf" else float(v[-1])
    return c["id"], {"mov": round(sum(ydif) / len(ydif), 2) if ydif else 0, "pico": f(pico), "rms": f(rms)}

pend = [c for c in banco if c["id"] not in feito]
with cf.ThreadPoolExecutor(6) as ex:
    for i, (cid, m) in enumerate(ex.map(medir, pend)):
        if m: feito[cid] = m
        if i % 200 == 0: print(i, "/", len(pend), flush=True)
# nota 0–100: metade movimento, metade som (normalizados pelo banco)
movs = sorted(v["mov"] for v in feito.values()); rmss = sorted(v["rms"] for v in feito.values())
pct = lambda lista, x: 100 * sum(1 for y in lista if y <= x) / len(lista)
for v in feito.values():
    v["nota"] = round(0.6 * pct(movs, v["mov"]) + 0.4 * pct(rmss, v["rms"]), 1)
json.dump(feito, open(SAIDA, "w", encoding="utf-8"), indent=0)
print("medidas", len(feito))

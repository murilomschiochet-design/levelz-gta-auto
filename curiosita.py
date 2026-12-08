"""Shorts de CURIOSIDADE (formato desde 24/11/2026): cenas da nossa gameplay trocando a cada 2-3 s, narração em
italiano (edge-tts, rápida e sem pausas) e legenda grande no meio da tela, palavra por palavra.

  python curiosita.py dia-XX      -> gera saida/dia-XX/<id>.mp4 para cada short com "curiosita": true do roteiro

Cada short do roteiro (escrito pela rotina das 08:30, veja ROTINA.md):
  {"id": "c1", "hora": "10:00", "curiosita": true, "gancho": "TRUCCO SEGRETO: PRIMA PERSONA",
   "texto": "Lo sapevi? In GTA 6 ...", "cenas": [{"de": "Lo sapevi", "cena": "20261123-000618-041"}, ...],
   "titulo_yt": "... #Shorts", "descricao": "...", "hashtags": [...], "legenda": "...", "fonte": "..."}
"de" = primeiras palavras da frase onde a cena entra (a 1ª cena entra no começo). As cenas vêm do banco
gameplay/cenas.json (o painel de cortes do PC corta e publica; folhas de contato em gameplay/cenas/folhas/).
"""
import asyncio
import glob
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.request

try:
    import truststore
    truststore.inject_into_ssl()
except Exception:
    pass
import edge_tts

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = json.load(open(os.path.join(BASE, "config.json"), encoding="utf-8"))
BANCO = os.path.join(BASE, "gameplay", "cenas.json")
VOZ = CONFIG.get("voz", "it-IT-GiuseppeMultilingualNeural")
VOZ_RESERVA = "it-IT-DiegoNeural"   # só se a principal não responder
VELOCIDADE = "+18%"
PAUSA_MAX = 0.08          # silêncio máximo entre palavras (s)
CENA_DUR = 3.4            # cada cena do banco tem 3,5 s
FONTE = "Anton"           # modelo/fonts/Anton-Regular.ttf (instalada no workflow)
FLASH_N = int(CONFIG.get("curiosita_flashes", 5))      # abertura: cortes rápidos com flash + clique de câmera
FLASH_DUR = 0.2
# "faixas": título fixo numa faixa preta em cima, gameplay no meio, legenda numa faixa preta embaixo (estilo dos shorts
# de "final explicado" que bombam); "tela_cheia": o estilo antigo (gameplay na tela toda, legenda no meio)
# Desde 08/12 o TikTok usa "tela_cheia" (pedido do Murilo): roteiros tt-* ou LAYOUT=... no ambiente. O YouTube segue no config.
LAYOUT = os.environ.get("CURIOSITA_LAYOUT") or ("tela_cheia" if len(sys.argv) > 1 and sys.argv[1].startswith("tt-")
                                                 else CONFIG.get("curiosita_layout", "faixas"))
MEIO_Y, MEIO_H = 470, 1060        # faixa do meio (gameplay) no layout "faixas"
# tela cheia (TikTok, 08/12): sem título em cima e sem flashes; abre com uma cena forte (gameplay/aberturas.json) com o som do jogo alto
if LAYOUT == "tela_cheia":
    FLASH_N = 0
ABERTURA_DUR = 1.8
LOGO_W, LOGO_Y, LOGO_ATE, LOGO_FADE = 300, 800, 2.2, 1.3   # TikTok: largura, base (px), some a partir de / durante (s)
MUSICAS = sorted(glob.glob(os.path.join(BASE, "musica", "*.mp3")))   # trilhas livres da YouTube Audio Library
MUSICA_VOL = 0.05
USAR_ABERTURA = False     # 08/12: Murilo não gostou da cena de ação solta no começo; o vídeo abre direto na 1ª cena do roteiro
ABERTURAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gameplay", "aberturas.json")


def escolher_abertura(por_id, ja):
    """A cena de abertura menos usada (e que ainda não saiu neste lote); conta o uso em aberturas.json."""
    if not os.path.exists(ABERTURAS):
        return None
    doc = json.load(open(ABERTURAS, encoding="utf-8"))
    cands = [c for c in doc["cenas"] if c in por_id and c not in ja] or [c for c in doc["cenas"] if c in por_id]
    if not cands:
        return None
    c = min(cands, key=lambda x: (doc["usos"].get(x, 0), doc["cenas"].index(x)))
    doc["usos"][c] = doc["usos"].get(c, 0) + 1
    json.dump(doc, open(ABERTURAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ja.add(c)
    return c


ABERTURAS_DO_LOTE = set()
_ACAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gameplay", "acao.json")
BARRA = {k: v.get("barra", 0) for k, v in json.load(open(_ACAO, encoding="utf-8")).items()} if os.path.exists(_ACAO) else {}


def rodar(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-600:])
    return r.stdout


def duracao(arq):
    return float(rodar(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq]).strip())


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if not unicodedata.combining(c)))


# ---------------------------------------------------------------- voz
async def _tts(texto, destino, voz=VOZ):
    com = edge_tts.Communicate(texto, voz, rate=VELOCIDADE, boundary="WordBoundary")
    palavras = []
    with open(destino, "wb") as f:
        async for c in com.stream():
            if c["type"] == "audio":
                f.write(c["data"])
            elif c["type"] == "WordBoundary":
                palavras.append({"t": c["offset"] / 1e7, "d": c["duration"] / 1e7, "w": c["text"]})
    return palavras


def narrar(texto, base):
    """Gera base.mp3 (rápido, sem pausas longas) e devolve as palavras com o tempo já corrigido."""
    # 24/11: no GitHub o edge-tts falhou 3 vezes seguidas em 3 de 6 shorts ("No audio was received").
    # Agora: 7 tentativas com espera crescente; as 2 últimas com a voz reserva.
    for tentativa in range(7):
        voz = VOZ if tentativa < 5 else VOZ_RESERVA
        try:
            palavras = asyncio.run(_tts(texto, base + "-bruto.mp3", voz))
            if palavras:
                if voz != VOZ:
                    print(f"   voz: usei a reserva {voz}")
                break
        except Exception as e:
            print(f"   voz: tentativa {tentativa + 1} falhou ({e})")
        time.sleep(min(60, 5 * 2 ** tentativa))
    else:
        raise RuntimeError("edge-tts não respondeu")
    trechos, novo, corte, ini = [], [], 0.0, 0.0
    for i, p in enumerate(palavras):
        fim_p = p["t"] + p["d"]
        prox = palavras[i + 1]["t"] if i + 1 < len(palavras) else None
        novo.append({"t": p["t"] - corte, "d": p["d"], "w": p["w"]})
        if prox is not None and prox - fim_p > PAUSA_MAX:
            trechos.append((ini, fim_p + PAUSA_MAX / 2))
            ini = prox - PAUSA_MAX / 2
            corte += (prox - fim_p) - PAUSA_MAX
    trechos.append((ini, None))
    filtro = "".join(f"[0:a]atrim=start={a:.3f}{f':end={b:.3f}' if b is not None else ''},asetpts=PTS-STARTPTS[s{k}];"
                     for k, (a, b) in enumerate(trechos))
    filtro += "".join(f"[s{k}]" for k in range(len(trechos))) + f"concat=n={len(trechos)}:v=0:a=1[o]"
    rodar(["ffmpeg", "-y", "-v", "error", "-i", base + "-bruto.mp3", "-filter_complex", filtro, "-map", "[o]",
           "-c:a", "libmp3lame", "-q:a", "2", base + ".mp3"])
    os.remove(base + "-bruto.mp3")
    return novo


# ---------------------------------------------------------------- legenda
def ts(s):
    h, r = divmod(max(0, s), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def legenda_ass(palavras, texto, gancho, fim, destino, off=0.0, intro=None):
    """Grupos de até 3 palavras no meio da tela (quebra na pontuação do texto); a palavra falada fica amarela.
    off = atraso da narração; intro = duração da abertura com flashes (o gancho pulsa nela)."""
    intro = off if intro is None else intro
    for p in palavras:
        p["t"] += off
    tokens = texto.split()
    if len(tokens) == len(palavras):
        for p, tk in zip(palavras, tokens):
            if tk[-1] in ".?!,:;":
                p["quebra"] = True
    for i, p in enumerate(palavras[:-1]):
        if palavras[i + 1]["t"] - (p["t"] + p["d"]) > 0.3:
            p["quebra"] = True
    grupos, atual = [], []
    for p in palavras:
        atual.append(p)
        if len(atual) == 3 or p.get("quebra") or p is palavras[-1]:
            grupos.append(atual)
            atual = []
    esc = lambda s: s.replace("{", "(").replace("}", ")").upper()
    linhas = []
    faixas = LAYOUT == "faixas"
    if gancho and faixas:
        # título FIXO o vídeo todo na faixa de cima; *palavra* fica amarela; pulsa a cada flash
        tit = re.sub(r"\*(.+?)\*", lambda m: "{\\c&H00D6FF&}" + m.group(1) + "{\\c&HFFFFFF&}", esc(gancho))
        bate = "".join(f"\\t({k * 200},{k * 200 + 60},\\fscx112\\fscy112)\\t({k * 200 + 60},{k * 200 + 160},\\fscx100\\fscy100)"
                       for k in range(int(intro / 0.2)))
        linhas.append(f"Dialogue: 1,{ts(0)},{ts(fim)},Titolo,,0,0,0,,{{\\an5\\pos(540,{MEIO_Y // 2 + 10}){bate}}}{tit}")
        cta = max(6.0, fim * 0.45)          # botão "SEGUI" no meio do vídeo
        linhas.append(f"Dialogue: 2,{ts(cta)},{ts(cta + 1.4)},Cta,,0,0,0,,{{\\an5\\pos(540,{MEIO_Y + MEIO_H // 2})\\fad(80,150)"
                      f"\\fscx60\\fscy60\\t(0,140,\\fscx112\\fscy112)\\t(140,260,\\fscx100\\fscy100)}}  + SEGUI  ")
    elif gancho and LAYOUT != "tela_cheia":     # na tela cheia não tem título: o gancho é falado + cena forte
        # entra GRANDE já no 1º flash e "bate" a cada clique, depois assenta e fica até 2 s depois da voz começar
        bate = "".join(f"\\t({k * 200},{k * 200 + 60},\\fscx118\\fscy118)\\t({k * 200 + 60},{k * 200 + 160},\\fscx104\\fscy104)"
                       for k in range(int(intro / 0.2)))
        linhas.append(f"Dialogue: 1,{ts(0)},{ts(intro + 2.2)},Gancho,,0,0,0,,{{\\an5\\pos(540,330)\\fad(0,250)"
                      f"\\fscx135\\fscy135{bate}\\t({int(intro * 1000)},{int(intro * 1000) + 200},\\fscx100\\fscy100)}}"
                      + re.sub(r"\*(.+?)\*", lambda m: "{\\c&H00D6FF&}" + m.group(1) + "{\\c&HFFFFFF&}", esc(gancho)))
    for gi, g in enumerate(grupos):
        for i, p in enumerate(g):
            prox = g[i + 1]["t"] if i + 1 < len(g) else (grupos[gi + 1][0]["t"] if gi + 1 < len(grupos) else fim)
            txt = " ".join(("{\\c&H00E5FF&}" + esc(q["w"]) + "{\\c&HFFFFFF&}") if q is p else esc(q["w"]) for q in g)
            pop = "\\t(0,90,\\fscx110\\fscy110)\\t(90,160,\\fscx100\\fscy100)" if i == 0 else ""
            ly = MEIO_Y + MEIO_H + (1920 - MEIO_Y - MEIO_H) // 2 if faixas else 960
            estilo = "LegFaixa" if faixas else "Legenda"
            linhas.append(f"Dialogue: 0,{ts(p['t'])},{ts(prox)},{estilo},,0,0,0,,{{\\an5\\pos(540,{ly}){pop}}}{txt}")
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Legenda,{FONTE},138,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,10,4,5,50,50,0,1
Style: LegFaixa,{FONTE},128,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,6,0,5,50,50,0,1
Style: Titolo,{FONTE},126,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,6,0,5,60,60,0,1
Style: Cta,{FONTE},96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00141414,0,0,0,0,100,100,4,0,3,22,0,5,50,50,0,1
Style: Gancho,{FONTE},124,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,10,0,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(destino, "w", encoding="utf-8-sig").write(cab + "\n".join(linhas) + "\n")


# ---------------------------------------------------------------- cenas
def achar_inicio(palavras, frase, depois):
    alvo = [norm(w) for w in frase.split() if norm(w)][:4]
    ws = [norm(p["w"]) for p in palavras]
    for i in range(depois, len(ws)):
        if ws[i:i + len(alvo)] == alvo:
            return i
    for i in range(depois, len(ws)):          # aceita só as 2 primeiras palavras
        if ws[i:i + 2] == alvo[:2]:
            return i
    return None


def baixar(url, destino):
    if os.path.exists(destino):
        return
    for tentativa in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "levelz-bot"})
            with urllib.request.urlopen(req, timeout=120) as r, open(destino + ".part", "wb") as f:
                f.write(r.read())
            os.replace(destino + ".part", destino)
            return
        except Exception as e:
            if tentativa == 2:
                raise RuntimeError(f"cena não baixou: {url} ({e})")


def plano_de_cenas(s, palavras, fim, banco):
    """Lista de (cena_id, duração). Cena mais longa que 3,4 s continua na cena seguinte do banco."""
    por_id = {c["id"]: c for c in banco}
    marcas, depois = [], 0
    for k, c in enumerate(s.get("cenas", [])):
        if c.get("cena") not in por_id:
            print(f"   cena desconhecida {c.get('cena')}: pulei")
            continue
        i = 0 if not marcas else achar_inicio(palavras, c.get("de", ""), depois)
        if i is None:
            print(f"   não achei \"{c.get('de')}\" na narração: pulei essa cena")
            continue
        t = 0.0 if not marcas else palavras[i]["t"]
        if marcas and t - marcas[-1][1] < 0.6:      # cena curta demais: troca a anterior
            marcas[-1] = (c["cena"], marcas[-1][1])
            continue
        marcas.append((c["cena"], t))
        depois = i + 1
    if not marcas:
        raise RuntimeError("nenhuma cena válida no roteiro")
    plano = []
    for k, (cid, t) in enumerate(marcas):
        d = (marcas[k + 1][1] if k + 1 < len(marcas) else fim) - t
        atual = cid
        while d > 0.05:
            pedaço = min(d, CENA_DUR)
            plano.append((atual, pedaço))
            d -= pedaço
            c = por_id[atual]
            prox = f"{c['sessao']}-{c['n'] + 1:03d}"
            atual = prox if prox in por_id else atual
    return plano


# ---------------------------------------------------------------- montagem
def gerar_short(s, pasta, banco):
    base = os.path.join(pasta, f"_{s['id']}-voz")
    palavras = narrar(s["texto"], base)
    voz_dur = duracao(base + ".mp3")
    fim = voz_dur + 0.5
    plano = plano_de_cenas(s, palavras, fim, banco)
    off = FLASH_N * FLASH_DUR if FLASH_N else 0.0          # abertura com flashes POR CIMA da narração (voz já no 0 s)
    ass = os.path.join(pasta, f"_{s['id']}.ass")
    legenda_ass([dict(p) for p in palavras], s["texto"], s.get("gancho", ""), fim, ass, 0.0, off)
    pasta_cenas = os.path.join(BASE, "saida", "_cenas")
    os.makedirs(pasta_cenas, exist_ok=True)
    por_id = {c["id"]: c for c in banco}
    # abertura: FLASH_N cortes de FLASH_DUR s de cenas diferentes do próprio short, com flash branco e zoom
    distintas = list(dict.fromkeys(cid for cid, _ in plano))
    intro = [(distintas[(k * 2) % len(distintas)], FLASH_DUR) for k in range(FLASH_N)] if FLASH_N else []
    abre = []
    if LAYOUT == "tela_cheia" and USAR_ABERTURA:
        ab = escolher_abertura(por_id, ABERTURAS_DO_LOTE)
        if ab:
            abre = [(ab, ABERTURA_DUR)]
    resto = off + sum(d for _, d in abre)                  # o começo das cenas normais vira os flashes / a abertura
    while resto > 0.01 and plano:
        cid, d = plano[0]
        if d - resto > 0.3:
            plano[0] = (cid, d - resto)
            resto = 0
        else:
            plano.pop(0)
            resto -= d
    off_voz = 0.0
    entradas, partes = [], []
    for i, (cid, d) in enumerate(intro + abre + plano):
        arq = os.path.join(pasta_cenas, cid + ".mp4")
        baixar(por_id[cid]["url"], arq)
        flash = i < len(intro)
        forte = len(intro) <= i < len(intro) + len(abre)   # cena de abertura: som do jogo alto e um "soco" de zoom
        entradas += (["-ss", "1.2"] if flash else ["-ss", "0.3"] if forte else []) + ["-t", f"{d:.3f}", "-i", arq]
        efeito = ",scale=1250:2222,crop=1080:1920,setsar=1,fade=t=in:st=0:d=0.07:color=white" if flash else ""
        b = BARRA.get(cid, 0) if LAYOUT == "tela_cheia" else 0
        if b:                        # tira a faixa preta do topo (cutscene) e amplia sem distorcer
            efeito = f",crop=1080:ih-{b}:0:{b},scale=-2:1920,crop=1080:1920,setsar=1" + efeito
        if forte:
            efeito += ",scale=w='1080*(1+0.12*max(0,1-t/0.35))':h='1920*(1+0.12*max(0,1-t/0.35))':eval=frame,crop=1080:1920,setsar=1"
        if LAYOUT == "faixas":       # a cena vira a faixa do meio, com fundo preto em cima e embaixo
            efeito += f",crop=1080:{MEIO_H}:0:(ih-{MEIO_H})/2,pad=1080:1920:0:{MEIO_Y}:color=0x0A0A0C,setsar=1"
        partes.append(f"[{i}:v]scale=1080:1920,setsar=1,fps=30{efeito},trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];"
                      f"[{i}:a]aresample=48000,apad,atrim=duration={d:.3f},asetpts=PTS-STARTPTS,volume={0 if flash or LAYOUT == 'tela_cheia' else 0.55 if forte else 0.10}[a{i}];")   # TikTok: sem som do jogo
    n = len(intro) + len(abre) + len(plano)
    entradas += ["-i", base + ".mp3"]
    filtro = "".join(partes) + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac];"
    filtro += f"[vc]subtitles='{os.path.basename(ass)}':fontsdir='../../modelo/fonts'[vf];"   # cwd = saida/dia-XX
    if LAYOUT == "tela_cheia":       # TikTok (08/12): logo do GTA 6 em cima da legenda durante o gancho, some aos poucos
        filtro = filtro[:-5] + "[vs];"
    filtro += f"[{n}:a]volume={1.25 if LAYOUT == 'tela_cheia' else 1.6},adelay={int(off_voz * 1000)}:all=1,apad[vz];"
    # efeitos sonoros: clique de câmera em cada flash, impacto quando a voz entra, whoosh em cada troca de cena
    sons = []
    for k in range(len(intro)):
        sons.append(("flash" if k == len(intro) - 1 else "scatto", k * FLASH_DUR, 0.7))   # um pouco mais baixo: a voz já fala
    if intro:
        sons.append(("boom", off, 0.6))
    if LAYOUT == "faixas" and s.get("gancho"):
        sons.append(("scatto", max(6.0, fim * 0.45), 0.6))      # clique junto do botão "SEGUI"
    t = off + sum(d for _, d in abre)
    for cid, d in plano[:-1]:
        t += d
        if LAYOUT != "tela_cheia":        # TikTok (08/12): Murilo não quer som nas trocas de cena
            sons.append(("whoosh", t - 0.15, 0.35))
    k0 = n + 1
    for j, (nome, quando, vol) in enumerate(sons):
        entradas += ["-i", os.path.join(BASE, "assets", "sfx", nome + ".wav")]
        filtro += f"[{k0 + j}:a]aresample=48000,volume={vol},adelay={int(max(0, quando) * 1000)}:all=1[s{j}];"
    if LAYOUT == "tela_cheia":
        entradas += ["-loop", "1", "-t", f"{LOGO_ATE + LOGO_FADE + 0.2:.2f}", "-i", os.path.join(BASE, "modelo", "logo-gta6.png")]
        filtro += (f"[{k0 + len(sons)}:v]scale={LOGO_W}:-1,format=rgba,fade=t=out:st={LOGO_ATE}:d={LOGO_FADE}:alpha=1[lg];"
                   f"[vs][lg]overlay=(W-w)/2:{LOGO_Y}-h:eof_action=pass[vf];")
    mix = "[ac][vz]" + "".join(f"[s{j}]" for j in range(len(sons)))
    extra = 0
    if LAYOUT == "tela_cheia" and MUSICAS:   # TikTok (08/12): música livre (YouTube Audio Library) no fundo, no lugar do som do jogo
        k = sum(map(ord, os.path.basename(pasta) + s["id"]))
        entradas += ["-ss", str(20 + k % 90), "-i", MUSICAS[k % len(MUSICAS)]]
        total = sum(d for _, d in intro + abre + plano)
        filtro += (f"[{k0 + len(sons) + 1}:a]aresample=48000,volume={MUSICA_VOL},afade=t=in:d=0.3,"
                   f"afade=t=out:st={max(0, total - 1.2):.2f}:d=1.2[mu];")
        mix += "[mu]"
        extra = 1
    filtro += f"{mix}amix=inputs={2 + len(sons) + extra}:duration=first:normalize=0" + (",alimiter=limit=0.8:level=false" if LAYOUT == "tela_cheia" else "") + "[af]"
    saida = os.path.join(pasta, f"{s['id']}.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + entradas + ["-filter_complex", filtro, "-map", "[vf]", "-map", "[af]",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "3500k", "-bufsize", "7M",   # < 10 MB (TikTok)
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida],
                       cwd=pasta, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        open(os.path.join(pasta, "_erro.txt"), "w", encoding="utf-8").write(filtro + "\n\n" + r.stderr)
        raise RuntimeError(r.stderr[-600:])
    for a in (base + ".mp3", ass):
        os.remove(a)
    return saida, [cid for cid, _ in plano], duracao(saida)


def main(dia):
    rot = json.load(open(os.path.join(BASE, "roteiros", f"{dia}.json"), encoding="utf-8"))
    shorts = [s for s in rot.get("shorts", []) if s.get("curiosita")]
    if not shorts:
        print(f"{dia}: sem shorts de curiosidade")
        return
    banco_doc = json.load(open(BANCO, encoding="utf-8"))
    banco = banco_doc["itens"]
    pasta = os.path.join(BASE, "saida", dia)
    os.makedirs(pasta, exist_ok=True)
    usadas = {}
    for s in shorts:
        mp4 = os.path.join(pasta, f"{s['id']}.mp4")
        if os.path.exists(mp4):
            print(f" {s['id']} já existe")
            continue
        print(f" {s['id']} {s.get('hora', '')} {s.get('gancho', '')[:50]}")
        try:
            _, cenas, dur = gerar_short(s, pasta, banco)
            for c in cenas:
                usadas.setdefault(c, set()).add(dia)
            print(f"    ok: {dur:.1f} s, {len(cenas)} cenas")
        except Exception as e:
            print(f"    ERRO: {e}")
    for c in banco:
        if c["id"] in usadas:
            c["usos"] = sorted(set(c.get("usos", [])) | usadas[c["id"]])
    json.dump(banco_doc, open(BANCO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    else:
        main(sys.argv[1])

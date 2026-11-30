"""Efeitos sonoros PRÓPRIOS (gerados por código, sem licença de terceiros) para os shorts de curiosità.

  python sfx.py   -> assets/sfx/{scatto,flash,whoosh,boom}.wav

scatto = clique de câmera fotográfica (obturador: dois cliques secos)
flash  = clique + "pfff" agudo de flash
whoosh = passagem de vento (troca de cena)
boom   = impacto grave (entrada da narração depois dos flashes)
"""
import math
import os
import random
import struct
import wave

BASE = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(BASE, "assets", "sfx")
SR = 48000


def salvar(nome, amostras):
    os.makedirs(PASTA, exist_ok=True)
    pico = max(1e-9, max(abs(a) for a in amostras))
    with wave.open(os.path.join(PASTA, nome + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(a / pico * 0.9 * 32767)) for a in amostras))


def ruido(n, rnd):
    return [rnd.uniform(-1, 1) for _ in range(n)]


def passa_alta(x, a=0.85):
    y, ant_x, ant_y = [], 0.0, 0.0
    for v in x:
        ant_y = a * (ant_y + v - ant_x)
        ant_x = v
        y.append(ant_y)
    return y


def passa_baixa(x, a):
    y, ant = [], 0.0
    for v in x:
        ant += a * (v - ant)
        y.append(ant)
    return y


def clique(rnd, dur=0.012, decai=900):
    n = int(SR * dur)
    r = passa_alta(ruido(n, rnd), 0.7)
    return [v * math.exp(-decai * i / SR) for i, v in enumerate(r)]


def scatto(rnd):
    out = [0.0] * int(SR * 0.16)
    for t0, amp in ((0.0, 1.0), (0.055, 0.75)):          # abre e fecha o obturador
        c = clique(rnd)
        k = int(SR * t0)
        for i, v in enumerate(c):
            out[k + i] += v * amp
    corpo = passa_baixa(ruido(int(SR * 0.05), rnd), 0.08)   # "corpo" mecânico grave
    for i, v in enumerate(corpo):
        out[i] += v * 0.6 * math.exp(-60 * i / SR)
    return out


def flash(rnd):
    base = scatto(rnd)
    n = int(SR * 0.35)
    chiado = passa_alta(ruido(n, rnd), 0.95)
    out = base + [0.0] * (n - len(base) if n > len(base) else 0)
    for i in range(n):
        env = (i / (SR * 0.02)) if i < SR * 0.02 else math.exp(-9 * (i / SR - 0.02))
        out[i] += chiado[i] * 0.35 * env
    return out


def whoosh(rnd):
    n = int(SR * 0.38)
    x = ruido(n, rnd)
    out, ant = [], 0.0
    for i, v in enumerate(x):
        p = i / n
        a = 0.02 + 0.25 * math.sin(math.pi * p) ** 2           # filtro abre e fecha (varredura)
        ant += a * (v - ant)
        out.append(ant * math.sin(math.pi * p) ** 1.5)
    return out


def boom(rnd):
    n = int(SR * 0.7)
    out = []
    for i in range(n):
        t = i / SR
        f = 70 * math.exp(-3 * t) + 38                          # queda de pitch = impacto
        out.append(math.sin(2 * math.pi * f * t) * math.exp(-5.5 * t))
    c = clique(rnd, 0.02, 300)
    for i, v in enumerate(c):
        out[i] += v * 0.5
    return out


if __name__ == "__main__":
    rnd = random.Random(7)
    for nome, fn in (("scatto", scatto), ("flash", flash), ("whoosh", whoosh), ("boom", boom)):
        salvar(nome, fn(rnd))
        print("ok", nome)

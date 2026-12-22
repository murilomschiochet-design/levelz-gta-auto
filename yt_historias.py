"""Sobe e AGENDA as "storie narrate" (historias/historias.json) no @levelz_it pela mesma chave do subir.py.
Não sobe duas vezes: o que foi enviado fica em historias/enviados.json. Horário passado = pula (avisa)."""
import datetime as dt
import json
import os
import sys

import subir

BASE = os.path.dirname(os.path.abspath(__file__))
LISTA = os.path.join(BASE, "historias", "historias.json")
REG = os.path.join(BASE, "historias", "enviados.json")


def main():
    itens = json.load(open(LISTA, encoding="utf-8"))
    reg = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}
    yt = subir.youtube()
    nomes = [c["snippet"]["title"] for c in yt.channels().list(part="snippet", mine=True).execute().get("items", [])]
    if not any(subir.CANAL_ESPERADO in n.lower() for n in nomes):
        raise SystemExit(f"Canal autorizado errado: {nomes}. Não subi nada.")
    agora = dt.datetime.now(subir.FUSO)
    erro = False
    for it in itens:
        if it["id"] in reg:
            print(f"{it['id']}: já enviado ({reg[it['id']]['url']})")
            continue
        quando = dt.datetime.strptime(it["quando"], "%Y-%m-%d %H:%M").replace(tzinfo=subir.FUSO)
        if quando < agora + dt.timedelta(minutes=20):
            print(f"{it['id']}: horário {it['quando']} já passou ou está muito perto, pulei")
            continue
        try:
            vid, st = subir.enviar(yt, os.path.join(BASE, it["arquivo"]), it["titulo"], it["descricao"], it["tags"], quando)
        except Exception as e:          # cota do dia acabou, etc.: para e tenta de novo na próxima rodada
            print(f"{it['id']}: ERRO {e}")
            erro = True
            break
        reg[it["id"]] = {"url": f"https://youtu.be/{vid}", "quando": it["quando"], "publishAt": st.get("publishAt")}
        json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{it['id']}: enviado https://youtu.be/{vid}  agendado {it['quando']}")
    sys.exit(1 if erro else 0)


if __name__ == "__main__":
    main()

# Rotina diária do Claude — @LevelzIT (GTA 6, em italiano) — 09:20, horário de Roma

**DESDE 27/12/2026: 4 SHORTS DE CURIOSIDADE POR DIA, SÓ NO YOUTUBE (12:00, 15:00, 18:00, 21:00), com o que os jogadores estão contando no REDDIT** (pedido do Murilo: menos quantidade, mais qualidade; sem vídeo longo, sem cards, sem cortes de gameplay da fila).
Cada short: cenas da NOSSA gameplay trocando a cada 2–3 s + narração em italiano (voz de IA, rápida) contando **uma curiosidade, segredo, truque, "come fare" ou descoberta do GTA 6 que está rodando nas últimas 24–48 h** + legenda grande no meio da tela. 15–22 s.
Você escreve os textos e escolhe as cenas; depois do push, o GitHub Actions (`curiosita.py`) gera os vídeos e agenda tudo.

## Regras de conteúdo (as mais importantes)
- **Nunca invente nada.** Cada short precisa de uma fonte real que você abriu hoje (veículo grande: IGN, GameSpot, Eurogamer, Kotaku, VGC, PC Gamer, GamesRadar, Insider Gaming, Multiplayer.it, Everyeye.it, Spaziogames, IGN Italia, Fanpage, Tom's Hardware Italia, ou Rockstar/Take-Two).
- **REDDIT É A FONTE PRINCIPAL: pelo menos 3 dos 4 shorts do dia são descobertas, truques ou histórias contadas por jogadores no Reddit** (r/GTA6, r/GrandTheftAutoVI etc.). Normalmente o Reddit não abre para a rotina: então ache o tópico pelas matérias que o citam (WebSearch "GTA 6 Reddit user", "redditor GTA 6", "GTA 6 Reddit players discovered"; Game Rant, Notebookcheck, GAMINGbible, Kotaku, Dexerto) e abra a matéria. Nunca use só o resumo da busca nem tente contornar o bloqueio. Fale "un giocatore su Reddit racconta…" / "sta girando su Reddit" só quando a matéria disser mesmo que veio do Reddit; se foi relato de uma pessoa, não apresente como fato certo. Rumor: no máximo 1 por dia, nunca no primeiro horário, sempre "si dice che…".
- **Proibido:** leaks de material roubado (2022, builds), **spoilers da história** (final, mortes, reviravoltas, missões avançadas — começo do jogo e mundo aberto pode), datas/preços não oficiais como certos.
- **Não repita** assunto/ângulo de `temas-usados.md`.
- **Mix do dia** (4 shorts): 1 ou 2 `Segreto`, 1 ou 2 `Trucco`, 1 `Scoperta` (o que mais rodou no Reddit nos últimos dias). O primeiro horário = o assunto mais forte/viral do dia.
- **Onde pesquisar:** WebSearch "GTA 6 secret", "GTA 6 easter egg", "GTA 6 players discovered", "GTA 6 tips", "GTA 6 trick", "GTA 6 segreti", "GTA 6 trucchi", "GTA 6 come fare", notícias das últimas 48 h. Abra as páginas e confirme.

- **TEMA QUE MAIS FUNCIONA (análise de 01/12, todas as nossas páginas):** CRIME + PERIGO + como fazer sem ser pego. Os campeões: fugir da cadeia de Capri (36.031 views no TikTok, 17x a média), o erro de roubar banco cedo demais (7.284 no YouTube), roubar loja sem alarme (4.592). Easter egg solto, rádio, animais e curiosidade sem risco ficam entre 600 e 2.000. **Pelo menos 2 dos 4 shorts do dia devem ser de crime/polícia/fuga/roubo/dinheiro ilegal/prisão/perseguição** (rapine, banche, bancomat, carcere, evasione, polizia, stelle, inseguimenti, furto d'auto, armi, ricettatori), sempre como "come fare" ou "l'errore da non fare". Os outros 2 podem ser mistério forte ou história absurda (segreto, horror, finale). Se faltar tema novo de crime nas fontes, aprofunde um tema de crime já dado com um ângulo novo (outro erro, outro truque), sem repetir o mesmo fato.

## Passo 1 — já tem roteiro pra hoje?
Rode e obedeça (o número do `dia-NN` NÃO é a data):
`python -c "import json,glob,os,re,datetime,zoneinfo;h=str(datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Rome')).date());fs=glob.glob('roteiros/dia-*.json')+glob.glob('roteiros/_antigos/dia-*.json');ja=[f for f in fs if json.load(open(f,encoding='utf-8')).get('data')==h];n=max([int(re.search(r'dia-(\d+)',f).group(1)) for f in fs] or [0])+1;print('HOJE',h,'JA_EXISTE',bool(ja),ja,'PROXIMO','dia-%02d'%n)"`
- `JA_EXISTE True` → **pare** e escreva no relatório "já existe roteiro para hoje".
- `JA_EXISTE False` → siga; o arquivo de hoje é o `PROXIMO`.

## Passo 2 — pesquisar (regras acima) e ler `temas-usados.md`

## Passo 3 — escrever os textos (em italiano)
Quantidade e horários: `config.json` → `curiosita_por_dia` e `horas_curiosita`.
- `texto`: **50 a 70 palavras** (a voz é rápida: dá 16–22 s). A 1ª frase é o gancho FALADO e precisa prender em 1 segundo (a voz começa junto com os flashes). **Dados do canal (30/11): os ganchos que mais deram views são de ALERTA/ERRO** ("Attenzione: non rapinare le banche troppo presto!" = 4.480 views; "come rapinare senza allarme" = 2.605) **e de MISTÉRIO** ("Nessuno ha capito…", "Nessuno ti dice che…"). Curiosidade solta ("Lo sapevi che…") rende menos (800–1.900). Então prefira: "Attenzione: …", "L'errore che fanno tutti…", "Non fare MAI …", "Nessuno ha capito …", "Fermati: …". Frases curtas, linguagem falada. **CTA (desde 08/12): siga `roteiros/CTA-TIKTOK.md`** — NÃO termine todo vídeo com pergunta; no dia de 4 shorts use 1 pergunta específica do tema, 1 seguir ou like NO MEIO (antes do último fato, que tem que ser o melhor), 1 salvar ou mandar pro amigo, 1 sem CTA; nunca dois seguidos iguais; nunca a genérica "Tu lo sapevi?". Sem emojis, sem siglas difíceis, números que a voz lê bem.
- **Estilo do vídeo desde 08/12 (YouTube, Instagram e TikTok iguais, `curiosita_layout: tela_cheia`):** gameplay 9:16 na tela toda, legenda no meio, logo do GTA 6 no gancho que some aos poucos, sem som do jogo, música livre baixinha no fundo, sem flashes, sem whoosh, sem título em cima. Por isso a 1ª FRASE falada é o gancho de verdade e a **1ª cena tem que ser forte E ligada ao assunto**.
- `gancho`: não aparece mais no vídeo (só no log), mas continue preenchendo: MAIÚSCULAS, 22 a 42 caracteres (cabe em 2 linhas), e marque **1 palavra-chave entre asteriscos** para ficar amarela: "L'ERRORE DA NON FARE CON LE *BANCHE*", "NESSUNO HA CAPITO IL *VERO FINALE* DI GTA 6", "IL TRUCCO DEL *BANCOMAT* DA 20.000$". Mesmo tom do gancho falado (alerta ou mistério).
- `titulo_yt`: mesmo espírito do gancho, de preferência alerta ou mistério ("GTA 6: l'errore da NON fare con le banche 🏦 #Shorts").
- Spoiler de história (finais, morte de personagem): pode, mas o gancho falado começa com "Attenzione spoiler:" e a descrição também avisa.
- `titulo_yt`: até 90 caracteres, termina com `#Shorts`. `descricao`: 1–2 frases + "Fonte: <veículo>." `hashtags`: 5–6, sempre `#gta6` e `#gta6italia`.
- `legenda` (TikTok/Instagram): 1 frase curta com pergunta + 5–6 hashtags (ex.: "Lo sapevi? 😱 #gta6 #gta6italia #gaming #videogiochi #gtavi").
- `tag`: `Segreto`, `Trucco`, `Scoperta`, `Curiosità`, `Record` ou `Rumor`. `fonte`: url.

- **Conferência antes de salvar:** releia cada texto ao lado da matéria aberta: lugar, número, nome e quem descobriu têm que estar na matéria. Tema em `temas-usados.md` (inclusive os marcados TikTok) não volta.

## Passo 4 — escolher as cenas (o mais importante pro vídeo ficar bom)
As cenas são trechos de 3,5 s da NOSSA gameplay, já verticais. Lista: `gameplay/cenas.json` (id = `<sessao>-<NNN>`); folhas de contato em `gameplay/cenas/folhas/<sessao>-K.jpg` (miniaturas com o número NNN em amarelo).
1. Veja quantas vezes cada cena já foi usada: `python -c "import json,collections;b=json.load(open('gameplay/cenas.json',encoding='utf-8'))['itens'];c=collections.Counter((x['sessao'],len(x.get('usos',[]))) for x in b);print(len(b),'cenas');[print(k,v) for k,v in sorted(c.items())]"`
2. **Abra as folhas com a ferramenta Read** (são imagens; você enxerga) — comece pelas sessões mais novas e menos usadas.
3. Para cada short, divida o `texto` em pedaços de **5 a 9 palavras** (7 a 10 cenas por short) e escolha pra cada pedaço a cena que **mais combina com o que está sendo falado** (carro → cena de carro; dinheiro/loja → loja; segredo/lugar → paisagem/lugar; perigo/attenzione → tiroteio/fuga; menu/mapa/telefono → tela de mapa/menu; prima persona/telecamera → close). Se nada combinar, use AÇÃO (tiroteio, perseguição, explosão, helicóptero, barco). **A 1ª cena tem que ser a mais impactante.**
4. Não repita cena no mesmo dia; prefira cenas com 0 usos; evite cena escura/tela preta/loading.
5. `cenas`: lista em ordem, `{"de": "<as 2 a 4 PRIMEIRAS palavras exatas do pedaço, como estão no texto>", "cena": "<id>"}`. A 1ª entra no começo (`de` = início do texto).

## Passo 5 — `roteiros/dia-NN.json`
```json
{
 "dia": 14,
 "data": "AAAA-MM-DD",
 "formato": "curiosita",
 "shorts": [
  {
   "id": "c1",
   "hora": "12:00",
   "curiosita": true,
   "tag": "Trucco",
   "titulo": "Prima persona segreta",
   "gancho": "TRUCCO SEGRETO: PRIMA PERSONA",
   "texto": "Lo sapevi? In GTA 6 puoi giocare in prima persona, anche se il menu non te lo dice. I giocatori hanno scoperto un trucco: apri il telefono e chiudilo subito, e la telecamera resta bloccata in prima persona. Funziona su PS5 e su Xbox. Ma attenzione: fai prima un salvataggio manuale, perché per tornare in terza persona potresti dover ricaricare. Tu lo proverai?",
   "cenas": [
    {"de": "Lo sapevi", "cena": "20261123-000618-091"},
    {"de": "anche se il menu", "cena": "20261123-000618-152"},
    {"de": "I giocatori hanno scoperto", "cena": "20261123-000618-045"}
   ],
   "titulo_yt": "GTA 6: il trucco segreto per la PRIMA PERSONA 😱 #Shorts",
   "descricao": "Come attivare la prima persona in GTA 6 con il telefono. Fonte: Yahoo Tech.",
   "hashtags": ["#gta6", "#gta6italia", "#gtavi", "#gaming", "#videogiochi"],
   "legenda": "Lo sapevi? 😱 Tu lo proverai? #gta6 #gta6italia #gaming #videogiochi #gtavi",
   "fonte": "https://..."
  }
 ]
}
```
(ids `c1`…`c4`, horários de `horas_curiosita` em ordem.)

## Passo 6 — validar (tem que dar "ok")
```bash
python -c "import json,sys,re;d=json.load(open('roteiros/dia-NN.json',encoding='utf-8'));b={x['id'] for x in json.load(open('gameplay/cenas.json',encoding='utf-8'))['itens']};vistas=set()
for s in d['shorts']:
  w=len(s['texto'].split());cs=[c['cena'] for c in s['cenas']];tx=re.sub(r'[^\w ]','',s['texto'].lower())
  assert s.get('curiosita') and 45<=w<=80,(s['id'],w,'palavras')
  assert 6<=len(cs)<=12,(s['id'],len(cs),'cenas');assert all(c in b for c in cs),(s['id'],'cena inexistente')
  assert not (set(cs)&vistas),(s['id'],'cena repetida no dia');vistas|=set(cs)
  assert all(re.sub(r'[^\w ]','',c['de'].lower()) in tx for c in s['cenas']),(s['id'],'\"de\" que nao esta no texto')
  print(s['id'],s['hora'],w,'palavras',len(cs),'cenas')
print('ok')"
```

## Passo 7 — registrar e publicar
- Uma linha por short em `temas-usados.md`: `AAAA-MM-DD | dia-NN | tag | assunto curto | fonte`.
- `git add roteiros/dia-NN.json temas-usados.md && git commit -m "roteiro dia-NN (curiosita)" && git push origin main` (se falhar: `git pull --rebase` e push de novo).

## Passo 8 — relatório (português, curto)
Dia, data, os 4 ganchos com tag e fonte, e o que você pulou por falta de fonte. Se `gameplay/cenas.json` tiver poucas cenas com 0 usos (menos de 60), primeira linha: "⚠️ cenas acabando: mande gameplay nova pro painel".

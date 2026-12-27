# -*- coding: utf-8 -*-
"""Lote 6 (28-30/12): 12 curiosità só-TikTok, 4 por dia. Gera tt-128, tt-129, tt-130."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {"A":"20261121-222939","B":"20261122-230202","C":"20261123-000618","D":"20261120-170353","E":"20261120-212326","G":"20261123-091830"}
H = ["12:00","15:00","18:00","21:00"]
GB = ("GAMINGbible","https://www.gamingbible.com/news/gta-6-hidden-secrets-easter-eggs-missed-discoveries-936296-20261223")
D = {
"tt-128": ("2026-12-28", [
 ("Scoperta","La polizia ignora le gang","🚔","#polizia",("GamesRadar","https://www.gamesradar.com/games/grand-theft-auto/gta-6-players-plead-with-rockstar-please-make-the-cops-do-their-job/"),
  "La polizia ignora le gang 🚔 È un bug o è voluto?",
  [("In GTA 6 la polizia vede solo te.","E064"),("Un giocatore ha pubblicato il video su Reddit:","C101"),("una gang spara a Jason in mezzo alla strada.","C109"),("Passa una volante, e non fa niente.","E065"),("In un altro video un passante spara a Lucia.","C111"),("Arrivano gli agenti, e inseguono lei.","E069"),("E nelle gare clandestine, con tante auto in corsa,","C194"),("la radio della polizia parla solo della tua.","C191"),("Molti sperano che sia un errore da correggere.","E073"),("Secondo te è un bug o è voluto?","E067")]),
 ("Segreto","Ruba la barca di Rudolph","🦌","#natale",("Vice","https://www.vice.com/en/article/gta-6-christmas-easter-eggs-locations/"),
  "Puoi RUBARE la barca di Rudolph 🦌",
  [("C'è una casa di Natale da derubare in GTA 6.","E145"),("È a Key Lento, in Sunset Drive,","E141"),("proprio dietro la banca Fleeca.","E134"),("Vacci di notte: è tutta illuminata.","B119"),("Sul tetto trovi Babbo Natale con le renne.","E143"),("Seguimi, perché adesso arriva il bello.","E130"),("In giardino c'è una barca a forma di Rudolph,","E131"),("attaccata a un furgone.","E121"),("Sali, guida fino al mare e mettila in acqua.","E132"),("È tua.","E020")]),
 ("Trucco","Bottino infinito a Port Gellhorn","💰","#soldi",("Notebookcheck","https://www.notebookcheck.net/GTA-6-Rockstar-patches-money-glitch-players-immediately-find-two-new-ones.1480578.0.html"),
  "Il bottino che RICOMPARE 💰 Salvalo prima della patch",
  [("Rockstar ha chiuso un trucco dei soldi,","B020"),("e i giocatori ne hanno trovato subito un altro.","B025"),("Vai a Port Gellhorn, vicino al Center of Praise and Purpose.","B030"),("Lì sono parcheggiati dei pickup.","B013"),("A volte, sul cassone, c'è una valigetta.","E135"),("Prendila, allontanati finché non la vedi più,","B001"),("e poi torna indietro: il bottino ricompare.","B010"),("Se non c'è niente, salva e ricarica la partita.","B022"),("Salva questo video, prima che arrivi la patch.","B031")]),
 ("Segreto","Il cappello di Cal","🧢","#segreti",("Game Rant","https://gamerant.com/gta-6-cal-hat-glasses-get-how/"),
  "Ha RUBATO il cappello di Cal 🧢",
  [("Puoi rubare il cappello al tuo amico Cal.","A125"),("È successo a un giocatore su Reddit,","A121"),("nella missione di pesca del primo capitolo.","A130"),("Una barca ha colpito Cal,","D061"),("e gli sono volati via cappello e occhiali.","D064"),("Lui li ha raccolti, e adesso li indossa Jason.","D076"),("Non succede sempre, ci vuole fortuna.","D074"),("Ma a quanto pare non si trovano da nessun'altra parte.","D075"),("E restano nel guardaroba anche nel secondo capitolo.","E053")]),
 ]),
"tt-129": ("2026-12-29", [
 ("Mistero","La voragine di Andrew","🕳️","#misteri",GB,
  "La terra ha INGHIOTTITO il suo campo 🕳️ Tu che fine pensi abbia fatto?",
  [("Un campo intero è sparito sottoterra in GTA 6.","G001"),("È il campo di Andrew, lungo la strada,","G004"),("a ovest di Emerald Springs.","G011"),("È convinto che la Terra sia vuota,","G018"),("e vuole dimostrarlo a tutti.","G019"),("Parlaci, poi vai via e aspetta qualche giorno di gioco.","G021"),("Quando torni, il campo non c'è più.","G036"),("Al suo posto c'è una voragine enorme.","G042"),("Secondo te aveva ragione lui?","G037")]),
 ("Mistero","Le scritte del Vault","🚪","#misteri",GB,
  "Le scritte nascoste nel locale The Vault 🚪",
  [("Non scendere queste scale senza guardare bene.","C010"),("Siamo al Vault, un locale nel centro di Vice City.","C012"),("Sulle scale c'è una scritta nascosta:","C018"),("questa è la fine di tutto.","C061"),("Seguimi, perché la seconda è peggio.","C020"),("Dice: non si può più tornare indietro.","C063"),("Il gioco non spiega che cosa significhi.","C070"),("Forse è solo un dettaglio.","C013"),("O forse Rockstar ci sta avvisando di qualcosa.","C059")]),
 ("Segreto","Il container dei manichini","🎭","#segreti",GB,
  "Il container più INQUIETANTE di Vice City 🎭",
  [("Non aprire questo container da solo.","B017"),("È arancione, ed è nascosto nel Decor District,","B009"),("dietro la fabbrica abbandonata Vice Noveltease.","B016"),("Dentro ci sono dei manichini con la maschera.","B019"),("Davanti a loro, un divano","B021"),("e un treppiede con la telecamera.","B014"),("Qualcuno stava filmando qualcosa, lì dentro.","B023"),("Il gioco non spiega chi, e nemmeno perché.","B024"),("Mandalo a un amico che ci entrerebbe di notte.","B015")]),
 ("Segreto","Gli occhiali dello yacht","🕶️","#segreti",GB,
  "È facilissimo PERDERE questi occhiali 🕶️",
  [("È facilissimo perdere questi occhiali in GTA 6.","D063"),("Li ha trovati un giocatore su Reddit,","D068"),("nella missione sullo yacht con Mattia.","D066"),("Quando sei a bordo con Lucia, non correre.","D073"),("Cerca una coppia, e interagisci con loro.","D067"),("Se lo fai, Lucia ottiene un paio di occhiali da sole.","D069"),("Il gioco non ti avvisa,","D071"),("e chi va dritto all'obiettivo non lo scopre.","D062")]),
 ]),
"tt-130": ("2026-12-30", [
 ("Mistero","La telefonata della torre","📞","#misteri",("KeenGamer","https://www.keengamer.com/articles/guides/gta-6-all-jurassic-park-cars-and-how-to-get-them/"),
  "Non aprire quella porta 📞 Tu avresti risposto?",
  [("Se provi ad aprire questa porta, qualcuno ti chiama.","B015"),("Vai alla torre telefonica di Manifest Canyon.","G028"),("Accanto c'è una porta chiusa: provaci più volte.","A211"),("Squilla il telefono, ed è uno sconosciuto.","G038"),("Rispondi, vai via e aspetta due giorni di gioco.","G039"),("Quando torni, la porta è aperta.","B018"),("Nel computer trovi il codice del garage di una certa Nancy.","A277"),("E dentro c'è la jeep di Jurassic Park.","G080"),("Tu avresti risposto?","G021")]),
 ("Segreto","Dolores protegge qualcosa","🐍","#animali",GB,
  "Il serpente di Jason nasconde qualcosa 🐍",
  [("Il serpente di Jason nasconde qualcosa.","E055"),("Si chiama Dolores,","E057"),("e vive nella prima casa di Jason, a Key Lento.","E054"),("Finisci il primo capitolo, e poi torna lì.","E058"),("Seguimi, perché quasi nessuno guarda in quel punto.","E053"),("Vai fuori, sotto la scala di legno.","E060"),("Dolores è lì, e sta facendo la guardia.","E138"),("Sotto di lei ci sono delle uova.","E136"),("Sta per diventare mamma.","E072")]),
 ("Segreto","L'auto di Jurassic Park","🦖","#auto",("KeenGamer","https://www.keengamer.com/articles/guides/gta-6-all-jurassic-park-cars-and-how-to-get-them/"),
  "L'auto di JURASSIC PARK è gratis 🦖",
  [("L'auto di Jurassic Park è in GTA 6, ed è gratis.","G044"),("Vai a Millport, nel nord di Leonida,","G055"),("e prendi la strada verso est.","G056"),("È parcheggiata davanti a una casa:","G047"),("verde, gialla e rossa, come nel film.","G051"),("Guarda la targa: c'è scritto Rawr, come un ruggito.","G049"),("Puoi rubarla già nel primo capitolo.","G059"),("Ma attento: se la registri al Pay and Spray,","G061"),("puoi perdere proprio quella targa.","G063")]),
 ("Trucco","I criminali si tradiscono da soli","📱","#trucchi",("FandomWire","https://fandomwire.com/most-overlooked-features-in-gta-6-ranked/"),
  "Ti dicono loro DOVE rubare 📱 Mandalo a chi è senza soldi",
  [("In GTA 6 i criminali ti dicono dove rubare.","B332"),("Apri Snapmatic sul telefono,","G015"),("e vai nella sezione Esplora.","B022"),("Cerca chi si vanta con soldi, droga o armi.","B334"),("Se il post ha la posizione, sei a posto.","E062"),("Apri le opzioni, e imposta la destinazione.","E141"),("Sulla mappa appare il loro nascondiglio.","B038"),("Elimina chi fa la guardia, e prendi tutto.","C100"),("Mandalo a chi è sempre senza soldi.","C097")]),
 ]),
}
ids = {c["id"] for c in json.load(open(os.path.join(R,"gameplay/cenas.json"),encoding="utf-8"))["itens"]}
temas = []
for dia,(data,l) in D.items():
    out = []
    for i,(tag,tit,emo,ht,(fn,fu),leg,ps) in enumerate(l):
        cs = []
        for f,s in ps:
            c = f"{S[s[0]]}-{s[1:]}"
            if c not in ids: print("SEM CENA", dia, i+1, s)
            cs.append({"de":" ".join(re.sub(r"[^\w\s'’]","",f).split()[:4]),"cena":c})
        t = " ".join(f for f,_ in ps); print(dia,i+1,len(t.split()))
        out.append({"id":f"c{i+1}","hora":H[i],"curiosita":True,"tag":tag,"titulo":tit,"gancho":tit.upper(),"texto":t,"cenas":cs,
          "titulo_yt":f"GTA 6: {tit} {emo} #Shorts","descricao":f"{ps[0][0]} Fonte: {fn}.",
          "hashtags":["#gta6","#gta6italia",ht,"#gaming","#videogiochi"],
          "legenda":f"{leg} #gta6 #gta6italia {ht} #gaming #videogiochi","fonte":fu})
        temas.append(f"{data} | {dia}/c{i+1} | {tag} | {tit} (TikTok) | {fn}")
    json.dump({"dia":dia,"data":data,"formato":"curiosita","shorts":out},open(os.path.join(R,"roteiros",dia+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(R,"..","temas_tt6.txt"),"w",encoding="utf-8").write("\n".join(temas)+"\n")

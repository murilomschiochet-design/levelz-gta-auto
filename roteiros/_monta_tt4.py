# -*- coding: utf-8 -*-
"""Lote 4 (09/12): roteiros tt-11..tt-15 (40 curiosità só-TikTok, estilo tela_cheia, CTAs variados de CTA-TIKTOK.md).
1ª cena = a de mais ação (gameplay/acao.json) ainda não usada; as outras = cenas livres alternando sessões.
Uso: python -X utf8 roteiros/_monta_tt4.py <cenas.json do origin>"""
import json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HORAS = ["11:00", "12:30", "14:00", "15:30", "17:00", "18:30", "20:00", "22:00"]
F = {
 "redbull": ("Red Bull", "https://www.redbull.com/int-en/gta-6-make-money-fast-single-player-guide"),
 "heist": ("Heist Playbook", "https://heistplaybook.com/guides/gta-6-beginner-mistakes/"),
 "thegamer": ("TheGamer", "https://www.thegamer.com/gta-6-six-star-wanted-level-escaped-player-method/"),
 "vcdb": ("Vice City DB", "https://vicecitydb.org/easter-eggs"),
 "scoop": ("GTA Scoop", "https://gtascoop.com/guides/gta-6-easter-eggs-and-secrets/"),
 "vct": ("Vice City Times", "https://vicecitytimes.com/news/gta-6-easter-eggs-found-so-far/"),
}
# (tag, titulo, emoji, hashtag, fonte, texto)
DIAS = {
"tt-11": [
("Trucco", "Sei stelle: il bunker", "🚨", "#polizia", "thegamer",
 "Attenzione: con sei stelle in GTA 6 sembra impossibile scappare. Ma un giocatore, Fear, ha trovato un posto. Nella contea di North Mariana c'è il bunker dei carri armati della IAA, il Black Site. Entra e resta dentro. Nel suo video le sei stelle spariscono piano piano. Non è confermato da Rockstar e una patch potrebbe toglierlo. Scrivi nei commenti quante stelle hai seminato al massimo."),
("Trucco", "L'auto che ti consegna alla polizia", "🚓", "#polizia", "scoop",
 "Non rubare mai questa macchina elettrica. In GTA 6 c'è la Coil, la parodia di Tesla. Sembra il furto perfetto: silenziosa e veloce. Prima di continuare: seguimi, ogni giorno un segreto nuovo di GTA 6. Appena sali, la Coil blocca le portiere, ti avvisa che la polizia sta arrivando e guida da sola fino alla stazione. Ti consegna lei."),
("Segreto", "I cecchini e l'UFO", "🛸", "#misteri", "scoop",
 "Nessuno ha capito cosa succede su questo parcheggio. Di notte, a Washington Beach, sull'ultimo piano del parcheggio vicino agli Aichi Condominiums, c'è un uomo al telefono. All'improvviso gli sparano, e nel cielo passa un UFO. Sui tetti intorno trovi cecchini morti e tre fucili unici da prendere. Chi li ha uccisi? Nessuno lo sa. Metti like se ci vai stanotte."),
("Trucco", "Non rubare vicino a Moses", "🚗", "#auto", "redbull",
 "L'errore che fanno tutti con Moses: rubare l'auto davanti al suo garage. Nel capitolo due Moses Watkins ti dà lo slim jim e compra le auto rubate. Ma se la rubi a meno di un isolato da lui, non la vuole. Allontanati di due o tre isolati, niente tracker, e portala senza un graffio: ti paga di più. Tu quante ne hai vendute?"),
("Trucco", "Randy paga 20.000$", "💰", "#auto", "redbull",
 "Fermati prima di vendere la tua supercar a Moses. Nel capitolo tre arriva Randy, e lui vuole solo auto vistose e di lusso. Per la macchina giusta paga fino a ventimila dollari, molto più di qualsiasi negozio da rapinare. Il trucco è tenere le auto più belle in garage fino al capitolo tre. Salvalo, ti servirà al capitolo tre."),
("Segreto", "Il fantasma della Route 628", "👻", "#misteri", "vcdb",
 "Non guidare di notte sulla Route 628. A est di Grayson alcuni giocatori raccontano la stessa cosa: una figura pallida compare dal nulla e ti piomba sul parabrezza. Non succede ogni volta, ed è per questo che fa ancora più paura. Nessuno sa chi sia né cosa voglia. Mandalo all'amico che guida sempre di notte in GTA 6."),
("Trucco", "L'auto in panne", "🧰", "#soldi", "redbull",
 "Il trucco che pochi conoscono sulle strade di Leonida. A volte trovi un'auto in panne con l'autista che chiede aiuto. Fermati e aiutalo. Secondo la guida di Red Bull, nel bagagliaio di alcune di queste auto c'è un carico di droga che vale più di mille dollari. Una buona azione che diventa un colpo. Tu aiuti gli sconosciuti o tiri dritto?"),
("Segreto", "Il segreto di Mandy", "🪓", "#misteri", "vcdb",
 "Nessuno ha capito chi è davvero Mandy. Nel lavoro dell'affitto per Brian devi sturarle il lavandino in Peach Palm Drive. Poi guarda nel bagagliaio della sua auto verde e nel giardino. Nastro adesivo, corde, una mannaia, candeggina e una buca appena scavata. Il gioco non spiega niente. Seguimi: domani ti mostro un altro segreto ancora più strano."),
],
"tt-12": [
("Trucco", "Il codice della cassaforte", "🏦", "#banche", "redbull",
 "Nessuno ti dice dove trovare il codice della cassaforte in banca. Nelle quattordici banche piccole di Leonida spesso è già lì. Guarda bene: può essere su un post-it attaccato alla scrivania, su uno schermo del computer, oppure ce l'ha una guardia addosso. Niente esplosivo, niente tempo perso, e il bottino resta intatto. Tu dove l'hai trovato la prima volta?"),
("Trucco", "Pete il pilota", "✈️", "#soldi", "redbull",
 "Il lavoro che paga più delle banche piccole. Nel capitolo tre incontri Pete, il pilota. Dal capitolo quattro ti offre voli per consegnare carichi illegali. Prima di continuare: seguimi, ogni giorno un trucco nuovo di GTA 6. Ogni consegna paga tra diecimila e ventimila dollari, e la fai tutta in aereo, lontano dalle stelle della polizia."),
("Segreto", "La torre della TV", "🪂", "#easteregg", "vcdb",
 "Fermati prima di salire su questa torre. A Bluegrass c'è un'enorme torre della televisione. Quando arrivi in cima, dopo una salita infinita, scopri che una ragazza è già lassù a filmarsi. Ti guarda e dice che sei inquietante. Ma sulla piattaforma c'è un paracadute: prendilo e buttati nel vuoto. Metti like se ti sei già lanciato."),
("Trucco", "Le guardie alle spalle", "🫣", "#rapine", "redbull",
 "L'errore che fanno tutti con le guardie: arrivare davanti. In GTA 6 le guardie di sicurezza si arrendono molto più facilmente se le sorprendi alle spalle. E prima di entrare nel retro, metti fuori gioco il personale, così nessuno chiama la polizia mentre svuoti la cassaforte. Meno chiamate, meno stelle. Tu come entri nei negozi?"),
("Segreto", "Il pitone del Pelican River", "🐍", "#misteri", "vcdb",
 "Attenzione se nuoti nel Pelican River. Nella contea di Mariana i giocatori hanno trovato un enorme pitone morto. Dentro c'è una ragazza, inghiottita a metà. Vicino c'è il suo telefono con l'ultimo video: sta registrando un vlog, poi qualcosa la afferra per una gamba e il video si interrompe. Mandalo all'amico che non ha paura di niente."),
("Trucco", "Soldi col Demolition Derby", "💥", "#soldi", "redbull",
 "Nessuno ti dice che puoi fare soldi distruggendo auto. All'Ambrosia Raceway c'è il Demolition Derby. Ogni vittoria paga tra tremilaottocento e seimilatrecento dollari. Il trucco: scegli la pista ovale, che paga circa il doppio di quella a otto. E quando tutti gli avversari sono distrutti, vinci in automatico. Salvalo, ti servirà quando sei senza soldi."),
("Segreto", "La stanza delle candele", "🕯️", "#misteri", "vcdb",
 "Nessuno ha capito chi c'è in quella stanza. Nella missione Day Release, giocando con Lucia, puoi aprire le porte del corridoio dell'hotel durante la festa. Una stanza è buia, piena di candele. In mezzo c'è un uomo tatuato e insanguinato, fermo, di spalle. Non si gira. Non succede niente. E il gioco non lo spiega mai. Secondo te chi è?"),
("Trucco", "Il magazzino Black Eagle", "🔫", "#armi", "scoop",
 "Il codice che ti dà due armi uniche. Secondo la guida di GTA Scoop, il magazzino Black Eagle ha una porta con il tastierino. Inserisci sette, otto, nove, nove, otto, sette. Dentro ti aspettano due armi uniche che non trovi in nessun negozio. Perfette per il prossimo colpo. Seguimi: ogni giorno un codice segreto di GTA 6."),
],
"tt-13": [
("Trucco", "L'orologio da 2 milioni", "⌚", "#rapine", "scoop",
 "Nessuno ti dice cosa c'è nella cassaforte di questo yacht. A Belpoint c'è uno yacht con una cassaforte. Secondo GTA Scoop il codice è sette, tre, uno, nove, nove, sette. Dentro c'è un orologio di lusso che vale due milioni di dollari. Uno dei bottini più grandi di tutta Leonida, senza sparare un colpo. Tu l'hai già aperta?"),
("Segreto", "Le voci nelle canne", "🌾", "#misteri", "vcdb",
 "Non entrare di notte nelle canne da zucchero di Belville. A nord della città, tra le canne alte, senti la voce di un bambino che ti chiama. La voce si sposta intorno a te. Ma il trucco vero arriva adesso, resta fino alla fine. Se cammini nella direzione sbagliata, la voce si arrabbia. Alla fine sussurra: è troppo tardi. E poi un urlo."),
("Segreto", "Il laboratorio del granchio", "🦀", "#misteri", "scoop",
 "Non accendere la corrente in questo laboratorio. Nella palude di Gullet Marsh c'è il laboratorio di Pelican Valley. Riattiva il quadro elettrico e al computer scrivi la password: CLEAVES. Leggi il diario: parla di un granchio chiamato Karkinos. Pochi secondi dopo, un granchio gigante ti attacca. Metti like se hai il coraggio di andarci."),
("Trucco", "Caccia al cinghiale", "🐗", "#soldi", "redbull",
 "L'errore che fanno tutti è pensare che si guadagni solo rubando. Nel capitolo due, nella contea di Lummox, Bret ti paga per andare a caccia con Jason. Un solo cinghiale vale duemilacinquecento dollari. Metti le carcasse nel bagagliaio e portale da lui. Niente stelle della polizia, niente rischi. Tu preferisci la caccia o le rapine?"),
("Segreto", "La scatola misteriosa", "❓", "#misteri", "vcdb",
 "Non toccare la valigia con i tre punti interrogativi. Nella contea di Lummox c'è un container, e dentro una valigia segnata con tre punti di domanda. Se la prendi, il mondo si deforma e finisci in un'altra dimensione. Devi superare un percorso di parkour che termina con una nuotata. Il premio è resistenza massima per sempre. Mandalo all'amico che non l'ha ancora trovata."),
("Trucco", "Il killer in macchina", "🔫", "#crimine", "vcdb",
 "Attenzione se ti fermi a Harborside Park. Può salire in macchina un uomo in giacca e cravatta, con la pistola. Ti ordina di guidare, come Tom Cruise nel film Collateral. Durante il viaggio scende e uccide due uomini. Ma dopo, lì vicino, trovi una scorta con contanti e merce illegale. Salva il video, così non te lo dimentichi in partita."),
("Segreto", "Il carro armato gratis", "🪖", "#segreti", "vcdb",
 "Nessuno ti dice che in GTA 6 puoi avere un carro armato gratis. Nella palude di Grassrivers c'è un bunker nascosto. Per aprirlo devi visitare alcuni punti della mappa nell'ordine giusto e attivare i pannelli all'ingresso. Secondo i giocatori, dentro ti aspetta un carro armato. Con quello, la polizia fa molta meno paura. Tu ci sei già entrato?"),
("Segreto", "Il massacro di Belpoint", "🩸", "#crimine", "scoop",
 "Nessuno ha capito cosa è successo a Belpoint Island. C'è stato un massacro. Guarda dalla finestra della cabina, a sinistra della porta, e punta il sopravvissuto: si chiama Max Manhours. Ti racconta che tutto è cominciato per un container pieno di cocaina. Un'intera storia nascosta dietro una finestra. Seguimi: domani un altro segreto di Leonida."),
],
"tt-14": [
("Trucco", "Il robot da 1.400$", "🤖", "#segreti", "vcdb",
 "Il trucco più assurdo di GTA 6: fare il dito medio a un robot. In un magazzino di Salton c'è il Domestobot, il robot di casa di Vice City Stories, con una pinza rotta. Puntalo e fagli il gesto. Si apre uno scomparto segreto con millequattrocento dollari e un orologio Crowex. Scrivi nei commenti il segreto più stupido che hai trovato."),
("Segreto", "Il fenicottero pieno di droga", "🦩", "#crimine", "vcdb",
 "Non ignorare questo fenicottero. Nelle Riquezas Keys c'è un recinto pieno di cartelli: gli uccelli non sono veri, sono droni del governo. Prima di continuare: seguimi, ogni giorno un segreto nuovo di GTA 6. Dentro il recinto c'è un fenicottero impagliato. Sparagli: è pieno di cocaina da rivendere."),
("Segreto", "Il capanno del Mount Kalaga", "🔦", "#misteri", "scoop",
 "Il codice che pochi conoscono: sei, nove, uno, otto, cinque. Ai piedi di una torre antincendio sul Mount Kalaga c'è un capanno chiuso. Il codice è scritto in cima alla torre. Dentro trovi un martello, un diario pieno di teorie del complotto e adesivi di UFO. Qualcuno viveva lì e osservava il cielo. Metti like se adesso ci vai."),
("Trucco", "La cassetta della posta", "📬", "#soldi", "redbull",
 "L'errore che fanno tutti: non controllare mai la cassetta della posta. In GTA 6 alcuni pagamenti dei ricettatori non arrivano sul telefono. Finiscono proprio lì, nella cassetta di Jason. Secondo la guida di Red Bull, puoi trovarci soldi che non sapevi di avere. Passa a controllarla ogni volta che torni a casa. Tu l'avevi mai aperta?"),
("Segreto", "La sirena dell'Oceanarium", "🧜", "#misteri", "scoop",
 "Non entrare nel magazzino dell'Oceanarium. A Catalan Key, sul lato di carico a est, c'è una stanza sul retro con una vasca. Dentro c'è una sirena. E accanto, una creatura metà uomo e metà lamantino. Scansionale con l'app Waink e sblocchi una curiosità segreta. Nessuno sa cosa ci facciano lì. Mandalo all'amico che crede alle sirene."),
("Trucco", "Il cheat che ti blocca", "⚠️", "#trucchi", "redbull",
 "Attenzione prima di usare il trucco dei soldi. In GTA 6 c'è un solo cheat per il denaro: duecentocinquantamila dollari. Si sblocca solo dopo la fine della storia. Ma appena lo usi, perdi trofei, obiettivi e perfino la possibilità di salvare. Usalo solo su un salvataggio di prova. Salvalo, così non rovini la tua partita."),
("Segreto", "La fontana della giovinezza", "⛲", "#misteri", "vcdb",
 "Nessuno beve da questa fontana, e sbaglia. In un parco di Capri c'è una fontana di pietra con un cartello in spagnolo: è la Fontana della Giovinezza. Bevi, e salute, resistenza e Focus salgono al massimo. Quasi tutti dicono che l'effetto dura poco. Un creator giura invece che è per sempre. Tu da che parte stai?"),
("Segreto", "La vasca di benzina", "⛽", "#crimine", "vcdb",
 "Non avvicinarti a questo pickup al distributore. Un uomo sta riempiendo di benzina una vasca da bagno nel cassone. Se ti avvicini troppo, ti spruzza addosso la benzina. E se prova a ripartire, o se gli rubi il pickup, salta tutto in aria. Uno degli incontri più folli di Leonida. Seguimi: ogni giorno un incontro assurdo di GTA 6."),
],
"tt-15": [
("Segreto", "Il bunker di Freddie Gibbs", "🌀", "#segreti", "scoop",
 "Nessuno ti dice cosa succede durante l'uragano. A nord del Lake Leonida c'è il bunker di Freddie Gibbs, con recinto elettrico e mine. Entri una volta, e lui non ti apre. Ma torna durante un uragano: ti invita giù nel bunker e ti regala contanti e il suo fuoristrada Dubsta. Scrivi qui sotto se l'avevi già trovato."),
("Segreto", "Il camper con l'occhio", "👁️", "#misteri", "vcdb",
 "Nessuno ha capito dove porta questo camper. Sul Mount Kalaga c'è un camper verde con un occhio disegnato e una scritta: seguimi per scoprire la verità. Aspetta, perché la parte più folle è questa. Sul camper c'è un codice QR. I giocatori l'hanno scansionato sperando in un indizio, ma per ora porta solo al sito di Rockstar. Il mistero è ancora aperto."),
("Trucco", "Il magazzino già ripulito", "📦", "#soldi", "redbull",
 "Il colpo senza combattere che vale quasi ventimila dollari. Nella contea di South Vice-Dale, vicino a Hamlet, c'è un magazzino dove la banda è già morta. Dentro trovi circa tredicimila dollari tra contanti e merce. E una figurina da baseball da collezione: al banco dei pegni vale circa seimila dollari. Metti like se non lo sapevi."),
("Trucco", "Gli obiettivi della banca", "🏧", "#soldi", "redbull",
 "L'errore che fanno tutti con l'app della banca: ignorare gli obiettivi di risparmio. Nell'app BuckMe, se metti da parte cinquemila dollari, il limite del conto sale a quindicimila. Con diecimila arriva a centomila, e hai il venti per cento di sconto su RydeMe. Con centomila arrivi a mezzo milione. Tu quanto hai in banca adesso?"),
("Segreto", "Il muro dei nomi", "🕊️", "#segreti", "vcdb",
 "Questo posto in GTA 6 non è un gioco. A nord-est di Hamlet c'è il Deep Roots Memorial Sanctuary, un muro pieno di targhe con nomi. Alcuni sono parenti scomparsi degli sviluppatori di Rockstar. Uno di loro ha ritrovato lì il nome di sua madre, morta a marzo. Niente premi, solo silenzio. Condividilo con chi gioca con te."),
("Trucco", "Le 22 banche di Leonida", "🏦", "#banche", "redbull",
 "Nessuno ti dice quante banche puoi rapinare in GTA 6. Sono ventidue in tutta Leonida: quattordici banche piccole e otto grandi con il caveau. Le piccole pagano da cinquemila a quarantacinquemila dollari. I caveau molto di più, ma ti danno quattro stelle appena entri. Inizia dalle piccole. Salva il video, così le segni tutte."),
("Segreto", "Il capodoglio sul fondale", "🐋", "#misteri", "vcdb",
 "Nessuno si aspetta di trovarlo sul fondo del mare. Prendi l'attrezzatura da sub e scendi al largo della costa di Leonida. Laggiù, nel buio, c'è un capodoglio gigantesco, enorme rispetto al tuo personaggio. I giocatori l'hanno confermato, ma il punto esatto non è ancora stato pubblicato. Tu sei mai sceso così in profondità?"),
("Segreto", "La casa col nastro", "🚧", "#crimine", "scoop",
 "Nessuno sa cosa è successo in questa casa. Nel sud di Key Lento, non lontano da casa di Jason, c'è una casa sulla spiaggia chiusa dal nastro della polizia. Dentro: una scena del crimine e i cartellini delle prove a terra. Nessuna missione, nessuna spiegazione. Seguimi: domani ti porto in un altro posto maledetto di Leonida."),
],
}


def frases(t):
    return re.findall(r"[^.?!]+[.?!]", t)


origem = {c["id"]: c for c in json.load(open(sys.argv[1], encoding="utf-8"))["itens"]}
local = {c["id"]: c for c in json.load(open(os.path.join(RAIZ, "gameplay/cenas.json"), encoding="utf-8"))["itens"]}
acao = json.load(open(os.path.join(RAIZ, "gameplay/acao.json"), encoding="utf-8"))
livres = sorted(i for i in origem if not origem[i].get("usos") and not local.get(i, {}).get("usos") and acao.get(i, {}).get("nota", 0) > 12)
fortes = sorted(livres, key=lambda i: -acao[i]["nota"])[:40]
resto = [i for i in livres if i not in set(fortes)]
por = {}
for x in resto:
    por.setdefault(x.rsplit("-", 1)[0], []).append(x)
pool = []
while any(por.values()):
    for k in sorted(por):
        if por[k]:
            pool.append(por[k].pop(0))
pos, nf, temas = 0, 0, []
for d, (dia, lista) in enumerate(DIAS.items()):
    data = f"2026-12-{11 + d:02d}"
    shorts = []
    for i, (tag, tit, emo, ht, fk, texto) in enumerate(lista):
        w = texto.split()
        assert 48 <= len(w) <= 75, (dia, i, len(w))
        n = 8 if len(w) < 66 else 9
        cortes = [round(k * len(w) / n) for k in range(n)]
        cenas = []
        for j, k in enumerate(cortes):
            de = " ".join(w[k:k + 3])
            if j == 0:
                cenas.append({"de": de, "cena": fortes[nf]}); nf += 1
            else:
                cenas.append({"de": de, "cena": pool[pos]}); pos += 1
        fn, fu = F[fk]
        shorts.append({
            "id": f"c{i + 1}", "hora": HORAS[i], "curiosita": True, "tag": tag, "titulo": tit,
            "gancho": tit.upper(), "texto": texto, "cenas": cenas,
            "titulo_yt": f"GTA 6: {tit} {emo} #Shorts",
            "descricao": f"{frases(texto)[0].strip()} Fonte: {fn}.",
            "hashtags": ["#gta6", "#gta6italia", ht, "#gaming", "#videogiochi"],
            "legenda": f"{tit} {emo} #gta6 #gta6italia {ht} #gaming #videogiochi",
            "fonte": fu,
        })
        temas.append(f"{data} | {dia}/c{i + 1} | {tag} | {tit} (TikTok) | {fn}")
    json.dump({"dia": dia, "data": data, "formato": "curiosita", "shorts": shorts},
              open(os.path.join(RAIZ, "roteiros", f"{dia}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(RAIZ, "roteiros", "_temas_tt4.txt"), "w", encoding="utf-8").write("\n".join(temas) + "\n")
print("ok", nf, "fortes,", pos, "outras;", len(temas), "temas; livres", len(livres))

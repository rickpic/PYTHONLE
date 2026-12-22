# PYTHONLE — gli esercizi di Htmle (HTML e CSS).
#   Pagina ("programma"): si scrive da zero una pagina che rispetta la consegna; i test controllano il DOM.
#   CSS ("funzione"): pagina e stile; i test leggono gli stili calcolati dal browser (getComputedStyle).
#   Che cosa mostra ("output"): si scrive il testo che si vede davvero (innerText, che tiene conto del CSS).
#   Quiz.
# I test sono espressioni JavaScript con gli stessi aiuti di app.js (q, qa, has, n, txt, attr, css, px, rect).
# Il build li esegue in Chrome senza finestra su ogni soluzione di riferimento (devono passare tutti) e sulla
# pagina vuota (deve fallirne almeno uno); per "che cosa mostra" ricava lì il testo giusto.
import json, os, re, shutil, subprocess, tempfile, unicodedata

from .core import Raccolta, rng, token, scrivi, ROOT

CAPITOLI = {"2": "Struttura e testo", "3": "Link e immagini", "4": "Liste e tabelle", "5": "Form", "6": "Semantica e media",
            "7": "Selettori e colori", "8": "Testo e font", "9": "Il box model", "10": "Display e posizione", "11": "Flexbox",
            "12": "Pseudo-classi e trasformazioni", "13": "Sfide extra"}

TEMI = [
    ("La mia città", "Roma è la capitale d'Italia.", ["Colosseo", "Pantheon", "Fontana di Trevi", "Piazza Navona"]),
    ("Ricetta della carbonara", "Un classico della cucina romana.", ["Spaghetti", "Guanciale", "Uova", "Pecorino"]),
    ("Il mio libro preferito", "Un romanzo che ho letto tre volte.", ["Trama", "Personaggi", "Ambientazione", "Finale"]),
    ("Squadra di calcetto", "Giochiamo ogni giovedì sera.", ["Portiere", "Difensore", "Centrocampista", "Attaccante"]),
    ("Viaggio in Sicilia", "Una settimana fra mare e barocco.", ["Palermo", "Cefalù", "Siracusa", "Noto"]),
    ("Corso di Python", "Impariamo a programmare da zero.", ["Variabili", "Cicli", "Funzioni", "Liste"]),
    ("Il sistema solare", "Otto pianeti intorno al Sole.", ["Mercurio", "Venere", "Terra", "Marte"]),
    ("Biblioteca di quartiere", "Aperta dal lunedì al sabato.", ["Narrativa", "Saggi", "Fumetti", "Riviste"]),
    ("Palestra Olimpia", "Corsi per tutte le età.", ["Yoga", "Pilates", "Boxe", "Nuoto"]),
    ("Festival del cinema", "Dieci giorni di proiezioni.", ["Concorso", "Documentari", "Corti", "Retrospettiva"]),
    ("Orto sul balcone", "Verdure fresche anche in città.", ["Pomodori", "Basilico", "Zucchine", "Peperoncino"]),
    ("Il mio gatto", "Si chiama Pixel e dorme tutto il giorno.", ["Crocchette", "Tiragraffi", "Lettiera", "Gomitolo"]),
    ("Gruppo musicale", "Suoniamo rock dal 2019.", ["Chitarra", "Basso", "Batteria", "Voce"]),
    ("Mercatino dell'usato", "Ogni prima domenica del mese.", ["Libri", "Dischi", "Vestiti", "Mobili"]),
    ("Club degli scacchi", "Partite il martedì alle 18.", ["Apertura", "Mediogioco", "Finale", "Tattica"]),
    ("Pizzeria Da Gino", "Forno a legna dal 1975.", ["Margherita", "Diavola", "Capricciosa", "Quattro formaggi"]),
    ("Escursione in montagna", "Dal rifugio alla vetta in tre ore.", ["Zaino", "Borraccia", "Scarponi", "Mappa"]),
    ("Laboratorio di fotografia", "Impara a usare la luce.", ["Esposizione", "Messa a fuoco", "Composizione", "Ritocco"]),
    ("Torneo di videogiochi", "Iscrizioni aperte fino a venerdì.", ["Regole", "Squadre", "Calendario", "Premi"]),
    ("Associazione volontari", "Aiutiamo chi ha bisogno.", ["Mensa", "Doposcuola", "Raccolta", "Trasporti"]),
    ("Museo della scienza", "Esperimenti per grandi e piccoli.", ["Robotica", "Astronomia", "Chimica", "Energia"]),
    ("Corso di chitarra", "Dagli accordi base al primo brano.", ["Accordi", "Ritmo", "Arpeggi", "Scale"]),
    ("Giardino botanico", "Piante da tutto il mondo.", ["Serra", "Roseto", "Cactus", "Laghetto"]),
    ("Ciclismo in città", "Le piste ciclabili del centro.", ["Casco", "Luci", "Lucchetto", "Campanello"]),
    ("Teatro dei ragazzi", "Spettacoli scritti e recitati da noi.", ["Copione", "Scenografia", "Costumi", "Prove"]),
    ("Gelateria artigianale", "Gelato fatto ogni mattina.", ["Pistacchio", "Nocciola", "Fragola", "Limone"]),
    ("Corso di primo soccorso", "Quattro lezioni per salvare una vita.", ["Chiamata", "Massaggio", "Posizione", "Ferite"]),
    ("Campeggio al lago", "Tende, canoe e falò.", ["Tenda", "Sacco a pelo", "Canoa", "Lanterna"]),
    ("Negozio di dischi", "Vinili nuovi e usati.", ["Jazz", "Rock", "Classica", "Elettronica"]),
    ("Concorso di fotografia", "Il tema di quest'anno è la luce.", ["Iscrizione", "Categorie", "Giuria", "Premiazione"]),
    ("Agriturismo Il Poggio", "Prodotti a chilometro zero.", ["Olio", "Vino", "Formaggi", "Miele"]),
    ("Doposcuola di matematica", "Compiti e ripasso il pomeriggio.", ["Frazioni", "Equazioni", "Geometria", "Problemi"]),
    ("Rifugio alpino", "A 2000 metri, aperto d'estate.", ["Camere", "Cucina", "Sentieri", "Meteo"]),
    ("Fiera del libro", "Incontri con gli autori per tre giorni.", ["Programma", "Ospiti", "Stand", "Biglietti"]),
    ("Canile comunale", "Adotta un amico a quattro zampe.", ["Cuccioli", "Adulti", "Anziani", "Volontari"]),
    ("Sala prove musicale", "Prenota la tua ora di prove.", ["Batteria", "Amplificatori", "Microfoni", "Orari"]),
]
COLORI = [("red", "rgb(255, 0, 0)"), ("blue", "rgb(0, 0, 255)"), ("green", "rgb(0, 128, 0)"), ("orange", "rgb(255, 165, 0)"), ("purple", "rgb(128, 0, 128)"),
          ("navy", "rgb(0, 0, 128)"), ("teal", "rgb(0, 128, 128)"), ("crimson", "rgb(220, 20, 60)"), ("gold", "rgb(255, 215, 0)"), ("gray", "rgb(128, 128, 128)"),
          ("#ff6600", "rgb(255, 102, 0)"), ("#336699", "rgb(51, 102, 153)"), ("#222222", "rgb(34, 34, 34)"), ("#00cc99", "rgb(0, 204, 153)"), ("rgb(200, 30, 90)", "rgb(200, 30, 90)")]


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def js(s):
    return json.dumps(s, ensure_ascii=False)


def pagina(titolo, corpo, stile=""):
    st = f"\n  <style>\n{stile.rstrip()}\n  </style>" if stile else ""
    return f"<!DOCTYPE html>\n<html lang=\"it\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>{esc(titolo)}</title>{st}\n</head>\n<body>\n{corpo.rstrip()}\n</body>\n</html>\n"


def T(desc, expr, val=None):
    return {"desc": desc, "js": expr, **({"val": val} if val else {})}


def code(x):
    return f"<code>{esc(x)}</code>"


# ---------------------------------------------------------------- le pagine (struttura)
def pagine(R):
    def P(id, title, ch, diff, text, ref, vis, nas):
        R._nuovo(dict(kind="code", fmt="programma", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=ref, tests=vis, hidden=nas))
    base = lambda titolo: [T(f"il titolo della scheda (<title>) è «{titolo}»", f"d.title.trim() === {js(titolo)}", "d.title"), T("la pagina è in italiano: <html lang=\"it\">", "attr('html', 'lang') === 'it'", "attr('html', 'lang')")]
    for i, (tema, frase, voci) in enumerate(TEMI):
        s = slug(tema)
        n = len(voci)
        # 1. titolo e paragrafo
        ref = pagina(tema, f"  <h1>{esc(tema)}</h1>\n  <p>{esc(frase)}</p>")
        P(f"p2-titolo-{s}", f"Titolo e paragrafo: {tema}", 2, "facile",
          f"<p>Scrivi una pagina HTML completa (con <code>&lt;!DOCTYPE html&gt;</code>, <code>head</code> e <code>body</code>, lingua italiana) con il titolo della scheda «{esc(tema)}», un titolo principale <code>h1</code> «{esc(tema)}» e un paragrafo con il testo «{esc(frase)}».</p>",
          ref, [T("c'è un solo h1 con il testo giusto", f"n('h1') === 1 && txt('h1') === {js(tema)}", "txt('h1')"), T("c'è un paragrafo con la frase", f"txt('p') === {js(frase)}", "txt('p')")], base(tema))
        # 2. sezioni con h2
        corpo = f"  <h1>{esc(tema)}</h1>\n" + "".join(f"  <h2>{esc(v)}</h2>\n  <p>Qualche riga su {esc(v.lower())}.</p>\n" for v in voci[:3])
        P(f"p2-sezioni-{s}", f"Sezioni con i titoli: {tema}", 2, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con il titolo <code>h1</code> e tre sezioni: per ognuna un titolo <code>h2</code> ({', '.join('«' + esc(v) + '»' for v in voci[:3])}, in quest'ordine) seguito da un paragrafo <code>p</code> con il testo «Qualche riga su …» (la voce in minuscolo).</p>",
          pagina(tema, corpo), [T("ci sono tre h2", "n('h2') === 3", "n('h2')"), T("gli h2 hanno i testi giusti, in ordine", f"qa('h2').map(e => e.textContent.trim()).join('|') === {js('|'.join(voci[:3]))}", "qa('h2').map(e => e.textContent.trim()).join(', ')")],
          [T("ogni h2 è seguito da un paragrafo", "qa('h2').every(h => h.nextElementSibling && h.nextElementSibling.tagName === 'P')"), T(f"il primo paragrafo dice «Qualche riga su {voci[0].lower()}.»", f"txt('h2 + p') === {js('Qualche riga su ' + voci[0].lower() + '.')}", "txt('h2 + p')")] + base(tema))
        # 3. formattazione
        parola, altra = voci[0], voci[1]
        ref = pagina(tema, f"  <p>Da non perdere: <strong>{esc(parola)}</strong> e <em>{esc(altra)}</em>.</p>")
        P(f"p2-formatta-{s}", f"Grassetto e corsivo: {tema}", 2, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con un paragrafo «Da non perdere: {esc(parola)} e {esc(altra)}.» in cui «{esc(parola)}» è in <code>strong</code> e «{esc(altra)}» in <code>em</code>.</p>",
          ref, [T(f"«{parola}» è in strong", f"txt('p strong') === {js(parola)}", "txt('p strong')"), T(f"«{altra}» è in em", f"txt('p em') === {js(altra)}", "txt('p em')")],
          [T("il paragrafo ha il testo completo", f"txt('p') === {js('Da non perdere: ' + parola + ' e ' + altra + '.')}", "txt('p')")] + base(tema))
        # 4. lista puntata
        ref = pagina(tema, f"  <h2>{esc(tema)}</h2>\n  <ul>\n" + "".join(f"    <li>{esc(v)}</li>\n" for v in voci) + "  </ul>")
        P(f"p4-ul-{s}", f"Lista puntata: {tema}", 4, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con un titolo <code>h2</code> «{esc(tema)}» e una lista puntata con queste voci, in ordine: {', '.join('«' + esc(v) + '»' for v in voci)}.</p>",
          ref, [T(f"c'è una lista ul con {n} voci", f"n('ul > li') === {n}", "n('ul > li')"), T("le voci sono giuste e in ordine", f"qa('ul > li').map(e => e.textContent.trim()).join('|') === {js('|'.join(voci))}", "qa('ul > li').map(e => e.textContent.trim()).join(', ')")],
          [T("c'è il titolo h2", f"txt('h2') === {js(tema)}", "txt('h2')")] + base(tema))
        # 5. lista numerata che parte da un numero
        st = 2 + i % 5
        ref = pagina(tema, f"  <ol start=\"{st}\">\n" + "".join(f"    <li>{esc(v)}</li>\n" for v in voci) + "  </ol>")
        P(f"p4-ol-{s}", f"Lista numerata: {tema}", 4, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con una lista <b>numerata</b> delle voci {', '.join('«' + esc(v) + '»' for v in voci)} in cui la numerazione parte da {st} (attributo <code>start</code>).</p>",
          ref, [T(f"c'è una lista ol con {n} voci", f"n('ol > li') === {n}", "n('ol > li')"), T(f"la numerazione parte da {st}", f"q('ol') && q('ol').start === {st}", "q('ol') && q('ol').start")],
          [T("le voci sono giuste e in ordine", f"qa('ol > li').map(e => e.textContent.trim()).join('|') === {js('|'.join(voci))}")] + base(tema))
        # 6. lista annidata
        ref = pagina(tema, "  <ul>\n" + f"    <li>{esc(voci[0])}\n      <ul>\n" + "".join(f"        <li>{esc(v)}</li>\n" for v in voci[1:3]) + "      </ul>\n    </li>\n" + f"    <li>{esc(voci[3])}</li>\n  </ul>")
        P(f"p4-annidata-{s}", f"Lista annidata: {tema}", 4, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con una lista puntata di due voci, «{esc(voci[0])}» e «{esc(voci[3])}»; dentro la prima voce c'è una seconda lista puntata con «{esc(voci[1])}» e «{esc(voci[2])}».</p>",
          ref, [T("la lista esterna ha due voci", "n('body > ul > li') === 2", "n('body > ul > li')"), T("la prima voce contiene una lista di due voci", "n('body > ul > li:first-child > ul > li') === 2", "n('body > ul > li:first-child > ul > li')")],
          [T("le voci interne sono giuste", f"qa('ul ul li').map(e => e.textContent.trim()).join('|') === {js(voci[1] + '|' + voci[2])}"), T("la seconda voce è giusta", f"txt('body > ul > li:last-child') === {js(voci[3])}")] + base(tema))
        # 7. link
        url = f"https://it.wikipedia.org/wiki/{s}"
        ref = pagina(tema, f"  <p>Per saperne di più: <a href=\"{url}\" target=\"_blank\">{esc(tema)} su Wikipedia</a></p>")
        P(f"p3-link-{s}", f"Un link: {tema}", 3, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con un paragrafo «Per saperne di più: » seguito da un link con il testo «{esc(tema)} su Wikipedia» all'indirizzo {code(url)}, che si apre in una nuova scheda.</p>",
          ref, [T("c'è un link con l'indirizzo giusto", f"attr('a', 'href') === {js(url)}", "attr('a', 'href')"), T("il testo del link è giusto", f"txt('a') === {js(tema + ' su Wikipedia')}", "txt('a')")],
          [T("il link si apre in una nuova scheda", "attr('a', 'target') === '_blank'", "attr('a', 'target')"), T("il link è dentro il paragrafo", "has('p a')")] + base(tema))
        # 8. menu di navigazione
        ref = pagina(tema, "  <nav>\n    <ul>\n" + "".join(f"      <li><a href=\"#{slug(v)}\">{esc(v)}</a></li>\n" for v in voci) + "    </ul>\n  </nav>\n" + "".join(f"  <section id=\"{slug(v)}\">\n    <h2>{esc(v)}</h2>\n  </section>\n" for v in voci))
        P(f"p3-menu-{s}", f"Menu di navigazione: {tema}", 3, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>nav</code> che contiene una lista di link interni, uno per voce ({', '.join('«' + esc(v) + '»' for v in voci)}). Sotto, una <code>section</code> per voce con un <code>h2</code> con il nome della voce e un <code>id</code> uguale al nome in minuscolo senza spazi né accenti, con i trattini (per esempio {code(slug(voci[0]))}); ogni link porta alla sua sezione (<code>href=\"#{slug(voci[0])}\"</code>).</p>",
          ref, [T(f"il nav contiene {n} link", f"n('nav a') === {n}", "n('nav a')"), T("ci sono le sezioni con gli id giusti", f"qa('section').map(e => e.id).join('|') === {js('|'.join(slug(v) for v in voci))}", "qa('section').map(e => e.id).join(', ')")],
          [T("ogni link punta a una sezione che esiste", "qa('nav a').every(a => a.getAttribute('href').startsWith('#') && d.getElementById(a.getAttribute('href').slice(1)))"),
           T("i testi dei link sono le voci", f"qa('nav a').map(e => e.textContent.trim()).join('|') === {js('|'.join(voci))}")] + base(tema))
        # 9. immagine con didascalia
        img = f"img/{s}.jpg"
        ref = pagina(tema, f"  <figure>\n    <img src=\"{img}\" alt=\"{esc(tema)}\" width=\"400\">\n    <figcaption>{esc(frase)}</figcaption>\n  </figure>")
        P(f"p3-figura-{s}", f"Immagine con didascalia: {tema}", 3, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con una <code>figure</code> che contiene l'immagine {code(img)} (testo alternativo «{esc(tema)}», larghezza 400) e la didascalia «{esc(frase)}» in <code>figcaption</code>.</p>",
          ref, [T("c'è l'immagine con il percorso giusto", f"attr('figure img', 'src') === {js(img)}", "attr('img', 'src')"), T("l'immagine ha il testo alternativo", f"attr('img', 'alt') === {js(tema)}", "attr('img', 'alt')")],
          [T("la larghezza è 400", "attr('img', 'width') === '400'", "attr('img', 'width')"), T("la didascalia è giusta", f"txt('figure figcaption') === {js(frase)}", "txt('figcaption')")] + base(tema))
        # 10. tabella
        righe = [(v, (j + 1) * (3 + i % 4)) for j, v in enumerate(voci)]
        ref = pagina(tema, f"  <table>\n    <caption>{esc(tema)}</caption>\n    <thead>\n      <tr><th>Voce</th><th>Quantità</th></tr>\n    </thead>\n    <tbody>\n" +
                     "".join(f"      <tr><td>{esc(v)}</td><td>{q}</td></tr>\n" for v, q in righe) + "    </tbody>\n  </table>")
        P(f"p4-tabella-{s}", f"Tabella: {tema}", 4, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con una tabella intitolata «{esc(tema)}» (<code>caption</code>), con le intestazioni «Voce» e «Quantità» in <code>thead</code> e una riga in <code>tbody</code> per ognuna di queste coppie: {'; '.join(esc(v) + ' – ' + str(q) for v, q in righe)}.</p>",
          ref, [T("ci sono due intestazioni th", "n('thead th') === 2 && txt('thead th') === 'Voce'", "qa('th').map(e => e.textContent.trim()).join(', ')"), T(f"tbody ha {n} righe", f"n('tbody tr') === {n}", "n('tbody tr')")],
          [T("ogni riga ha due celle", "qa('tbody tr').every(r => r.querySelectorAll('td').length === 2)"), T("i dati sono giusti", f"qa('tbody td').map(e => e.textContent.trim()).join('|') === {js('|'.join(f'{v}|{q}' for v, q in righe))}"),
           T("c'è la caption", f"txt('caption') === {js(tema)}", "txt('caption')")] + base(tema))
        # 11. form
        ref = pagina(tema, "  <form action=\"/iscrizione\" method=\"post\">\n    <label for=\"nome\">Nome</label>\n    <input type=\"text\" id=\"nome\" name=\"nome\" required>\n"
                           "    <label for=\"email\">Email</label>\n    <input type=\"email\" id=\"email\" name=\"email\" required>\n"
                           f"    <label for=\"scelta\">Preferenza</label>\n    <select id=\"scelta\" name=\"scelta\">\n" + "".join(f"      <option value=\"{slug(v)}\">{esc(v)}</option>\n" for v in voci) +
                     "    </select>\n    <button type=\"submit\">Iscriviti</button>\n  </form>")
        P(f"p5-form-{s}", f"Modulo di iscrizione: {tema}", 5, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>form</code> (azione {code('/iscrizione')}, metodo post) con: un campo di testo obbligatorio «Nome» (<code>id</code> e <code>name</code> «nome»), un campo email obbligatorio «Email» (id e name «email»), un menu a tendina «Preferenza» (id e name «scelta») con un'opzione per voce ({', '.join(esc(v) for v in voci)}; il <code>value</code> è la voce in minuscolo con i trattini) e un bottone di invio «Iscriviti». Ogni campo ha la sua <code>label</code> collegata con <code>for</code>.</p>",
          ref, [T("c'è il campo nome obbligatorio", "has('input#nome[name=nome][required]')"), T("c'è il campo email di tipo email", "attr('#email', 'type') === 'email' && has('#email[required]')", "attr('#email', 'type')"),
                T(f"il menu ha {n} opzioni", f"n('select#scelta option') === {n}", "n('select option')")],
          [T("le label sono collegate ai campi", "qa('label').length === 3 && qa('label').every(l => d.getElementById(l.htmlFor))"), T("il form usa post e /iscrizione", "attr('form', 'method').toLowerCase() === 'post' && attr('form', 'action') === '/iscrizione'"),
           T("i value delle opzioni sono giusti", f"qa('option').map(o => o.value).join('|') === {js('|'.join(slug(v) for v in voci))}"), T("c'è il bottone di invio", "has('button[type=submit]') && txt('button') === 'Iscriviti'", "txt('button')")] + base(tema))
        # 12. radio e checkbox
        ref = pagina(tema, "  <form>\n    <fieldset>\n      <legend>Scegli una voce</legend>\n" + "".join(f"      <label><input type=\"radio\" name=\"voce\" value=\"{slug(v)}\"> {esc(v)}</label>\n" for v in voci) +
                     "    </fieldset>\n    <label><input type=\"checkbox\" name=\"newsletter\" checked> Voglio la newsletter</label>\n  </form>")
        P(f"p5-radio-{s}", f"Scelte con radio e checkbox: {tema}", 5, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un form che contiene un <code>fieldset</code> con la legenda «Scegli una voce» e un bottone radio per voce ({', '.join(esc(v) for v in voci)}), tutti con <code>name=\"voce\"</code> e come value la voce in minuscolo con i trattini, ognuno dentro la sua label. Sotto, una checkbox <code>name=\"newsletter\"</code> già selezionata con l'etichetta «Voglio la newsletter».</p>",
          ref, [T(f"ci sono {n} radio con lo stesso name", f"n('input[type=radio][name=voce]') === {n}", "n('input[type=radio]')"), T("c'è la legenda", "txt('fieldset legend') === 'Scegli una voce'", "txt('legend')")],
          [T("la checkbox è già selezionata", "q('input[type=checkbox][name=newsletter]') && q('input[type=checkbox]').checked"), T("i value sono giusti", f"qa('input[type=radio]').map(e => e.value).join('|') === {js('|'.join(slug(v) for v in voci))}"),
           T("ogni radio è dentro una label", "qa('input[type=radio]').every(e => e.closest('label'))")] + base(tema))
        # 13. struttura semantica
        ref = pagina(tema, f"  <header>\n    <h1>{esc(tema)}</h1>\n  </header>\n  <nav>\n    <a href=\"#\">Home</a>\n    <a href=\"#contatti\">Contatti</a>\n  </nav>\n  <main>\n    <article>\n      <h2>{esc(voci[0])}</h2>\n      <p>{esc(frase)}</p>\n    </article>\n  </main>\n  <footer>\n    <p id=\"contatti\">Scrivici a info@{s}.it</p>\n  </footer>")
        P(f"p6-semantica-{s}", f"Una pagina semantica: {tema}", 6, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con i tag semantici: un <code>header</code> con l'<code>h1</code> «{esc(tema)}»; un <code>nav</code> con due link, «Home» (<code>#</code>) e «Contatti» (<code>#contatti</code>); un <code>main</code> con un <code>article</code> che contiene l'h2 «{esc(voci[0])}» e il paragrafo «{esc(frase)}»; un <code>footer</code> con il paragrafo «Scrivici a info@{s}.it» che ha <code>id=\"contatti\"</code>.</p>",
          ref, [T("header contiene l'h1", f"txt('header h1') === {js(tema)}", "txt('header h1')"), T("main contiene un article con h2 e p", "has('main article h2') && has('main article p')"), T("c'è il footer con id contatti", "has('footer #contatti')")],
          [T("il nav ha due link", "n('nav a') === 2"), T("il link Contatti porta al footer", "attr('nav a:last-child', 'href') === '#contatti'"), T("il testo del footer è giusto", f"txt('#contatti') === {js('Scrivici a info@' + s + '.it')}", "txt('#contatti')")] + base(tema))
        # 14. video e audio
        ref = pagina(tema, f"  <h2>{esc(tema)}</h2>\n  <video controls width=\"640\" poster=\"img/{s}.jpg\">\n    <source src=\"video/{s}.mp4\" type=\"video/mp4\">\n  </video>\n  <audio controls>\n    <source src=\"audio/{s}.mp3\" type=\"audio/mpeg\">\n  </audio>")
        P(f"p6-media-{s}", f"Video e audio: {tema}", 6, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con l'h2 «{esc(tema)}», un <code>video</code> con i controlli, larghezza 640 e locandina {code('img/' + s + '.jpg')}, con una <code>source</code> {code('video/' + s + '.mp4')} di tipo video/mp4; poi un <code>audio</code> con i controlli e la source {code('audio/' + s + '.mp3')} di tipo audio/mpeg.</p>",
          ref, [T("il video ha i controlli", "has('video[controls]')"), T("la source del video è giusta", f"attr('video source', 'src') === {js('video/' + s + '.mp4')}", "attr('video source', 'src')"), T("l'audio ha i controlli e la source", f"has('audio[controls]') && attr('audio source', 'src') === {js('audio/' + s + '.mp3')}")],
          [T("la locandina è giusta", f"attr('video', 'poster') === {js('img/' + s + '.jpg')}"), T("i tipi sono giusti", "attr('video source', 'type') === 'video/mp4' && attr('audio source', 'type') === 'audio/mpeg'"), T("la larghezza è 640", "attr('video', 'width') === '640'")] + base(tema))
        # 15. link interni e email
        ref = pagina(tema, f"  <p><a href=\"#fine\">Vai in fondo</a></p>\n  <h1>{esc(tema)}</h1>\n  <p>{esc(frase)}</p>\n  <p id=\"fine\"><a href=\"mailto:info@{s}.it\">Scrivici</a></p>")
        P(f"p3-ancore-{s}", f"Link interni ed email: {tema}", 3, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» che inizia con un paragrafo con il link «Vai in fondo» (<code>#fine</code>), poi l'h1 «{esc(tema)}» e il paragrafo «{esc(frase)}», e finisce con un paragrafo <code>id=\"fine\"</code> che contiene il link «Scrivici» all'indirizzo email info@{s}.it (<code>mailto:</code>).</p>",
          ref, [T("il primo link porta a #fine", "attr('a', 'href') === '#fine'", "attr('a', 'href')"), T("c'è il paragrafo con id fine", "has('p#fine')"), T("il link email è giusto", f"attr('#fine a', 'href') === {js('mailto:info@' + s + '.it')}", "attr('#fine a', 'href')")],
          [T("i testi dei link sono giusti", "txt('a') === 'Vai in fondo' && txt('#fine a') === 'Scrivici'"), T("c'è l'h1", f"txt('h1') === {js(tema)}")] + base(tema))


# ---------------------------------------------------------------- sfide extra: una pagina completa con layout
def complete(R):
    for i, (tema, frase, voci) in enumerate(TEMI):
        s = slug(tema)
        nome, rgb = COLORI[i % len(COLORI)]
        corpo = (f"  <header>\n    <h1>{esc(tema)}</h1>\n    <nav>\n" + "".join(f"      <a href=\"#{slug(v)}\">{esc(v)}</a>\n" for v in voci[:3]) + "    </nav>\n  </header>\n"
                 "  <div class=\"layout\">\n    <main>\n" + "".join(f"      <section id=\"{slug(v)}\">\n        <h2>{esc(v)}</h2>\n        <p>{esc(frase)}</p>\n      </section>\n" for v in voci[:3]) +
                 "    </main>\n    <aside>\n      <h2>Contatti</h2>\n      <form>\n        <label for=\"email\">Email</label>\n        <input type=\"email\" id=\"email\" name=\"email\" required>\n        <button type=\"submit\">Invia</button>\n      </form>\n    </aside>\n  </div>\n"
                 f"  <footer>\n    <p>© 2026 {esc(tema)}</p>\n  </footer>")
        stile = (f"    body {{ margin: 0; font-family: Arial, sans-serif; }}\n    header {{ background-color: {nome}; color: white; padding: 20px; }}\n    nav a {{ color: white; margin-right: 15px; text-decoration: none; }}\n"
                 "    .layout { display: flex; gap: 20px; padding: 20px; }\n    main { flex: 3; }\n    aside { flex: 1; }\n    footer { text-align: center; padding: 10px; }")
        R._nuovo(dict(kind="code", fmt="funzione", id=f"c13-completa-{s}", title=f"Il sito completo: {tema}", ch=13, diff="boss", sig="pagina con <style>",
                      text=(f"<p>Costruisci la pagina «{esc(tema)}» come il <i>website layout</i> del video:</p><ul>"
                            f"<li>un <code>header</code> con lo sfondo {code(nome)}, il testo bianco e 20px di padding, che contiene l'h1 «{esc(tema)}» e un <code>nav</code> con tre link (bianchi, non sottolineati) alle sezioni {', '.join(esc(v) for v in voci[:3])};</li>"
                            "<li>sotto, un <code>div class=\"layout\"</code> flex con 20px di gap e di padding, con un <code>main</code> largo tre volte l'<code>aside</code> (<code>flex: 3</code> e <code>flex: 1</code>);</li>"
                            f"<li>nel main una <code>section</code> per voce, con <code>id</code> come nel menu (minuscolo con i trattini), un h2 e il paragrafo «{esc(frase)}»;</li>"
                            "<li>nell'aside l'h2 «Contatti» e un form con il campo email obbligatorio (con la sua label) e il bottone «Invia»;</li>"
                            f"<li>un <code>footer</code> centrato con «© 2026 {esc(tema)}». Il body senza margini e con il font Arial (con il ripiego sans-serif).</li></ul>"),
                      ref=pagina(tema, corpo, stile),
                      tests=[T(f"l'header ha lo sfondo {nome}", f"css('header', 'background-color') === {js(rgb)}", "css('header', 'background-color')"),
                             T("il nav ha tre link alle sezioni", "n('nav a') === 3 && qa('nav a').every(a => d.getElementById(a.getAttribute('href').slice(1)))"),
                             T("il layout è flex con main 3 e aside 1", "css('.layout', 'display') === 'flex' && css('main', 'flex-grow') === '3' && css('aside', 'flex-grow') === '1'")],
                      hidden=[T("il main è largo circa tre volte l'aside", "Math.abs(rect('main').width / rect('aside').width - 3) < 0.3"), T("i link del nav sono bianchi e non sottolineati", "qa('nav a').every(a => getComputedStyle(a).color === 'rgb(255, 255, 255)' && getComputedStyle(a).textDecorationLine === 'none')"),
                              T("ci sono tre section con h2 e p", "n('main section') === 3 && qa('main section').every(x => x.querySelector('h2') && x.querySelector('p'))"),
                              T("il campo email è obbligatorio con la label", "has('aside form input[type=email][required]') && attr('aside label', 'for') === attr('aside input', 'id')"),
                              T("il footer è centrato", f"css('footer', 'text-align') === 'center' && txt('footer') === {js('© 2026 ' + tema)}"),
                              T("il body non ha margini e usa Arial", "css('body', 'margin-top') === '0px' && /Arial/.test(css('body', 'font-family')) && /sans-serif/.test(css('body', 'font-family'))")]))


# ---------------------------------------------------------------- CSS (stili calcolati)
CSS_FAMIGLIE = []


def css(R):
    def C(id, title, ch, diff, text, corpo, stile, vis, nas, tema):
        R._nuovo(dict(kind="code", fmt="funzione", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=pagina(tema, corpo, stile), sig="pagina con <style>", tests=vis, hidden=nas))
    r = rng("html-css")
    elementi = [("h1", "il titolo"), ("p", "il paragrafo"), ("h2", "il sottotitolo")]
    for i, (tema, frase, voci) in enumerate(TEMI):
        s = slug(tema)
        nome, rgb = COLORI[i % len(COLORI)]
        nome2, rgb2 = COLORI[(i * 7 + 3) % len(COLORI)]
        corpo_base = f"  <h1>{esc(tema)}</h1>\n  <p class=\"nota\">{esc(frase)}</p>"
        consegna = f"Scrivi una pagina «{esc(tema)}» con l'h1 «{esc(tema)}» e un paragrafo <code>class=\"nota\"</code> con il testo «{esc(frase)}». Nel tag <code>style</code>"
        tbase = [T("c'è l'h1", f"txt('h1') === {js(tema)}"), T("c'è il paragrafo .nota", f"txt('p.nota') === {js(frase)}")]
        C(f"c7-colore-{s}", f"Colore del testo: {tema}", 7, "facile", f"<p>{consegna} rendi il testo dell'h1 di colore {code(nome)} e quello del paragrafo .nota di colore {code(nome2)}.</p>",
          corpo_base, f"    h1 {{ color: {nome}; }}\n    .nota {{ color: {nome2}; }}", [T(f"l'h1 è {nome}", f"css('h1', 'color') === {js(rgb)}", "css('h1', 'color')"), T(f"il paragrafo è {nome2}", f"css('.nota', 'color') === {js(rgb2)}", "css('.nota', 'color')")], tbase, tema)
        C(f"c7-sfondo-{s}", f"Colore di sfondo: {tema}", 7, "facile", f"<p>{consegna} dai a tutta la pagina (<code>body</code>) lo sfondo {code(nome)} e al paragrafo .nota lo sfondo {code(nome2)} con il testo bianco.</p>",
          corpo_base, f"    body {{ background-color: {nome}; }}\n    .nota {{ background-color: {nome2}; color: white; }}",
          [T(f"lo sfondo del body è {nome}", f"css('body', 'background-color') === {js(rgb)}", "css('body', 'background-color')"), T(f"lo sfondo di .nota è {nome2}", f"css('.nota', 'background-color') === {js(rgb2)}", "css('.nota', 'background-color')")],
          [T("il testo di .nota è bianco", "css('.nota', 'color') === 'rgb(255, 255, 255)'", "css('.nota', 'color')")] + tbase, tema)
        fs = [18, 20, 24, 28, 32, 36, 40][i % 7]
        C(f"c8-font-{s}", f"Dimensione e peso: {tema}", 8, "facile", f"<p>{consegna} imposta l'h1 a {fs}px e normale (non in grassetto), e il paragrafo .nota in grassetto, corsivo e allineato al centro.</p>",
          corpo_base, f"    h1 {{ font-size: {fs}px; font-weight: normal; }}\n    .nota {{ font-weight: bold; font-style: italic; text-align: center; }}",
          [T(f"l'h1 è di {fs}px", f"css('h1', 'font-size') === '{fs}px'", "css('h1', 'font-size')"), T("l'h1 non è in grassetto", "css('h1', 'font-weight') === '400'", "css('h1', 'font-weight')"),
           T("il paragrafo è in grassetto e corsivo", "css('.nota', 'font-weight') === '700' && css('.nota', 'font-style') === 'italic'")],
          [T("il paragrafo è centrato", "css('.nota', 'text-align') === 'center'", "css('.nota', 'text-align')")] + tbase, tema)
        tt = ["uppercase", "lowercase", "capitalize"][i % 3]
        C(f"c8-trasforma-{s}", f"Maiuscole con il CSS: {tema}", 8, "facile", f"<p>{consegna} mostra l'h1 con <code>text-transform: {tt}</code>, il paragrafo con interlinea 1.6 e una spaziatura fra le lettere di 2px, senza cambiare il testo nell'HTML.</p>",
          corpo_base, f"    h1 {{ text-transform: {tt}; }}\n    .nota {{ line-height: 1.6; letter-spacing: 2px; }}",
          [T(f"l'h1 ha text-transform {tt}", f"css('h1', 'text-transform') === '{tt}'", "css('h1', 'text-transform')"), T("la spaziatura delle lettere è 2px", "css('.nota', 'letter-spacing') === '2px'", "css('.nota', 'letter-spacing')")],
          [T("l'interlinea è 1.6 volte il carattere", "Math.abs(px('.nota', 'line-height') / px('.nota', 'font-size') - 1.6) < 0.01", "css('.nota', 'line-height')")] + tbase, tema)
        bw, bs = [1, 2, 3, 4, 5][i % 5], ["solid", "dashed", "dotted", "double"][i % 4]
        C(f"c9-bordo-{s}", f"Bordi e angoli: {tema}", 9, "facile", f"<p>{consegna} dai al paragrafo un bordo di {bw}px, stile {code(bs)}, colore {code(nome)}, con gli angoli arrotondati di 8px.</p>",
          corpo_base, f"    .nota {{ border: {bw}px {bs} {nome}; border-radius: 8px; }}",
          [T(f"il bordo è di {bw}px", f"css('.nota', 'border-top-width') === '{bw}px'", "css('.nota', 'border-top-width')"), T(f"lo stile è {bs}", f"css('.nota', 'border-left-style') === '{bs}'", "css('.nota', 'border-left-style')"),
           T(f"il colore è {nome}", f"css('.nota', 'border-bottom-color') === {js(rgb)}", "css('.nota', 'border-bottom-color')")],
          [T("gli angoli sono arrotondati di 8px", "css('.nota', 'border-top-left-radius') === '8px'", "css('.nota', 'border-top-left-radius')")] + tbase, tema)
        pd, mg = [5, 10, 12, 15, 20][i % 5], [10, 20, 25, 30, 40][(i + 2) % 5]
        C(f"c9-spazi-{s}", f"Padding e margin: {tema}", 9, "facile", f"<p>{consegna} dai al paragrafo un padding di {pd}px su tutti i lati, un margine sopra e sotto di {mg}px e nessun margine a destra e a sinistra.</p>",
          corpo_base, f"    .nota {{ padding: {pd}px; margin: {mg}px 0; }}",
          [T(f"il padding è {pd}px", f"['top', 'right', 'bottom', 'left'].every(l => css('.nota', 'padding-' + l) === '{pd}px')", "css('.nota', 'padding-top')"), T(f"il margine sopra è {mg}px", f"css('.nota', 'margin-top') === '{mg}px'", "css('.nota', 'margin-top')")],
          [T(f"il margine sotto è {mg}px", f"css('.nota', 'margin-bottom') === '{mg}px'"), T("niente margine ai lati", "css('.nota', 'margin-left') === '0px' && css('.nota', 'margin-right') === '0px'")] + tbase, tema)
        w = [200, 250, 300, 320, 400, 450][i % 6]
        C(f"c9-dimensioni-{s}", f"Larghezza e centratura: {tema}", 9, "medio", f"<p>{consegna} rendi il paragrafo largo {w}px <b>bordo e padding compresi</b> (<code>box-sizing: border-box</code>), con un padding di 20px e un bordo di 2px, centrato nella pagina con <code>margin: 0 auto</code>.</p>",
          corpo_base, f"    .nota {{ box-sizing: border-box; width: {w}px; padding: 20px; border: 2px solid {nome}; margin: 0 auto; }}",
          [T(f"il paragrafo è largo {w}px in tutto", f"Math.round(rect('.nota').width) === {w}", "Math.round(rect('.nota').width) + 'px'"), T("usa box-sizing border-box", "css('.nota', 'box-sizing') === 'border-box'", "css('.nota', 'box-sizing')")],
          [T("è centrato", "Math.abs(rect('.nota').left - (d.documentElement.clientWidth - rect('.nota').right)) < 2"), T("il padding è 20px", "css('.nota', 'padding-left') === '20px'")] + tbase, tema)
        C(f"c9-ombra-{s}", f"Ombre: {tema}", 9, "facile", f"<p>{consegna} dai al paragrafo un'ombra (<code>box-shadow</code>) spostata di 4px a destra e 4px in basso, sfocata di 10px, colore {code(nome)}, e all'h1 un'ombra del testo (<code>text-shadow</code>) di 2px 2px.</p>",
          corpo_base, f"    .nota {{ box-shadow: 4px 4px 10px {nome}; }}\n    h1 {{ text-shadow: 2px 2px {nome2}; }}",
          [T("il paragrafo ha l'ombra 4px 4px 10px", "/4px 4px 10px/.test(css('.nota', 'box-shadow'))", "css('.nota', 'box-shadow')"), T("l'h1 ha un'ombra del testo", "css('h1', 'text-shadow') !== 'none'", "css('h1', 'text-shadow')")],
          [T(f"il colore dell'ombra è {nome}", f"css('.nota', 'box-shadow').startsWith({js(rgb)})")] + tbase, tema)
        # display, posizione
        corpo_l = "  <ul class=\"menu\">\n" + "".join(f"    <li>{esc(v)}</li>\n" for v in voci) + "  </ul>\n  <p class=\"segreto\">Questo non si vede.</p>"
        C(f"c10-display-{s}", f"display: voci in riga e testo nascosto: {tema}", 10, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con una lista <code>ul class=\"menu\"</code> con le voci {', '.join(esc(v) for v in voci)} e un paragrafo <code>class=\"segreto\"</code> «Questo non si vede.». Con il CSS metti le voci della lista una accanto all'altra (<code>display: inline-block</code>, con 10px di margine a destra) e nascondi del tutto il paragrafo (<code>display: none</code>).</p>",
          corpo_l, "    .menu li { display: inline-block; margin-right: 10px; }\n    .segreto { display: none; }",
          [T("le voci sono inline-block", "qa('.menu li').length === 4 && qa('.menu li').every(e => getComputedStyle(e).display === 'inline-block')"), T("il paragrafo è nascosto", "css('.segreto', 'display') === 'none'", "css('.segreto', 'display')")],
          [T("le voci stanno sulla stessa riga", "new Set(qa('.menu li').map(e => Math.round(e.getBoundingClientRect().top))).size === 1"), T("c'è il margine a destra", "css('.menu li', 'margin-right') === '10px'")], tema)
        top, left = [10, 20, 30][i % 3], [10, 15, 40][(i + 1) % 3]
        corpo_p = f"  <div class=\"scheda\">\n    <h2>{esc(tema)}</h2>\n    <span class=\"etichetta\">Nuovo</span>\n  </div>"
        C(f"c10-position-{s}", f"position: un'etichetta nell'angolo: {tema}", 10, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>div class=\"scheda\"</code> che contiene l'h2 «{esc(tema)}» e uno <code>span class=\"etichetta\"</code> «Nuovo». Con il CSS la scheda è <code>position: relative</code> con un padding di 30px, e l'etichetta è <code>position: absolute</code> a {top}px dal bordo superiore e {left}px da quello destro della scheda.</p>",
          corpo_p, f"    .scheda {{ position: relative; padding: 30px; }}\n    .etichetta {{ position: absolute; top: {top}px; right: {left}px; }}",
          [T("la scheda è relative", "css('.scheda', 'position') === 'relative'", "css('.scheda', 'position')"), T("l'etichetta è absolute", "css('.etichetta', 'position') === 'absolute'", "css('.etichetta', 'position')"),
           T(f"l'etichetta è a {top}px dall'alto della scheda", f"Math.round(rect('.etichetta').top - rect('.scheda').top) === {top}", "Math.round(rect('.etichetta').top - rect('.scheda').top) + 'px'")],
          [T(f"e a {left}px da destra", f"Math.round(rect('.scheda').right - rect('.etichetta').right) === {left}", "Math.round(rect('.scheda').right - rect('.etichetta').right) + 'px'")], tema)
        # flexbox
        jc, ai = ["center", "space-between", "flex-end", "space-around", "space-evenly"][i % 5], ["center", "flex-start", "flex-end"][i % 3]
        corpo_f = "  <div class=\"barra\">\n" + "".join(f"    <div class=\"box\">{esc(v)}</div>\n" for v in voci[:3]) + "  </div>"
        C(f"c11-flex-{s}", f"Flexbox: allineare: {tema}", 11, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>div class=\"barra\"</code> che contiene tre <code>div class=\"box\"</code> ({', '.join(esc(v) for v in voci[:3])}). Con il CSS la barra è un contenitore flex alto 120px, con <code>justify-content: {jc}</code>, <code>align-items: {ai}</code> e uno spazio (<code>gap</code>) di 12px fra i box.</p>",
          corpo_f, f"    .barra {{ display: flex; height: 120px; justify-content: {jc}; align-items: {ai}; gap: 12px; }}",
          [T("la barra è flex", "css('.barra', 'display') === 'flex'", "css('.barra', 'display')"), T(f"justify-content è {jc}", f"css('.barra', 'justify-content') === '{jc}'", "css('.barra', 'justify-content')"),
           T(f"align-items è {ai}", f"css('.barra', 'align-items') === '{ai}'", "css('.barra', 'align-items')")],
          [T("il gap è 12px", "css('.barra', 'column-gap') === '12px'"), T("i box stanno sulla stessa riga", "new Set(qa('.box').map(e => Math.round(e.getBoundingClientRect().top))).size === 1"), T("la barra è alta 120px", "Math.round(rect('.barra').height) === 120")], tema)
        C(f"c11-colonna-{s}", f"Flexbox in colonna: {tema}", 11, "facile",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>div class=\"barra\"</code> che contiene tre <code>div class=\"box\"</code> ({', '.join(esc(v) for v in voci[:3])}). Con il CSS la barra è flex <b>in colonna</b> (<code>flex-direction: column</code>) con un gap di 8px, e ogni box ha un padding di 10px e lo sfondo {code(nome)}.</p>",
          corpo_f, f"    .barra {{ display: flex; flex-direction: column; gap: 8px; }}\n    .box {{ padding: 10px; background-color: {nome}; }}",
          [T("la barra è flex in colonna", "css('.barra', 'display') === 'flex' && css('.barra', 'flex-direction') === 'column'"), T(f"i box hanno lo sfondo {nome}", f"qa('.box').every(e => getComputedStyle(e).backgroundColor === {js(rgb)})")],
          [T("i box sono uno sotto l'altro, a 8px", "(() => { const b = qa('.box').map(e => e.getBoundingClientRect()); return b.length === 3 && Math.round(b[1].top - b[0].bottom) === 8 && Math.round(b[2].top - b[1].bottom) === 8; })()"),
           T("il padding dei box è 10px", "css('.box', 'padding-top') === '10px'")], tema)
        # pseudo-classi, pseudo-elementi, trasformazioni
        corpo_t = "  <table>\n" + "".join(f"    <tr><td>{esc(v)}</td><td>{k + 1}</td></tr>\n" for k, v in enumerate(voci)) + "  </table>"
        quale = ["odd", "even"][i % 2]
        C(f"c12-righe-{s}", f"Righe alterne: {tema}", 12, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con una tabella di quattro righe (in ogni riga la voce e il suo numero: {', '.join(f'{esc(v)} {k + 1}' for k, v in enumerate(voci))}). Con <code>:nth-child({quale})</code> colora di {code(nome)} lo sfondo delle righe {'dispari' if quale == 'odd' else 'pari'} e metti in grassetto la prima cella di ogni riga con <code>td:first-child</code>.</p>",
          corpo_t, f"    tr:nth-child({quale}) {{ background-color: {nome}; }}\n    td:first-child {{ font-weight: bold; }}",
          [T(f"le righe {'dispari' if quale == 'odd' else 'pari'} hanno lo sfondo {nome}", f"qa('tr').every((t, k) => (getComputedStyle(t).backgroundColor === {js(rgb)}) === ((k + 1) % 2 === {1 if quale == 'odd' else 0}))"),
           T("la prima cella è in grassetto", "qa('td:first-child').every(e => getComputedStyle(e).fontWeight === '700')")], [T("ci sono 4 righe", "n('tr') === 4")], tema)
        simbolo = ["→ ", "★ ", "✓ ", "• "][i % 4]
        C(f"c12-before-{s}", f"::before: un simbolo davanti: {tema}", 12, "medio",
          f"<p>{consegna} aggiungi davanti al testo del paragrafo, con <code>.nota::before</code>, il simbolo «{simbolo.strip()}» seguito da uno spazio (<code>content: \"{simbolo}\"</code>) di colore {code(nome)}, senza scriverlo nell'HTML.</p>",
          corpo_base, f"    .nota::before {{ content: \"{simbolo}\"; color: {nome}; }}",
          [T(f"il ::before contiene «{simbolo.strip()}»", f"getComputedStyle(q('.nota'), '::before').content === {js(json.dumps(simbolo, ensure_ascii=False))}", "getComputedStyle(q('.nota'), '::before').content"),
           T("il simbolo non è nell'HTML", f"txt('.nota') === {js(frase)}")], [T(f"il simbolo è {nome}", f"getComputedStyle(q('.nota'), '::before').color === {js(rgb)}")] + tbase, tema)
        gradi = [5, 10, 15, -10, 45, 90][i % 6]
        sc = [1.1, 1.2, 1.5, 0.8][i % 4]
        C(f"c12-transform-{s}", f"transform: ruotare e ingrandire: {tema}", 12, "medio",
          f"<p>{consegna} ruota l'h1 di {gradi} gradi (<code>rotate({gradi}deg)</code>) e ingrandisci il paragrafo di {sc} volte con <code>scale({sc})</code>; aggiungi al paragrafo una <code>transition</code> su transform di 0.3 secondi.</p>",
          corpo_base, f"    h1 {{ transform: rotate({gradi}deg); }}\n    .nota {{ transform: scale({sc}); transition: transform 0.3s; }}",
          [T(f"l'h1 è ruotato di {gradi}°", f"(() => {{ const m = new DOMMatrix(css('h1', 'transform')); return Math.round(Math.atan2(m.b, m.a) * 180 / Math.PI) === {gradi}; }})()", "css('h1', 'transform')"),
           T(f"il paragrafo è scalato di {sc}", f"(() => {{ const m = new DOMMatrix(css('.nota', 'transform')); return Math.abs(m.a - {sc}) < 0.001; }})()", "css('.nota', 'transform')")],
          [T("c'è la transition di 0.3s", "css('.nota', 'transition-duration') === '0.3s' && css('.nota', 'transition-property') === 'transform'")] + tbase, tema)
        C(f"c12-animazione-{s}", f"@keyframes: un'animazione: {tema}", 12, "difficile",
          f"<p>{consegna} definisci con <code>@keyframes pulsa</code> un'animazione che porta l'opacità da 1 a 0.3, e applicala all'h1 con durata 2 secondi, ripetuta all'infinito (<code>animation: pulsa 2s infinite</code>).</p>",
          corpo_base, "    @keyframes pulsa {\n      from { opacity: 1; }\n      to { opacity: 0.3; }\n    }\n    h1 { animation: pulsa 2s infinite; }",
          [T("l'h1 usa l'animazione pulsa", "css('h1', 'animation-name') === 'pulsa'", "css('h1', 'animation-name')"), T("dura 2 secondi e si ripete sempre", "css('h1', 'animation-duration') === '2s' && css('h1', 'animation-iteration-count') === 'infinite'")],
          [T("le keyframes pulsa esistono", "[...d.styleSheets].some(s => [...s.cssRules].some(r => r.type === 7 && r.name === 'pulsa'))")] + tbase, tema)
        # specificità e selettori
        corpo_s = f"  <p>{esc(frase)}</p>\n  <p class=\"nota\" id=\"speciale\">{esc(voci[0])}</p>"
        C(f"c7-specificita-{s}", f"Chi vince? La specificità: {tema}", 7, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con due paragrafi: «{esc(frase)}» e «{esc(voci[0])}» (questo con <code>class=\"nota\"</code> e <code>id=\"speciale\"</code>). Nel CSS scrivi <b>in quest'ordine</b>: tutti i paragrafi {code(nome)}, <code>.nota</code> {code(nome2)}, <code>#speciale</code> nero, e infine di nuovo tutti i paragrafi {code(nome)}. Il secondo paragrafo deve risultare nero, perché vince il selettore più specifico.</p>",
          corpo_s, f"    p {{ color: {nome}; }}\n    .nota {{ color: {nome2}; }}\n    #speciale {{ color: black; }}\n    p {{ color: {nome}; }}",
          [T(f"il primo paragrafo è {nome}", f"css('p', 'color') === {js(rgb)}", "css('p', 'color')"), T("il paragrafo #speciale è nero", "css('#speciale', 'color') === 'rgb(0, 0, 0)'", "css('#speciale', 'color')")],
          [T("le regole sono quattro, nell'ordine chiesto", "[...d.styleSheets[0].cssRules].map(r => r.selectorText).join('|') === 'p|.nota|#speciale|p'")], tema)
        corpo_c = "  <nav>\n" + "".join(f"    <a href=\"#\">{esc(v)}</a>\n" for v in voci[:3]) + f"  </nav>\n  <p>Leggi <a href=\"#\">qui</a>.</p>"
        C(f"c7-combinatori-{s}", f"Combinatori: solo i link del menu: {tema}", 7, "medio",
          f"<p>Scrivi una pagina «{esc(tema)}» con un <code>nav</code> di tre link ({', '.join(esc(v) for v in voci[:3])}) e sotto un paragrafo «Leggi qui.» in cui «qui» è un link. Con un selettore discendente (<code>nav a</code>) togli la sottolineatura e colora di {code(nome)} <b>solo</b> i link del menu: quello nel paragrafo resta com'è.</p>",
          corpo_c, f"    nav a {{ text-decoration: none; color: {nome}; }}",
          [T(f"i link del nav sono {nome} e senza sottolineatura", f"qa('nav a').every(a => getComputedStyle(a).color === {js(rgb)} && getComputedStyle(a).textDecorationLine === 'none')"),
           T("il link del paragrafo resta sottolineato", "css('p a', 'text-decoration-line') === 'underline'", "css('p a', 'text-decoration-line')")], [T("il nav ha tre link", "n('nav a') === 3")], tema)


# ---------------------------------------------------------------- che cosa mostra
def mostra(R):
    frasi = [t[1].rstrip(".") for t in TEMI]
    r = rng("html-mostra")
    for i in range(200):
        tema, frase, voci = TEMI[i % len(TEMI)]
        tipo = i % 7
        if tipo == 0:
            tt = ["uppercase", "lowercase", "capitalize"][r.randrange(3)]
            snip = pagina("Che cosa mostra", f"  <p class=\"a\">{esc(frase)}</p>", f"    .a {{ text-transform: {tt}; }}")
            exp = f"<code>text-transform: {tt}</code> cambia solo come si vede il testo, non il testo nell'HTML."
        elif tipo == 1:
            k = r.randrange(4)
            snip = pagina("Che cosa mostra", "  <ul>\n" + "".join(f"    <li{' class=\"via\"' if j == k else ''}>{esc(v)}</li>\n" for j, v in enumerate(voci)) + "  </ul>", "    .via { display: none; }")
            exp = "<code>display: none</code> toglie del tutto l'elemento: non si vede e non occupa spazio. (I pallini della lista non fanno parte del testo.)"
        elif tipo == 2:
            snip = pagina("Che cosa mostra", f"  <p>{esc(voci[0])} <span>{esc(voci[1])}</span> {esc(voci[2])}</p>\n  <div>{esc(voci[3])}</div>", "    span { display: block; }")
            exp = "Uno <code>span</code> è in linea, ma con <code>display: block</code> va a capo come un div: il testo si spezza su più righe."
        elif tipo == 3:
            parole = frase.split()
            j = r.randrange(len(parole))
            snip = pagina("Che cosa mostra", "  <p>" + " ".join(f"<b>{esc(p)}</b>" if k2 == j else esc(p) for k2, p in enumerate(parole)) + "</p>", "    b { text-transform: uppercase; }\n    p { text-transform: lowercase; }")
            exp = "La regola più vicina all'elemento vince: il paragrafo è in minuscolo, ma la parola in <code>b</code> ha la sua regola ed è in maiuscolo."
        elif tipo == 4:
            snip = pagina("Che cosa mostra", f"  <h2>{esc(tema)}</h2>\n  <p>{esc(voci[0])}<br>{esc(voci[1])}</p>\n  <p hidden>{esc(voci[2])}</p>")
            exp = "<code>&lt;br&gt;</code> manda a capo dentro lo stesso paragrafo; l'attributo <code>hidden</code> nasconde l'elemento come <code>display: none</code>."
        elif tipo == 5:
            k = r.randint(1, 3)
            snip = pagina("Che cosa mostra", "  <ol>\n" + "".join(f"    <li>{esc(v)}</li>\n" for v in voci) + "  </ol>", f"    li:nth-child({k}) {{ visibility: hidden; }}\n    li:last-child {{ text-transform: uppercase; }}")
            exp = "<code>visibility: hidden</code> nasconde l'elemento (ma lascia il suo spazio vuoto); <code>:last-child</code> è l'ultima voce."
        else:
            snip = pagina("Che cosa mostra", f"  <p>{esc(voci[0])}   e    {esc(voci[1])}</p>\n  <pre>{esc(voci[2])}   e    {esc(voci[3])}</pre>")
            exp = "In HTML gli spazi consecutivi diventano uno solo; dentro <code>&lt;pre&gt;</code> invece restano tutti."
        if snip in R.visti:
            continue
        R.visti.add(snip)
        R._nuovo(dict(kind="output", fmt="output", id=f"m{[8, 10, 10, 7, 2, 12, 2][tipo]}-{i}", title="Che cosa mostra la pagina?", ch=[8, 10, 10, 7, 2, 12, 2][tipo],
                      diff=["facile", "facile", "medio", "medio", "facile", "medio", "medio"][tipo],
                      text="Che testo si vede in questa pagina? Scrivilo riga per riga, come appare (senza i pallini o i numeri delle liste).", snippet=snip.strip("\n"), explain=exp))


# ---------------------------------------------------------------- quiz
BANCA = [
    (2, "facile", "Quale tag contiene il titolo che compare nella scheda del browser?", ["title", "h1", "header", "meta"], "title", "<code>&lt;title&gt;</code> sta nella head; h1 è il titolo dentro la pagina."),
    (2, "facile", "Quanti h1 dovrebbe avere una pagina?", ["Uno", "Almeno tre", "Nessuno", "Uno per paragrafo"], "Uno", "L'h1 è il titolo principale; per le sezioni si usano h2, h3…"),
    (2, "facile", "Dove si mette quello che si vede nella pagina?", ["Nel body", "Nella head", "Nel title", "Nel DOCTYPE"], "Nel body", "La head contiene titolo, meta e stili."),
    (2, "facile", "Come si scrive un commento in HTML?", ["&lt;!-- commento --&gt;", "// commento", "/* commento */", "# commento"], "&lt;!-- commento --&gt;", "In CSS invece si usa /* … */."),
    (2, "medio", "Qual è la differenza fra strong e b?", ["strong dice che il testo è importante, b lo rende solo grassetto", "Nessuna", "b è più nuovo", "strong è solo per i titoli"], "strong dice che il testo è importante, b lo rende solo grassetto", "I tag semantici danno significato, non solo aspetto."),
    (3, "facile", "Quale attributo di img è obbligatorio per l'accessibilità?", ["alt", "title", "width", "class"], "alt", "Lo leggono gli screen reader e compare se l'immagine non si carica."),
    (3, "facile", "Che cosa fa target=\"_blank\" su un link?", ["Lo apre in una nuova scheda", "Lo rende invisibile", "Lo apre nella stessa scheda", "Scarica il file"], "Lo apre in una nuova scheda", ""),
    (3, "facile", "Come si fa un link a una sezione con id=\"contatti\" della stessa pagina?", ["href=\"#contatti\"", "href=\"contatti\"", "href=\".contatti\"", "id=\"#contatti\""], "href=\"#contatti\"", "Il # indica un id della pagina."),
    (4, "facile", "Quale tag crea una lista numerata?", ["ol", "ul", "li", "dl"], "ol", "ordered list; ul è la lista puntata."),
    (4, "facile", "Quale tag è una cella di intestazione di tabella?", ["th", "td", "tr", "thead"], "th", "td è una cella normale, tr una riga."),
    (4, "medio", "Che cosa fa colspan=\"2\" su una cella?", ["La fa occupare due colonne", "La fa occupare due righe", "Raddoppia il testo", "Crea due celle"], "La fa occupare due colonne", "rowspan unisce righe."),
    (5, "facile", "A che cosa serve l'attributo for di una label?", ["A collegarla al campo con quell'id", "A ripetere il campo", "A dare un nome al form", "A renderla obbligatoria"], "A collegarla al campo con quell'id", "Cliccando la label si va nel campo."),
    (5, "facile", "Che cosa fa required su un input?", ["Impedisce di inviare il form se il campo è vuoto", "Rende il campo grigio", "Precompila il campo", "Nasconde il campo"], "Impedisce di inviare il form se il campo è vuoto", ""),
    (5, "medio", "Come fai in modo che si possa scegliere un solo bottone radio fra tanti?", ["Dando a tutti lo stesso name", "Dando a tutti lo stesso id", "Mettendoli in un div", "Con l'attributo single"], "Dando a tutti lo stesso name", "Lo stesso name li rende un gruppo."),
    (5, "medio", "Quale tipo di input controlla da solo che il testo sia un indirizzo email?", ["email", "text", "mail", "address"], "email", "Il browser lo controlla prima dell'invio."),
    (6, "facile", "Quale tag semantico contiene il contenuto principale della pagina?", ["main", "section", "body", "div"], "main", "Uno solo per pagina."),
    (6, "facile", "Quale attributo mostra i comandi play e volume di un video?", ["controls", "play", "autoplay", "buttons"], "controls", ""),
    (6, "medio", "Che differenza c'è fra div e span?", ["div è a blocco, span è in linea", "span è a blocco, div in linea", "Nessuna", "div è solo per le immagini"], "div è a blocco, span è in linea", "Un div va a capo e prende tutta la larghezza."),
    (7, "facile", "Con quale selettore scegli gli elementi con class=\"nota\"?", [".nota", "#nota", "nota", "*nota"], ".nota", "# è per gli id."),
    (7, "facile", "Con quale selettore scegli l'elemento con id=\"top\"?", ["#top", ".top", "top", "@top"], "#top", "Un id è unico nella pagina."),
    (7, "medio", "Se un elemento ha sia una regola per la classe sia una per l'id, quale vince?", ["Quella per l'id", "Quella per la classe", "L'ultima scritta, sempre", "Nessuna delle due"], "Quella per l'id", "L'id è più specifico di una classe, che è più specifica di un tag."),
    (7, "medio", "Che cosa seleziona <code>ul &gt; li</code>?", ["Le li figlie dirette di una ul", "Tutte le li dentro una ul, a qualsiasi livello", "La ul dopo una li", "Le ul dentro le li"], "Le li figlie dirette di una ul", "Senza &gt; (ul li) prenderebbe anche quelle annidate più in basso."),
    (7, "medio", "Che cosa seleziona <code>h2 + p</code>?", ["Il paragrafo subito dopo un h2", "Tutti i paragrafi e gli h2", "Il paragrafo dentro un h2", "Gli h2 dopo un paragrafo"], "Il paragrafo subito dopo un h2", "+ è il fratello adiacente."),
    (8, "facile", "Quale proprietà cambia il colore del testo?", ["color", "font-color", "text-color", "background-color"], "color", ""),
    (8, "facile", "Quale proprietà centra il testo?", ["text-align: center", "align: center", "margin: auto", "center: true"], "text-align: center", ""),
    (8, "medio", "Perché si scrive <code>font-family: Arial, sans-serif</code>?", ["sans-serif è il ripiego se Arial non c'è", "Per usare due font insieme", "Per il grassetto", "È un errore"], "sans-serif è il ripiego se Arial non c'è", "Si mette sempre una famiglia generica in fondo."),
    (9, "facile", "Che cosa è il padding?", ["Lo spazio fra il contenuto e il bordo", "Lo spazio fuori dal bordo", "Lo spessore del bordo", "La larghezza del contenuto"], "Lo spazio fra il contenuto e il bordo", "Il margin è lo spazio fuori."),
    (9, "medio", "Che cosa fa <code>box-sizing: border-box</code>?", ["Fa contare padding e bordo dentro la width", "Toglie il bordo", "Aggiunge il margine alla width", "Rende il box quadrato"], "Fa contare padding e bordo dentro la width", "Così width è la larghezza totale del box."),
    (9, "medio", "Con <code>margin: 10px 20px</code> quanto vale il margine sinistro?", ["20px", "10px", "30px", "0"], "20px", "Due valori: verticale e orizzontale."),
    (10, "facile", "Quale valore di display nasconde un elemento e il suo spazio?", ["none", "hidden", "invisible", "0"], "none", "visibility: hidden invece lascia lo spazio vuoto."),
    (10, "medio", "Rispetto a che cosa si posiziona un elemento position: absolute?", ["Al primo antenato posizionato (non static)", "Sempre alla finestra", "Al suo fratello precedente", "Alla posizione dove sarebbe normalmente"], "Al primo antenato posizionato (non static)", "Per questo il contenitore si mette position: relative."),
    (10, "medio", "Che cosa fa position: fixed?", ["Tiene l'elemento fermo rispetto alla finestra anche scorrendo", "Lo blocca nella posizione normale", "Lo nasconde", "Lo mette in fondo alla pagina"], "Tiene l'elemento fermo rispetto alla finestra anche scorrendo", ""),
    (11, "facile", "Su quale elemento si scrive display: flex?", ["Sul contenitore", "Su ogni figlio", "Sul body sempre", "Sull'ultimo figlio"], "Sul contenitore", "I figli diventano elementi flessibili."),
    (11, "medio", "In un contenitore flex in riga, che cosa allinea justify-content?", ["Gli elementi in orizzontale (asse principale)", "Gli elementi in verticale", "Il testo dentro gli elementi", "Solo il primo elemento"], "Gli elementi in orizzontale (asse principale)", "align-items allinea sull'altro asse."),
    (11, "medio", "Che cosa fa flex-wrap: wrap?", ["Manda a capo gli elementi che non ci stanno", "Avvolge il testo", "Inverte l'ordine", "Nasconde quelli in più"], "Manda a capo gli elementi che non ci stanno", ""),
    (12, "facile", "Quale pseudo-classe si attiva quando passi sopra con il mouse?", [":hover", ":active", ":focus", ":over"], ":hover", ""),
    (12, "medio", "Che cosa serve sempre in un ::before perché si veda?", ["La proprietà content", "Un display: block", "Un colore", "Un id"], "La proprietà content", "Anche vuota: content: \"\"."),
    (12, "medio", "Quali righe seleziona tr:nth-child(2n)?", ["Le righe pari", "Le righe dispari", "Solo la seconda", "Le prime due"], "Le righe pari", "2n = 2, 4, 6…; odd e even sono le parole equivalenti."),
    (12, "medio", "Che differenza c'è fra transition e animation?", ["transition anima il passaggio fra due stati, animation segue delle @keyframes", "Sono la stessa cosa", "animation funziona solo con :hover", "transition non ha durata"], "transition anima il passaggio fra due stati, animation segue delle @keyframes", ""),
    (12, "medio", "transform: translate cambia la posizione degli altri elementi?", ["No, sposta solo come si vede l'elemento", "Sì, li spinge via", "Solo in flexbox", "Solo con position: absolute"], "No, sposta solo come si vede l'elemento", "Per questo è perfetto per le animazioni."),
]


def quiz(R):
    for i, (ch, diff, q, opts, ans, exp) in enumerate(BANCA):
        R.Q(f"hq{ch}-b{i}", "Domanda", ch, diff, q, opts, ans, exp)
    r = rng("html-quiz")
    for i in range(150):
        w, p, b = r.choice([100, 150, 200, 250, 300, 320, 400]), r.choice([5, 10, 15, 20, 30]), r.choice([1, 2, 3, 5])
        bs = r.random() < 0.3
        tot = w if bs else w + 2 * p + 2 * b
        R.Q(f"hq9-box-{i}", "Quanto è largo?", 9, "medio", f"Un div ha <code>width: {w}px; padding: {p}px; border: {b}px solid;</code>{' e <code>box-sizing: border-box</code>' if bs else ''}. Quanto è largo in tutto sullo schermo (bordo compreso)?",
            [f"{tot}px", f"{w}px" if not bs else f"{w + 2 * p + 2 * b}px", f"{w + p + b}px", f"{w + 2 * p}px"], f"{tot}px",
            "Con border-box la width comprende padding e bordo." if bs else "Con il box-sizing normale (content-box) alla width si aggiungono padding e bordo di entrambi i lati.")
    for i in range(90):
        base, f = r.choice([12, 14, 16, 18, 20]), r.choice([0.5, 0.75, 1.25, 1.5, 2, 2.5, 3])
        v = base * f
        vs = f"{v:g}px"
        R.Q(f"hq8-em-{i}", "Quanti pixel?", 8, "medio", f"Se il genitore ha <code>font-size: {base}px</code>, quanti pixel è <code>font-size: {f:g}em</code>?",
            list(dict.fromkeys([vs, f"{base + f:g}px", f"{16 * f:g}px", f"{f:g}px"])), vs, "em è relativo alla dimensione del carattere del genitore; rem invece a quella del documento (html).")
    for i in range(80):
        a, c, t = r.randint(0, 2), r.randint(0, 3), r.randint(0, 3)
        sel = " ".join(["#a" * min(1, a)] + [".c"] * c + ["p"] * min(t, 1)).strip() or "p"
        idn, cls, tag = sel.count("#"), sel.count("."), sel.count("p")
        val = f"({idn}, {cls}, {tag})"
        R.Q(f"hq7-spec-{i}", "Specificità", 7, "difficile", f"Qual è la specificità (id, classi, tag) del selettore <code>{sel}</code>?",
            list(dict.fromkeys([val, f"({cls}, {idn}, {tag})", f"({idn + cls}, 0, {tag})", f"({idn}, {cls + tag}, 0)"])), val,
            "Si contano gli id, poi le classi (e pseudo-classi, attributi), poi i tag; vince chi ha il primo numero più alto.")


def quiz_colori(R):
    r = rng("html-colori")
    for i in range(70):
        rr, gg, bb = r.choice([0, 51, 102, 153, 204, 255]), r.choice([0, 51, 102, 153, 204, 255]), r.choice([0, 51, 102, 153, 204, 255])
        hx = f"#{rr:02x}{gg:02x}{bb:02x}"
        giusta = f"rgb({rr}, {gg}, {bb})"
        R.Q(f"hq7-hex-{i}", "Da esadecimale a rgb", 7, "medio", f"Quale colore è <code>{hx}</code>?",
            list(dict.fromkeys([giusta, f"rgb({bb}, {gg}, {rr})", f"rgb({gg}, {rr}, {bb})", f"rgb({255 - rr}, {255 - gg}, {255 - bb})"])), giusta,
            "Le tre coppie di cifre esadecimali sono rosso, verde e blu, da 00 (0) a ff (255).")


# ---------------------------------------------------------------- verifica in Chrome
AIUTI_JS = r"""
function aiuti(w, d) {
  const q = s => d.querySelector(s), qa = s => [...d.querySelectorAll(s)];
  const css = (s, p) => { const e = q(s); return e ? w.getComputedStyle(e).getPropertyValue(p).trim().replace(/^flow-(start|end)$/, "flex-$1") : null; }; // Chrome 158+ scrive flow-start/flow-end per flex-start/flex-end
  return { q, qa, d, w, css, has: s => !!q(s), n: s => qa(s).length,
    txt: s => { const e = q(s); return e ? e.textContent.replace(/\s+/g, " ").trim() : null; },
    attr: (s, a) => { const e = q(s); return e ? e.getAttribute(a) : null; },
    px: (s, p) => parseFloat(css(s, p)), rect: s => { const e = q(s); return e ? e.getBoundingClientRect() : null; } };
}
"""


def _chrome():
    import glob
    c = sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium-*/chrome-mac*/*.app/Contents/MacOS/*")))
    if c:
        return c[-1]
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",):
        if os.path.exists(p):
            return p
    raise RuntimeError("serve Chrome o Chromium per verificare gli esercizi HTML")


def verifica(R):
    lavori = []
    for c in R.tutti:
        if c["kind"] == "code":
            lavori.append({"id": c["id"], "pag": c["ref"], "tests": c["tests"] + c["hidden"], "vuota": "<!DOCTYPE html><html><head></head><body></body></html>"})
        elif c["kind"] == "output":
            lavori.append({"id": c["id"], "pag": c["snippet"], "testo": True})
    page = "<!DOCTYPE html><html><head><meta charset='utf-8'></head><body><pre id='out'></pre><script>" + AIUTI_JS + """
const L = """ + json.dumps(lavori, ensure_ascii=False).replace("</", "<\\/") + """;
function carica(src) { return new Promise(res => { const f = document.createElement('iframe'); f.setAttribute('sandbox', 'allow-same-origin');
  f.style.cssText = 'position:absolute;left:0;top:0;width:1024px;height:768px;border:0'; f.onload = () => res(f); f.srcdoc = src; document.body.appendChild(f); }); }
function prova(f, tests) { const H = aiuti(f.contentWindow, f.contentDocument), k = Object.keys(H), v = Object.values(H);
  return tests.map(t => { try { return !!new Function(...k, 'return (' + t.js + ');')(...v); } catch (e) { return 'errore: ' + e.message; } }); }
(async () => { const out = {};
  for (const x of L) { const f = await carica(x.pag);
    if (x.testo) out[x.id] = { testo: f.contentDocument.body.innerText };
    else { const ok = prova(f, x.tests); f.remove(); const g = await carica(x.vuota); out[x.id] = { ok, vuota: prova(g, x.tests) }; g.remove(); continue; }
    f.remove(); }
  document.getElementById('out').textContent = 'RISULTATI' + JSON.stringify(out) + 'FINE'; })();
</script></body></html>"""
    d = tempfile.mkdtemp(prefix="htmle-")
    path = os.path.join(d, "verifica.html")
    with open(path, "w") as fh:
        fh.write(page)
    p = subprocess.run([_chrome(), "--headless=new", "--disable-gpu", "--no-first-run", "--virtual-time-budget=600000", "--run-all-compositor-stages-before-draw",
                        "--window-size=1280,900", "--dump-dom", "file://" + path], capture_output=True, text=True, timeout=600)
    shutil.rmtree(d, ignore_errors=True)
    m = re.search(r'<pre id="out">RISULTATI(.*?)FINE</pre>', p.stdout, re.S)
    assert m, ("Chrome non ha prodotto i risultati", p.stderr[-800:])
    import html as _h
    return json.loads(_h.unescape(m.group(1)))


def tutti():
    R = Raccolta("html", CAPITOLI)
    pagine(R)
    css(R)
    complete(R)
    mostra(R)
    quiz(R)
    quiz_colori(R)
    from . import html_mdn
    html_mdn.tutti(R)
    return R


def costruisci_html(R, cartella):
    res = verifica(R)
    errori = []
    for c in R.tutti:
        if c["kind"] == "code":
            r = res[c["id"]]
            tutti_t = c["tests"] + c["hidden"]
            ko = [t["desc"] + f" ({e})" for t, e in zip(tutti_t, r["ok"]) if e is not True]
            if ko:
                errori.append((c["id"], ko[:3]))
            if all(x is True for x in r["vuota"]):
                errori.append((c["id"], "la pagina vuota passa tutti i test"))
            c["starter"] = "<!-- scrivi qui tutta la pagina: DOCTYPE, head, body" + (" e lo stile in <style>" if c["fmt"] == "funzione" else "") + " -->\n"
            for t in c["tests"]:
                t["show"], t["want"] = t["desc"], "sì"
            if c["fmt"] == "programma":
                c["sig"] = "pagina"
            c["par"] = token(c["ref"], "html")
        elif c["kind"] == "output":
            testo = "\n".join(l.rstrip() for l in res[c["id"]]["testo"].strip("\n").split("\n"))
            testo = re.sub(r"\n{2,}", "\n", testo).strip()
            assert testo, c["id"]
            c["answer"] = testo
    for i, e in errori[:20]:
        print("  ✗", i, e)
    assert not errori, f"{len(errori)} esercizi HTML non validi"
    scrivi(R, R.tutti, cartella)

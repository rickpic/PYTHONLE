# Capitolo 7 — File ed eccezioni
from build import C, T, ts, rng

CH = 7


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c07-" + id, title, CH, diff, text, ref, tests, hidden)


TESTO = {"poesia.txt": "Nel mezzo del cammin di nostra vita\nmi ritrovai per una selva oscura\n\nche la diritta via era smarrita.\n",
         "vuoto.txt": "",
         "numeri.txt": "10\n-3\n7.5\n\n42\n",
         "misto.txt": "12\nciao\n3\n\n4.5\nmille\n-8\n",
         "voti.txt": "Anna 28\nLuca 30\nAnna 24\nBea 18\nLuca 27\n",
         "dati.csv": "nome,citta,eta\nAnna,Roma,21\nLuca,Milano,25\nBea,Roma,30\nCarlo,Torino,19\n",
         "log.txt": "INFO avvio\nWARNING disco quasi pieno\nERROR connessione persa\nINFO ripresa\nERROR timeout\n",
         "config.txt": "# impostazioni\nnome = PYTHONLE\nversione=2\n\nlingua = it\n",
         "matrice.txt": "1 2 3\n4 5 6\n7 8 9\n",
         "righe.txt": "uno\ndue\nuno\ntre\ndue\nuno\n"}
F = lambda *a, **k: T(*a, files=TESTO, **k)


def EF(id, title, diff, text, ref, vis, hid):
    E(id, title, diff, text, ref, [F(*a) if isinstance(a, tuple) else F(a) for a in vis], [F(*a) if isinstance(a, tuple) else F(a) for a in hid])


# ---------------------------------------------------------------- lettura
EF("conta-righe", "Quante righe", "facile", "<p>Scrivi <code>conta_righe(nome)</code> che restituisce il numero di righe del file (comprese quelle vuote).</p>", '''
def conta_righe(nome):
    with open(nome) as f:
        return len(f.readlines())
''', ["poesia.txt", "vuoto.txt"], ["numeri.txt", "righe.txt"])

EF("conta-parole", "Quante parole", "facile", "<p>Scrivi <code>conta_parole(nome)</code> che restituisce il numero di parole del file (sequenze separate da spazi o a capo).</p>", '''
def conta_parole(nome):
    with open(nome) as f:
        return len(f.read().split())
''', ["poesia.txt", "vuoto.txt"], ["voti.txt", "log.txt"])

EF("conta-caratteri", "Quanti caratteri", "facile", "<p>Scrivi <code>conta_caratteri(nome)</code> che restituisce il numero di caratteri del file <b>esclusi</b> gli a capo.</p>", '''
def conta_caratteri(nome):
    with open(nome) as f:
        return len(f.read().replace('\\n', ''))
''', ["poesia.txt", "vuoto.txt"], ["numeri.txt", "matrice.txt"])

EF("righe-con", "Righe che contengono", "facile", "<p>Scrivi <code>cerca(nome, parola)</code> che restituisce la lista delle righe (senza a capo) che contengono la sottostringa <code>parola</code>.</p>", '''
def cerca(nome, parola):
    with open(nome) as f:
        return [r.rstrip('\\n') for r in f if parola in r]
''', [("poesia.txt", "la"), ("log.txt", "ERROR")], [("vuoto.txt", "x"), ("righe.txt", "u")])

EF("numero-riga", "In che riga?", "facile", "<p>Scrivi <code>numero_riga(nome, parola)</code> che restituisce il numero (contando da 1) della prima riga che contiene <code>parola</code>, oppure 0.</p>", '''
def numero_riga(nome, parola):
    with open(nome) as f:
        for i, r in enumerate(f, 1):
            if parola in r:
                return i
    return 0
''', [("poesia.txt", "selva"), ("poesia.txt", "Virgilio")], [("log.txt", "ERROR"), ("vuoto.txt", "")])

EF("riga-lunga", "La riga più lunga", "facile", "<p>Scrivi <code>piu_lunga(nome)</code> che restituisce la riga più lunga del file senza l'a capo (la prima a parità; stringa vuota se il file è vuoto).</p>", '''
def piu_lunga(nome):
    best = ''
    with open(nome) as f:
        for r in f:
            r = r.rstrip('\\n')
            if len(r) > len(best):
                best = r
    return best
''', ["poesia.txt", "vuoto.txt"], ["log.txt", "righe.txt"])

EF("somma-numeri", "Somma dei numeri del file", "facile", "<p>Il file contiene un numero per riga (interi o decimali) e qualche riga vuota. Scrivi <code>somma_file(nome)</code> che restituisce la somma come float, ignorando le righe vuote.</p>", '''
def somma_file(nome):
    s = 0.0
    with open(nome) as f:
        for r in f:
            if r.strip():
                s += float(r)
    return s
''', ["numeri.txt", "vuoto.txt"], [])

EF("media-voti", "Media per studente", "medio", "<p>Ogni riga del file è <code>nome voto</code>. Scrivi <code>medie(nome_file)</code> che restituisce un dizionario <code>nome → media dei suoi voti</code>.</p>", '''
def medie(nome_file):
    voti = {}
    with open(nome_file) as f:
        for r in f:
            if r.strip():
                n, v = r.split()
                voti.setdefault(n, []).append(int(v))
    return {n: sum(v) / len(v) for n, v in voti.items()}
''', ["voti.txt", "vuoto.txt"], [])

EF("csv-colonna", "Una colonna del CSV", "facile", "<p>Il file è un CSV (valori separati da virgole) con una riga di intestazione. Scrivi <code>colonna(nome, campo)</code> che restituisce la lista dei valori (stringhe) della colonna il cui nome è <code>campo</code>.</p>", '''
def colonna(nome, campo):
    with open(nome) as f:
        righe = f.read().splitlines()
    i = righe[0].split(',').index(campo)
    return [r.split(',')[i] for r in righe[1:] if r]
''', [("dati.csv", "nome"), ("dati.csv", "eta")], [("dati.csv", "citta")])

EF("csv-gruppi", "Età media per città", "medio", "<p>Con il CSV <code>nome,citta,eta</code>, scrivi <code>eta_media(nome_file)</code> che restituisce un dizionario <code>città → età media</code> delle persone di quella città.</p>", '''
def eta_media(nome_file):
    gruppi = {}
    with open(nome_file) as f:
        next(f)
        for r in f:
            if r.strip():
                _, citta, eta = r.strip().split(',')
                gruppi.setdefault(citta, []).append(int(eta))
    return {c: sum(e) / len(e) for c, e in gruppi.items()}
''', ["dati.csv"], [])

EF("csv-dizionari", "CSV come lista di dizionari", "medio", "<p>Scrivi <code>leggi_csv(nome)</code> che restituisce una lista di dizionari, uno per riga dopo l'intestazione, con le chiavi prese dall'intestazione e i valori come stringhe.</p>", '''
def leggi_csv(nome):
    with open(nome) as f:
        righe = f.read().splitlines()
    chiavi = righe[0].split(',')
    return [dict(zip(chiavi, r.split(','))) for r in righe[1:] if r]
''', ["dati.csv"], [])

EF("log", "Analisi del log", "facile", "<p>Ogni riga del file di log inizia con un livello (<code>INFO</code>, <code>WARNING</code>, <code>ERROR</code>, …). Scrivi <code>livelli(nome)</code> che restituisce un dizionario <code>livello → numero di righe</code>.</p>", '''
def livelli(nome):
    conta = {}
    with open(nome) as f:
        for r in f:
            if r.strip():
                lv = r.split()[0]
                conta[lv] = conta.get(lv, 0) + 1
    return conta
''', ["log.txt", "vuoto.txt"], [])

EF("config", "File di configurazione", "medio", "<p>Scrivi <code>leggi_config(nome)</code>: ogni riga utile è <code>chiave = valore</code> (gli spazi attorno a <code>=</code> sono facoltativi); ignora righe vuote e commenti (che iniziano con <code>#</code>). Restituisci un dizionario di stringhe.</p>", '''
def leggi_config(nome):
    cfg = {}
    with open(nome) as f:
        for r in f:
            r = r.strip()
            if r and not r.startswith('#'):
                k, v = r.split('=', 1)
                cfg[k.strip()] = v.strip()
    return cfg
''', ["config.txt", "vuoto.txt"], [])

EF("matrice-file", "Matrice da file", "facile", "<p>Scrivi <code>leggi_matrice(nome)</code>: ogni riga del file contiene interi separati da spazi. Restituisci la matrice come lista di liste di <code>int</code> (ignorando righe vuote).</p>", '''
def leggi_matrice(nome):
    with open(nome) as f:
        return [[int(x) for x in r.split()] for r in f if r.strip()]
''', ["matrice.txt", "vuoto.txt"], [])

EF("parole-uniche", "Parole distinte", "facile", "<p>Scrivi <code>vocabolario(nome)</code> che restituisce la lista <b>ordinata</b> delle parole distinte del file, in minuscolo e senza i segni <code>.,;:!?</code> attaccati alle parole.</p>", '''
def vocabolario(nome):
    with open(nome) as f:
        return sorted({w.strip('.,;:!?').lower() for w in f.read().split()} - {''})
''', ["poesia.txt", "vuoto.txt"], ["log.txt"])

EF("righe-duplicate", "Righe ripetute", "facile", "<p>Scrivi <code>duplicate(nome)</code> che restituisce la lista delle righe (senza a capo) che compaiono più di una volta nel file, ciascuna una sola volta, nell'ordine della prima comparsa.</p>", '''
def duplicate(nome):
    with open(nome) as f:
        righe = f.read().splitlines()
    out = []
    for r in righe:
        if righe.count(r) > 1 and r not in out:
            out.append(r)
    return out
''', ["righe.txt", "poesia.txt"], ["vuoto.txt"])

EF("iniziali-file", "Parole per iniziale", "medio", "<p>Scrivi <code>per_iniziale(nome)</code> che restituisce un dizionario <code>lettera iniziale (minuscola) → numero di parole</code> del file che iniziano con quella lettera (solo parole che iniziano con una lettera).</p>", '''
def per_iniziale(nome):
    conta = {}
    with open(nome) as f:
        for w in f.read().lower().split():
            if w[0].isalpha():
                conta[w[0]] = conta.get(w[0], 0) + 1
    return conta
''', ["poesia.txt", "vuoto.txt"], ["log.txt"])

# ---------------------------------------------------------------- scrittura
def W(id, title, diff, text, ref, calls):
    vis = [F(setup=s, code=c) for s, c in calls[:2]]
    hid = [F(setup=s, code=c) for s, c in calls[2:]]
    E(id, title, diff, text, ref, vis, hid)


W("copia-maiuscolo", "Copia in maiuscolo", "facile", "<p>Scrivi <code>maiuscolo(src, dst)</code> che crea il file <code>dst</code> con lo stesso contenuto di <code>src</code> ma tutto in maiuscolo.</p>", '''
def maiuscolo(src, dst):
    with open(src) as f, open(dst, 'w') as g:
        g.write(f.read().upper())
''', [("maiuscolo('poesia.txt', 'out.txt')", "open('out.txt').read()"), ("maiuscolo('vuoto.txt', 'out.txt')", "open('out.txt').read()"),
      ("maiuscolo('log.txt', 'x.txt')", "open('x.txt').read()")])

W("numera", "Numera le righe", "facile", "<p>Scrivi <code>numera(src, dst)</code> che scrive in <code>dst</code> ogni riga di <code>src</code> preceduta dal suo numero (da 1), un punto e uno spazio: <code>'1. testo'</code>. Ogni riga termina con un a capo.</p>", '''
def numera(src, dst):
    with open(src) as f:
        righe = f.read().splitlines()
    with open(dst, 'w') as g:
        for i, r in enumerate(righe, 1):
            g.write(f'{i}. {r}\\n')
''', [("numera('poesia.txt', 'o.txt')", "open('o.txt').read()"), ("numera('vuoto.txt', 'o.txt')", "open('o.txt').read()"),
      ("numera('righe.txt', 'o.txt')", "open('o.txt').readlines()")])

W("senza-vuote", "Togli le righe vuote", "facile", "<p>Scrivi <code>compatta(src, dst)</code> che copia in <code>dst</code> solo le righe di <code>src</code> che non sono vuote (o fatte solo di spazi), e restituisce quante righe ha scritto.</p>", '''
def compatta(src, dst):
    n = 0
    with open(src) as f, open(dst, 'w') as g:
        for r in f:
            if r.strip():
                g.write(r)
                n += 1
    return n
''', [("n = compatta('poesia.txt', 'o.txt')", "(n, open('o.txt').read())"), ("n = compatta('vuoto.txt', 'o.txt')", "(n, open('o.txt').read())"),
      ("n = compatta('numeri.txt', 'o.txt')", "(n, open('o.txt').read())")])

W("inverti-righe", "Righe al contrario", "facile", "<p>Scrivi <code>capovolgi(src, dst)</code> che scrive in <code>dst</code> le righe di <code>src</code> in ordine inverso (ogni riga terminata da un a capo).</p>", '''
def capovolgi(src, dst):
    with open(src) as f:
        righe = f.read().splitlines()
    with open(dst, 'w') as g:
        for r in reversed(righe):
            g.write(r + '\\n')
''', [("capovolgi('righe.txt', 'o.txt')", "open('o.txt').read()"), ("capovolgi('vuoto.txt', 'o.txt')", "open('o.txt').read()"),
      ("capovolgi('poesia.txt', 'o.txt')", "open('o.txt').read()")])

W("somme-righe-file", "Somma per riga", "medio", "<p>Scrivi <code>somme(src, dst)</code>: <code>src</code> contiene righe di interi separati da spazi. Scrivi in <code>dst</code>, per ogni riga, la somma dei suoi numeri (una per riga, con a capo).</p>", '''
def somme(src, dst):
    with open(src) as f, open(dst, 'w') as g:
        for r in f:
            if r.strip():
                g.write(str(sum(int(x) for x in r.split())) + '\\n')
''', [("somme('matrice.txt', 'o.txt')", "open('o.txt').read()"), ("somme('vuoto.txt', 'o.txt')", "open('o.txt').read()"),
      ("open('m.txt', 'w').write('5\\n-1 1\\n')\nsomme('m.txt', 'o.txt')", "open('o.txt').read()")])

W("accoda", "Aggiungi in fondo", "facile", "<p>Scrivi <code>accoda(nome, riga)</code> che aggiunge <code>riga</code> (seguita da un a capo) <b>in fondo</b> al file senza cancellarne il contenuto (modalità <code>'a'</code>).</p>", '''
def accoda(nome, riga):
    with open(nome, 'a') as f:
        f.write(riga + '\\n')
''', [("accoda('righe.txt', 'quattro')", "open('righe.txt').read()"), ("accoda('nuovo.txt', 'prima')\naccoda('nuovo.txt', 'seconda')", "open('nuovo.txt').read()"),
      ("accoda('vuoto.txt', '')", "open('vuoto.txt').read()")])

W("unisci", "Unisci due file", "facile", "<p>Scrivi <code>unisci(a, b, dst)</code> che scrive in <code>dst</code> le righe di <code>a</code> alternate a quelle di <code>b</code> (prima di <code>a</code>); quando un file finisce, si continua con le righe rimaste dell'altro. Ogni riga termina con un a capo.</p>", '''
def unisci(a, b, dst):
    with open(a) as f:
        ra = f.read().splitlines()
    with open(b) as f:
        rb = f.read().splitlines()
    with open(dst, 'w') as g:
        for i in range(max(len(ra), len(rb))):
            for righe in (ra, rb):
                if i < len(righe):
                    g.write(righe[i] + '\\n')
''', [("unisci('righe.txt', 'matrice.txt', 'o.txt')", "open('o.txt').read()"), ("unisci('vuoto.txt', 'matrice.txt', 'o.txt')", "open('o.txt').read()"),
      ("unisci('poesia.txt', 'vuoto.txt', 'o.txt')", "open('o.txt').read()")])

W("report", "Scrivi un report", "medio", "<p>Scrivi <code>report(src, dst)</code>: <code>src</code> ha righe <code>nome voto</code>. Scrivi in <code>dst</code> una riga per studente, in ordine alfabetico, nel formato <code>'Nome: media'</code> con la media a due decimali (<code>f'{media:.2f}'</code>).</p>", '''
def report(src, dst):
    voti = {}
    with open(src) as f:
        for r in f:
            if r.strip():
                n, v = r.split()
                voti.setdefault(n, []).append(int(v))
    with open(dst, 'w') as g:
        for n in sorted(voti):
            g.write(f'{n}: {sum(voti[n]) / len(voti[n]):.2f}\\n')
''', [("report('voti.txt', 'r.txt')", "open('r.txt').read()"), ("report('vuoto.txt', 'r.txt')", "open('r.txt').read()"),
      ("open('v.txt', 'w').write('Zed 18\\nAl 19\\nZed 30\\n')\nreport('v.txt', 'r.txt')", "open('r.txt').read()")])

# ---------------------------------------------------------------- eccezioni
EF("somma-validi", "Ignora le righe sbagliate", "medio", "<p>Il file contiene un valore per riga, ma alcune righe non sono numeri. Scrivi <code>somma_valida(nome)</code> che restituisce la tupla <code>(somma dei numeri validi, numero di righe non valide)</code>, usando <code>try</code>/<code>except ValueError</code> attorno a <code>float</code>. Le righe vuote non contano come errori.</p>", '''
def somma_valida(nome):
    s, errori = 0.0, 0
    with open(nome) as f:
        for r in f:
            if not r.strip():
                continue
            try:
                s += float(r)
            except ValueError:
                errori += 1
    return s, errori
''', ["misto.txt", "numeri.txt"], ["poesia.txt", "vuoto.txt"])

EF("file-mancante", "Il file non c'è", "facile", "<p>Scrivi <code>righe_o_meno(nome)</code> che restituisce il numero di righe del file, oppure <code>-1</code> se il file non esiste (gestisci <code>FileNotFoundError</code>).</p>", '''
def righe_o_meno(nome):
    try:
        with open(nome) as f:
            return len(f.readlines())
    except FileNotFoundError:
        return -1
''', ["poesia.txt", "non_esiste.txt"], ["vuoto.txt", "x/y.txt"])

E("converti-interi", "Converti quel che puoi", "facile", "<p>Scrivi <code>converti(valori)</code> che riceve una lista di stringhe e restituisce la lista degli interi che si riescono a convertire con <code>int</code>, saltando le altre (usa <code>try</code>/<code>except</code>).</p>", '''
def converti(valori):
    out = []
    for v in valori:
        try:
            out.append(int(v))
        except ValueError:
            pass
    return out
''', ts((["1", "due", "3", " 4 ", "5.0"],), ([],), (["x"],)), ts((["-7", "+8", "0x10", ""],),))

E("divisione-sicura", "Divisione sicura", "facile", "<p>Scrivi <code>dividi(a, b)</code> che restituisce <code>a / b</code>, oppure <code>None</code> se <code>b</code> è zero (gestisci <code>ZeroDivisionError</code> con <code>try</code>).</p>", '''
def dividi(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
''', ts((6, 3), (1, 0), (0, 5)), ts((-9, 2), (0, 0)))

E("elemento-sicuro", "Indice sicuro", "facile", "<p>Scrivi <code>elemento(lista, i, default)</code> che restituisce <code>lista[i]</code>, oppure <code>default</code> se l'indice non esiste (gestisci <code>IndexError</code>).</p>", '''
def elemento(lista, i, default):
    try:
        return lista[i]
    except IndexError:
        return default
''', ts(([1, 2, 3], 1, 0), ([1, 2, 3], 5, "x"), ([], 0, None)), ts(([1, 2, 3], -1, 0), ([1, 2, 3], -4, 0)))

E("chiave-sicura", "Chiave sicura", "facile", "<p>Scrivi <code>valore(d, k)</code> che restituisce <code>d[k]</code> e, se la chiave manca, intercetta <code>KeyError</code> e restituisce la stringa <code>'manca ' + str(k)</code>.</p>", '''
def valore(d, k):
    try:
        return d[k]
    except KeyError:
        return 'manca ' + str(k)
''', ts(({"a": 1}, "a"), ({"a": 1}, "b"), ({}, 3)), ts(({1: None}, 1),))

E("solleva-eta", "Solleva un'eccezione", "facile", "<p>Scrivi <code>controlla_eta(eta)</code> che restituisce <code>eta</code> se è un intero tra 0 e 150, altrimenti solleva <code>ValueError</code> con un messaggio a scelta.</p>", '''
def controlla_eta(eta):
    if not 0 <= eta <= 150:
        raise ValueError('età non valida: ' + str(eta))
    return eta
''', ts(30, 0, T(-1)), ts(150, 151, 1000))

E("radice-err", "Radice con errore", "facile", "<p>Scrivi <code>radice(x)</code> che restituisce <code>x ** 0.5</code> per <code>x ≥ 0</code> e solleva <code>ValueError</code> per i negativi.</p>", '''
def radice(x):
    if x < 0:
        raise ValueError('numero negativo')
    return x ** 0.5
''', ts(9, 0, -4), ts(2, -0.1))

E("tipo-err", "Errore di tipo", "medio", "<p>Scrivi <code>somma_lista(l)</code> che restituisce la somma degli elementi; se un elemento non è un numero (<code>int</code> o <code>float</code>, ma non <code>bool</code>), solleva <code>TypeError</code>.</p>", '''
def somma_lista(l):
    s = 0
    for x in l:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError('non è un numero: ' + repr(x))
        s += x
    return s
''', ts(([1, 2.5],), ([1, "2"],), ([],)), ts(([True],), ([None],), ([-1, -1],)))

E("leggi-intero", "Leggi un intero valido", "medio", "<p>Scrivi <code>primo_valido(risposte, lo, hi)</code>: <code>risposte</code> simula ciò che l'utente digita, una stringa per tentativo. Restituisci il primo valore che è un intero compreso tra <code>lo</code> e <code>hi</code>; se nessun tentativo è valido solleva <code>ValueError</code>.</p>", '''
def primo_valido(risposte, lo, hi):
    for r in risposte:
        try:
            n = int(r)
        except ValueError:
            continue
        if lo <= n <= hi:
            return n
    raise ValueError('nessun valore valido')
''', ts((["abc", "50", "7"], 1, 10), (["3"], 1, 5), ([], 0, 1)), ts((["-1", "x", "11"], 0, 10), (["0"], 0, 0)))

E("finally", "Tracciare con finally", "medio", "<p>Scrivi <code>esegui(f, log)</code> che chiama <code>f()</code> e restituisce il suo risultato; se <code>f</code> solleva un'eccezione restituisci <code>None</code>. <b>In ogni caso</b> (con <code>finally</code>) aggiungi la stringa <code>'fatto'</code> alla lista <code>log</code>.</p>", '''
def esegui(f, log):
    try:
        return f()
    except Exception:
        return None
    finally:
        log.append('fatto')
''', [T(setup="log = []\nr = esegui(lambda: 42, log)", code="(r, log)"), T(setup="log = []\nr = esegui(lambda: 1 / 0, log)", code="(r, log)"), T(setup="log = ['x']\nesegui(lambda: int('a'), log)", code="log")],
  [T(setup="log = []\nesegui(list, log)\nesegui(dict, log)", code="log")])

C("c07-eccezione-propria", "Un'eccezione tutta tua", CH, "difficile",
  "<p>Definisci la classe <code>SaldoInsufficiente</code> che eredita da <code>Exception</code>, e la funzione <code>preleva(saldo, importo)</code> che restituisce il nuovo saldo, oppure solleva <code>SaldoInsufficiente</code> se l'importo supera il saldo (e <code>ValueError</code> se l'importo è negativo).</p>", '''
class SaldoInsufficiente(Exception):
    pass

def preleva(saldo, importo):
    if importo < 0:
        raise ValueError('importo negativo')
    if importo > saldo:
        raise SaldoInsufficiente(f'mancano {importo - saldo}')
    return saldo - importo
''', [T(code="preleva(100, 30)"), T(code="preleva(10, -1)"), T(setup="try:\n    preleva(10, 20)\n    esito = 'nessun errore'\nexcept SaldoInsufficiente:\n    esito = 'insufficiente'", code="esito")],
  [T(code="issubclass(SaldoInsufficiente, Exception)"), T(code="preleva(5, 5)")], fn="preleva",
  starter="class SaldoInsufficiente(Exception):\n    pass\n\n\ndef preleva(saldo, importo):\n    # scrivi qui la tua soluzione\n    pass\n")

E("valida-email", "Valida o solleva", "medio", "<p>Scrivi <code>valida(email)</code> che restituisce l'email in minuscolo se contiene <b>esattamente una</b> <code>@</code> con almeno un carattere prima, e dopo la <code>@</code> almeno un punto non in prima né in ultima posizione; altrimenti solleva <code>ValueError</code>.</p>", '''
def valida(email):
    parti = email.split('@')
    if len(parti) != 2 or not parti[0]:
        raise ValueError(email)
    dom = parti[1]
    if '.' not in dom[1:-1]:
        raise ValueError(email)
    return email.lower()
''', ts("Ada@Uni.IT", "senza-chiocciola.it", "a@b@c.it"), ts("@uni.it", "a@.it", "a@uni.", "x@y.zz"))

E("riprova", "Riprova fino a 3 volte", "difficile", "<p>Scrivi <code>riprova(f, volte=3)</code> che chiama <code>f()</code> fino a <code>volte</code> tentativi: appena una chiamata riesce restituisce il risultato; se tutti i tentativi sollevano un'eccezione, <b>rilancia</b> l'ultima eccezione.</p>", '''
def riprova(f, volte=3):
    for i in range(volte):
        try:
            return f()
        except Exception:
            if i == volte - 1:
                raise
''', [T(setup="it = iter([1, 2])\ndef f():\n    x = next(it)\n    if x < 2:\n        raise ValueError(x)\n    return x", code="riprova(f)"),
      T(setup="def f():\n    raise KeyError('k')", code="riprova(f)"), T(code="riprova(lambda: 'ok')")],
  [T(setup="n = []\ndef f():\n    n.append(1)\n    raise ValueError\ntry:\n    riprova(f, 5)\nexcept ValueError:\n    pass", code="len(n)")])

E("parse-data", "Data o errore", "medio", "<p>Scrivi <code>leggi_data(s)</code> che riceve <code>'GG/MM/AAAA'</code> e restituisce la tupla di interi <code>(g, m, a)</code>. Se il formato è sbagliato o i numeri non sono validi (mese 1–12, giorno 1–31), solleva <code>ValueError</code>.</p>", '''
def leggi_data(s):
    parti = s.split('/')
    if len(parti) != 3:
        raise ValueError(s)
    g, m, a = (int(p) for p in parti)
    if not (1 <= m <= 12 and 1 <= g <= 31):
        raise ValueError(s)
    return g, m, a
''', ts("01/11/2026", "1-11-2026", "31/13/2020"), ts("aa/bb/cccc", "5/5/5", "0/1/2000"))

# Programmi completi, capitoli 6-11: liste lette da una riga, file (con i file nella cartella di lavoro),
# dizionari e insiemi, una classe usata dal programma, ricorsione. Lo stile dei file è quello delle prove di laboratorio.
from build import P, rng
from sfide.p_programmi_a import prog, casi, IN

RIGA = [("riga", "Numeri separati da spazi", None)]
LEGGI = "lista = [int(x) for x in riga.split()]\n"


def numeri(r, lo=-20, hi=50, n=(2, 9)):
    return " ".join(str(r.randint(lo, hi)) for _ in range(r.randint(*n)))


# ---------------------------------------------------------------- capitolo 6: liste
LISTE = [
    ("ordina", "In ordine crescente", "i numeri in ordine crescente, separati da spazi", 'print(" ".join(map(str, sorted(lista))))', "facile"),
    ("ordina-giu", "In ordine decrescente", "i numeri dal più grande al più piccolo", 'print(" ".join(map(str, sorted(lista, reverse=True))))', "facile"),
    ("senza-doppioni", "Senza doppioni", "i numeri senza ripetizioni, nell'ordine in cui compaiono la prima volta", 'visti = []\nfor x in lista:\n    if x not in visti:\n        visti.append(x)\nprint(" ".join(map(str, visti)))', "facile"),
    ("secondo-massimo", "Il secondo più grande", "il secondo valore più grande tra quelli distinti (<code>Secondo: 8</code>), oppure <code>Non esiste</code>", 'd = sorted(set(lista))\nif len(d) >= 2:\n    print(f"Secondo: {d[-2]}")\nelse:\n    print("Non esiste")', "medio"),
    ("posizione-max", "Dov'è il massimo", "il massimo e le posizioni (da 0) in cui compare: <code>Massimo 9 in posizione 2 5</code> (se la lista è vuota, <code>Lista vuota</code>)", 'if lista:\n    m = max(lista)\n    pos = [str(i) for i, x in enumerate(lista) if x == m]\n    print(f"Massimo {m} in posizione {\' \'.join(pos)}")\nelse:\n    print("Lista vuota")', "medio"),
    ("somme-cumulative", "Somme cumulative", "le somme parziali: il primo, il primo più il secondo, e così via", 's = 0\nout = []\nfor x in lista:\n    s += x\n    out.append(str(s))\nprint(" ".join(out))', "facile"),
    ("sopra-media", "Sopra la media", "la media con due decimali e poi i valori maggiori della media (<code>Media: 4.50</code>, <code>Sopra: 6 9</code>); con la lista vuota <code>Lista vuota</code>", 'if lista:\n    media = sum(lista) / len(lista)\n    print(f"Media: {media:.2f}")\n    print("Sopra:", " ".join(str(x) for x in lista if x > media))\nelse:\n    print("Lista vuota")', "medio"),
    ("differenze", "Differenze consecutive", "le differenze tra ogni numero e il precedente", 'print(" ".join(str(lista[i] - lista[i - 1]) for i in range(1, len(lista))))', "medio"),
    ("inverti-lista", "Al contrario senza reverse", "i numeri in ordine inverso, costruendo la nuova lista con un ciclo (senza reverse, reversed né [::-1])", 'out = []\nfor i in range(len(lista) - 1, -1, -1):\n    out.append(lista[i])\nprint(" ".join(map(str, out)))', "facile"),
    ("pari-dispari-lista", "Prima i pari", "prima i pari e poi i dispari, ognuno nell'ordine originale", 'pari = [x for x in lista if x % 2 == 0]\ndispari = [x for x in lista if x % 2 != 0]\nprint(" ".join(map(str, pari + dispari)))', "facile"),
    ("mediana", "La mediana", "la mediana con un decimale (<code>Mediana: 4.5</code>); con la lista vuota <code>Lista vuota</code>", 'v = sorted(lista)\nn = len(v)\nif n == 0:\n    print("Lista vuota")\nelif n % 2 == 1:\n    print(f"Mediana: {v[n // 2]:.1f}")\nelse:\n    print(f"Mediana: {(v[n // 2 - 1] + v[n // 2]) / 2:.1f}")', "medio"),
    ("moda", "Il valore più frequente", "il valore che compare più volte e quante volte (<code>3 compare 4 volte</code>); a parità vince il più piccolo; con la lista vuota <code>Lista vuota</code>", 'if lista:\n    best = min(lista, key=lambda x: (-lista.count(x), x))\n    print(f"{best} compare {lista.count(best)} volte")\nelse:\n    print("Lista vuota")', "medio"),
    ("intervallo", "Minimo, massimo e ampiezza", "su tre righe il minimo, il massimo e la loro differenza, senza usare min e max (con la lista vuota <code>Lista vuota</code>)", 'if lista:\n    lo = hi = lista[0]\n    for x in lista:\n        if x < lo:\n            lo = x\n        if x > hi:\n            hi = x\n    print(f"Minimo: {lo}")\n    print(f"Massimo: {hi}")\n    print(f"Ampiezza: {hi - lo}")\nelse:\n    print("Lista vuota")', "facile"),
    ("conta-segni", "Positivi, negativi e zeri", "quanti sono i positivi, i negativi e gli zeri su una riga: <code>3 2 1</code>", 'print(sum(1 for x in lista if x > 0), sum(1 for x in lista if x < 0), lista.count(0))', "facile"),
    ("top3", "I tre più grandi", "i tre valori più grandi in ordine decrescente (o tutti, se sono meno di tre)", 'print(" ".join(map(str, sorted(lista, reverse=True)[:3])))', "facile"),
    ("crescente", "È in ordine?", "<code>crescente</code> se ogni numero è maggiore o uguale al precedente, altrimenti <code>non ordinata</code> e la prima posizione dove l'ordine si rompe: <code>non ordinata dalla posizione 3</code>", 'for i in range(1, len(lista)):\n    if lista[i] < lista[i - 1]:\n        print(f"non ordinata dalla posizione {i}")\n        break\nelse:\n    print("crescente")', "medio"),
    ("raggruppa-segno", "Le sequenze dello stesso segno", "la lunghezza della sequenza più lunga di numeri consecutivi positivi: <code>Sequenza: 4</code>", 'best = cur = 0\nfor x in lista:\n    if x > 0:\n        cur += 1\n        best = max(best, cur)\n    else:\n        cur = 0\nprint(f"Sequenza: {best}")', "medio"),
]
for slug, title, out, body, d in LISTE:
    prog(f"lista-{slug}", title, 6, d, f"<p>Scrivi un programma che legge una riga di numeri interi separati da spazi e stampa {out}.</p>",
         RIGA, LEGGI + body, lambda r: [numeri(r)])

# due input: la lista e un valore
LISTE2 = [
    ("conta-x", "Quante volte c'è", "un numero x", "quante volte x compare: <code>x compare 2 volte</code>", 'print(f"x compare {lista.count(x)} volte")'),
    ("togli-x", "Togliere un valore", "un numero x", "la lista senza nessuna occorrenza di x (se non resta niente, <code>Lista vuota</code>)", 'resto = [v for v in lista if v != x]\nif resto:\n    print(" ".join(map(str, resto)))\nelse:\n    print("Lista vuota")'),
    ("ruota", "Rotazione a destra", "un intero k ≥ 0", "la lista ruotata di k posti verso destra (l'ultimo elemento diventa il primo, k volte)", 'if lista:\n    k = x % len(lista)\n    lista = lista[-k:] + lista[:-k] if k else lista\nprint(" ".join(map(str, lista)))'),
    ("coppie-somma", "Coppie con somma x", "un numero x", "tutte le coppie di posizioni i &lt; j con lista[i] + lista[j] == x, una per riga come <code>0 3</code> (se non ce ne sono, <code>Nessuna coppia</code>)", 'trovate = 0\nfor i in range(len(lista)):\n    for j in range(i + 1, len(lista)):\n        if lista[i] + lista[j] == x:\n            print(i, j)\n            trovate += 1\nif trovate == 0:\n    print("Nessuna coppia")'),
    ("cerca", "Ricerca lineare", "un numero x", "la prima posizione di x (<code>Trovato in posizione 4</code>) oppure <code>Non trovato</code>, cercando con un ciclo", 'pos = -1\nfor i in range(len(lista)):\n    if lista[i] == x:\n        pos = i\n        break\nif pos >= 0:\n    print(f"Trovato in posizione {pos}")\nelse:\n    print("Non trovato")'),
]
for slug, title, cosa2, out, body in LISTE2:
    prog(f"lista-{slug}", title, 6, "medio", f"<p>Scrivi un programma che legge una riga di numeri interi separati da spazi, poi {cosa2}, e stampa {out}.</p>",
         RIGA + [("x", "x", IN)], LEGGI + body, lambda r: (lambda l: [" ".join(map(str, l)), r.choice(l + [99]) if l else 3])([r.randint(0, 9) for _ in range(r.randint(0, 8))]))

prog("unisci-ordinate", "Fondere due liste ordinate", 6, "difficile",
     "<p>Scrivi un programma che legge due righe di numeri già in ordine crescente e stampa un'unica lista ordinata, costruita con la fusione (due indici che avanzano), senza usare sort o sorted.</p>",
     [("r1", "Prima lista", None), ("r2", "Seconda lista", None)],
     'a = [int(x) for x in r1.split()]\nb = [int(x) for x in r2.split()]\ni = j = 0\nout = []\nwhile i < len(a) and j < len(b):\n    if a[i] <= b[j]:\n        out.append(a[i])\n        i += 1\n    else:\n        out.append(b[j])\n        j += 1\nout += a[i:] + b[j:]\nprint(" ".join(map(str, out)))',
     lambda r: [" ".join(map(str, sorted(r.randint(0, 30) for _ in range(r.randint(0, 6))))) for _ in range(2)])

# matrici
MAT = [
    ("somma-righe", "Somma di ogni riga", "la somma di ogni riga, una per riga", 'for riga in m:\n    print(sum(riga))'),
    ("somma-colonne", "Somma di ogni colonna", "la somma di ogni colonna sulla stessa riga separate da spazi", 'print(" ".join(str(sum(r[j] for r in m)) for j in range(len(m[0]))))'),
    ("trasposta", "La trasposta", "la matrice trasposta, una riga per riga con i numeri separati da spazi", 'for j in range(len(m[0])):\n    print(" ".join(str(r[j]) for r in m))'),
    ("max-matrice", "Il massimo della matrice", "il valore più grande e la sua posizione (riga e colonna, da 0) come <code>Massimo 9 in (1, 2)</code>; se è ripetuto conta il primo", 'best = (m[0][0], 0, 0)\nfor i, r in enumerate(m):\n    for j, v in enumerate(r):\n        if v > best[0]:\n            best = (v, i, j)\nprint(f"Massimo {best[0]} in ({best[1]}, {best[2]})")'),
]
for slug, title, out, body in MAT:
    prog(f"mat-{slug}", title, 6, "medio",
         f"<p>Scrivi un programma che legge il numero di righe n, poi n righe di numeri interi separati da spazi (tutte della stessa lunghezza), e stampa {out}.</p>",
         [("n", "Righe", IN)], 'm = [[int(x) for x in input("Riga: ").split()] for _ in range(n)]\n' + body,
         lambda r: (lambda n, c: [n] + [" ".join(str(r.randint(-9, 9)) for _ in range(c)) for _ in range(n)])(r.randint(1, 4), r.randint(1, 4)))

# parole
FR = ["il gatto e la volpe", "oggi studio python e domani studio ancora python", "la sapienza universita di roma", "uno due tre quattro cinque sei", "mela pera mela uva pera mela"]
PAROLE6 = [
    ("parole-ordine", "Parole in ordine alfabetico", "le parole in ordine alfabetico separate da spazi", 'print(" ".join(sorted(frase.split())))'),
    ("parole-lunghezza", "Parole per lunghezza", "le parole ordinate dalla più corta alla più lunga (a parità, nell'ordine originale)", 'print(" ".join(sorted(frase.split(), key=len)))'),
    ("parole-lunghe", "Solo le parole lunghe", "solo le parole con più di 4 lettere, una per riga (se non ce ne sono, <code>Nessuna</code>)", 'lunghe = [p for p in frase.split() if len(p) > 4]\nif lunghe:\n    for p in lunghe:\n        print(p)\nelse:\n    print("Nessuna")'),
    ("capitalizza", "Ogni parola con la maiuscola", "la frase con l'iniziale di ogni parola maiuscola, senza usare title()", 'print(" ".join(p[0].upper() + p[1:] for p in frase.split()))'),
]
for slug, title, out, body in PAROLE6:
    prog(slug, title, 6, "facile", f"<p>Scrivi un programma che legge una frase e stampa {out}.</p>", [("frase", "Frase", None)], body, lambda r: [r.choice(FR)])

# ---------------------------------------------------------------- capitolo 7: file (come nelle prove di laboratorio)
TESTO = "Nel mezzo del cammin di nostra vita\nmi ritrovai per una selva oscura\nche la diritta via era smarrita.\n\nAhi quanto a dir qual era e cosa dura\n"
NUMERI = "12\n7\n-3\n40\n8\n15\n"
VOTI = "nome,voto\nAnna,28\nBruno,24\nCarla,30\nDario,18\nElena,27\n"
VENDITE = "citta;prodotto;pezzi\nRoma;penne;12\nMilano;quaderni;5\nRoma;quaderni;7\nTorino;penne;3\nMilano;penne;9\n"
FILES = {"divina.txt": TESTO, "numeri.txt": NUMERI, "voti.csv": VOTI, "vendite.csv": VENDITE, "vuoto.txt": ""}
FILE7 = [
    ("conta-file", "Righe, parole e caratteri", "divina.txt", "quante righe, parole e caratteri contiene (come il comando wc), su tre righe: <code>Righe: 5</code>, <code>Parole: 30</code>, <code>Caratteri: 140</code>",
     'with open(nome) as f:\n    testo = f.read()\nprint(f"Righe: {len(testo.splitlines())}")\nprint(f"Parole: {len(testo.split())}")\nprint(f"Caratteri: {len(testo)}")', "facile"),
    ("somma-file", "Somma dei numeri del file", "numeri.txt", "la somma e la media (due decimali) dei numeri, uno per riga: <code>Somma: 79</code> e <code>Media: 13.17</code> (con il file vuoto, <code>File vuoto</code>)",
     'with open(nome) as f:\n    valori = [int(r) for r in f if r.strip()]\nif valori:\n    print(f"Somma: {sum(valori)}")\n    print(f"Media: {sum(valori) / len(valori):.2f}")\nelse:\n    print("File vuoto")', "facile"),
    ("media-voti-csv", "La media dei voti", "voti.csv", "la media dei voti con due decimali e lo studente con il voto più alto (prima riga di intestazione da saltare): <code>Media: 25.40</code>, <code>Migliore: Carla (30)</code>",
     'with open(nome) as f:\n    f.readline()\n    dati = []\n    for riga in f:\n        n, v = riga.strip().split(",")\n        dati.append((n, int(v)))\nprint(f"Media: {sum(v for _, v in dati) / len(dati):.2f}")\nbest = max(dati, key=lambda d: d[1])\nprint(f"Migliore: {best[0]} ({best[1]})")', "medio"),
    ("riga-lunga", "La riga più lunga", "divina.txt", "il numero (da 1) e il testo della riga più lunga: <code>2: mi ritrovai per una selva oscura</code>",
     'with open(nome) as f:\n    righe = f.read().splitlines()\nbest = max(range(len(righe)), key=lambda i: len(righe[i]))\nprint(f"{best + 1}: {righe[best]}")', "facile"),
    ("numera", "Numerare le righe", "divina.txt", "ogni riga preceduta dal suo numero e da due punti (<code>1: Nel mezzo…</code>), saltando le righe vuote ma contandole",
     'with open(nome) as f:\n    for i, riga in enumerate(f, 1):\n        if riga.strip():\n            print(f"{i}: {riga.rstrip()}")', "facile"),
    ("vendite", "Vendite per città", "vendite.csv", "il totale dei pezzi venduti per ogni città, in ordine alfabetico: <code>Milano: 14</code> (il separatore è il punto e virgola)",
     'tot = {}\nwith open(nome) as f:\n    f.readline()\n    for riga in f:\n        citta, _, pezzi = riga.strip().split(";")\n        tot[citta] = tot.get(citta, 0) + int(pezzi)\nfor c in sorted(tot):\n    print(f"{c}: {tot[c]}")', "medio"),
]
for slug, title, default, out, body, d in FILE7:
    prog(slug, title, 7, d,
         f"<p>Scrivi un programma che legge il nome di un file (per esempio <code>{default}</code>, già nella cartella) e stampa {out}. "
         "Se il file non esiste stampa <code>File non trovato</code>, gestendo l'eccezione <code>FileNotFoundError</code>.</p>",
         [("nome", "Nome del file", None)], "try:\n" + "".join("    " + l + "\n" for l in body.split("\n")) + 'except FileNotFoundError:\n    print("File non trovato")',
         lambda r, df=default: [r.choice([df, df, "manca.txt"]) if df != "numeri.txt" else r.choice(["numeri.txt", "vuoto.txt", "manca.txt"])], files=FILES,
         extra=[[default]])

prog("cerca-parola", "Cercare una parola nel file", 7, "medio",
     "<p>Scrivi un programma che legge il nome di un file e una parola, e stampa le righe (con il loro numero, da 1) che contengono la parola senza distinguere maiuscole e minuscole: <code>3: che la diritta via era smarrita.</code>. "
     "Alla fine stampa <code>Trovata in 2 righe</code>. Se il file non esiste stampa <code>File non trovato</code>.</p>",
     [("nome", "File", None), ("parola", "Parola", None)],
     'try:\n    trovate = 0\n    with open(nome) as f:\n        for i, riga in enumerate(f, 1):\n            if parola.lower() in riga.lower():\n                print(f"{i}: {riga.rstrip()}")\n                trovate += 1\n    print(f"Trovata in {trovate} righe")\nexcept FileNotFoundError:\n    print("File non trovato")',
     lambda r: [r.choice(["divina.txt", "manca.txt"]), r.choice(["era", "via", "nel", "oscura", "zebra"])], files=FILES)
prog("scrivi-file", "Scrivere un file e rileggerlo", 7, "medio",
     "<p>Scrivi un programma che legge il nome di un file nuovo, poi righe di testo finché non arriva una riga vuota, e le scrive nel file una per riga. Poi riapre il file e stampa <code>Scritte 3 righe</code> e il contenuto in maiuscolo.</p>",
     [("nome", "Nome del file", None)],
     'righe = []\nr = input("Riga: ")\nwhile r != "":\n    righe.append(r)\n    r = input("Riga: ")\nwith open(nome, "w") as f:\n    for x in righe:\n        f.write(x + "\\n")\nwith open(nome) as f:\n    contenuto = f.read()\nprint(f"Scritte {len(righe)} righe")\nprint(contenuto.upper(), end="")',
     lambda r: ["nuovo.txt"] + [r.choice(["prima riga", "ciao", "python", "fine del file"]) for _ in range(r.randint(0, 4))] + [""])

# ---------------------------------------------------------------- capitolo 8: dizionari e insiemi
DIZ = [
    ("frequenza-parole", "Quante volte ogni parola", "una frase", "ogni parola con il numero di volte che compare, in ordine alfabetico: <code>mela: 3</code>",
     'conta = {}\nfor p in frase.lower().split():\n    conta[p] = conta.get(p, 0) + 1\nfor p in sorted(conta):\n    print(f"{p}: {conta[p]}")', "facile"),
    ("frequenza-lettere", "Quante volte ogni lettera", "una frase", "ogni lettera (solo le lettere, minuscole) con il conteggio, dalla più frequente; a parità in ordine alfabetico: <code>a: 5</code>",
     'conta = {}\nfor c in frase.lower():\n    if c.isalpha():\n        conta[c] = conta.get(c, 0) + 1\nfor c in sorted(conta, key=lambda k: (-conta[k], k)):\n    print(f"{c}: {conta[c]}")', "medio"),
    ("parole-uniche", "Le parole diverse", "una frase", "quante parole diverse contiene (<code>Parole diverse: 4</code>) e, sulla riga dopo, le parole diverse in ordine alfabetico",
     'diverse = set(frase.lower().split())\nprint(f"Parole diverse: {len(diverse)}")\nprint(" ".join(sorted(diverse)))', "facile"),
]
for slug, title, cosa, out, body, d in DIZ:
    prog(slug, title, 8, d, f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", [("frase", "Frase", None)], body, lambda r: [r.choice(FR)])
prog("anagrammi", "Sono anagrammi?", 8, "facile",
     "<p>Scrivi un programma che legge due parole e stampa <code>anagrammi</code> se hanno esattamente le stesse lettere (senza maiuscole e spazi), altrimenti <code>non anagrammi</code>.</p>",
     [("a", "Prima", None), ("b", "Seconda", None)], 'if sorted(a.lower().replace(" ", "")) == sorted(b.lower().replace(" ", "")):\n    print("anagrammi")\nelse:\n    print("non anagrammi")',
     lambda r: r.choice([["Roma", "amor"], ["listen", "silent"], ["python", "typhon"], ["casa", "cassa"], ["algoritmo", "logaritmo"]]))
prog("lettere-comuni", "Lettere in comune", 8, "facile",
     "<p>Scrivi un programma che legge due parole e stampa, usando gli insiemi, le lettere che compaiono in entrambe in ordine alfabetico senza spazi (<code>Comuni: aor</code>) e quelle solo nella prima (<code>Solo nella prima: m</code>).</p>",
     [("a", "Prima", None), ("b", "Seconda", None)], 'A, B = set(a.lower()), set(b.lower())\nprint("Comuni: " + "".join(sorted(A & B)))\nprint("Solo nella prima: " + "".join(sorted(A - B)))',
     lambda r: [r.choice(["roma", "python", "insieme", "lista"]), r.choice(["amore", "pitone", "dizionario", "tupla"])])
prog("rubrica", "La rubrica", 8, "medio",
     "<p>Scrivi un programma che gestisce una rubrica con un dizionario. Legge comandi finché non arriva <code>fine</code>: "
     "<code>aggiungi</code> seguito da nome e numero (due righe), <code>cerca</code> seguito da un nome (stampa il numero, oppure <code>Mario non c'è</code>), <code>elenco</code> (stampa <code>nome: numero</code> in ordine alfabetico). "
     "Alla fine stampa <code>Contatti: 3</code>.</p>",
     [], 'rubrica = {}\ncmd = input("Comando: ")\nwhile cmd != "fine":\n    if cmd == "aggiungi":\n        nome = input("Nome: ")\n        rubrica[nome] = input("Numero: ")\n    elif cmd == "cerca":\n        nome = input("Nome: ")\n        if nome in rubrica:\n            print(rubrica[nome])\n        else:\n            print(f"{nome} non c\'è")\n    elif cmd == "elenco":\n        for nome in sorted(rubrica):\n            print(f"{nome}: {rubrica[nome]}")\n    cmd = input("Comando: ")\nprint(f"Contatti: {len(rubrica)}")',
     lambda r: [v for _ in range(r.randint(1, 5)) for v in r.choice([["aggiungi", r.choice(["Anna", "Bruno", "Carla"]), str(r.randint(3000000, 3999999))], ["cerca", r.choice(["Anna", "Dario"])], ["elenco"]])] + ["fine"])
prog("voti-studenti", "La media di ogni studente", 8, "medio",
     "<p>Scrivi un programma che legge righe del tipo <code>Anna 28</code> finché non arriva <code>fine</code>, e poi stampa per ogni studente, in ordine alfabetico, la media dei suoi voti con un decimale: <code>Anna: 27.5</code>.</p>",
     [], 'voti = {}\nriga = input("Studente e voto: ")\nwhile riga != "fine":\n    nome, v = riga.split()\n    voti.setdefault(nome, []).append(int(v))\n    riga = input("Studente e voto: ")\nfor nome in sorted(voti):\n    print(f"{nome}: {sum(voti[nome]) / len(voti[nome]):.1f}")',
     lambda r: [f"{r.choice(['Anna', 'Bruno', 'Carla'])} {r.randint(18, 30)}" for _ in range(r.randint(1, 7))] + ["fine"])
prog("elezioni", "Lo spoglio dei voti", 8, "medio",
     "<p>Scrivi un programma che legge un nome per riga (ogni riga è un voto) finché non arriva una riga vuota, e stampa i candidati con i voti dal più votato (a parità in ordine alfabetico), poi <code>Vince Anna</code> oppure <code>Nessun voto</code>.</p>",
     [], 'voti = {}\nnome = input("Voto: ")\nwhile nome != "":\n    voti[nome] = voti.get(nome, 0) + 1\n    nome = input("Voto: ")\nordine = sorted(voti, key=lambda k: (-voti[k], k))\nfor k in ordine:\n    print(f"{k}: {voti[k]}")\nif ordine:\n    print(f"Vince {ordine[0]}")\nelse:\n    print("Nessun voto")',
     lambda r: [r.choice(["Anna", "Bruno", "Carla"]) for _ in range(r.randint(0, 8))] + [""])
prog("traduttore", "Il piccolo traduttore", 8, "facile",
     "<p>Nel programma c'è un dizionario italiano → inglese: gatto → cat, cane → dog, casa → house, rosso → red, grande → big, il → the, un → a. "
     "Il programma legge una frase e la traduce parola per parola; le parole che non conosce restano tra parentesi quadre: <code>the cat [dorme]</code>.</p>",
     [("frase", "Frase", None)], 'diz = {"gatto": "cat", "cane": "dog", "casa": "house", "rosso": "red", "grande": "big", "il": "the", "un": "a"}\nprint(" ".join(diz.get(p, f"[{p}]") for p in frase.lower().split()))',
     lambda r: [r.choice(["il gatto rosso", "un cane grande dorme", "la casa grande", "il cane e il gatto"])])

# ---------------------------------------------------------------- capitolo 9: una classe usata dal programma
prog("classe-conto", "Il conto con una classe", 9, "difficile",
     "<p>Scrivi una classe <code>Conto</code> con il saldo che parte da 0 e i metodi <code>deposita(x)</code> e <code>preleva(x)</code> (che restituisce False se il saldo non basta). "
     "Il programma legge comandi come <code>+50</code> (deposito) e <code>-20</code> (prelievo) finché non arriva <code>fine</code>; per un prelievo rifiutato stampa <code>Rifiutato: -20</code>. Alla fine stampa <code>Saldo: 30</code>.</p>",
     [], 'class Conto:\n    def __init__(self):\n        self.saldo = 0\n\n    def deposita(self, x):\n        self.saldo += x\n\n    def preleva(self, x):\n        if x > self.saldo:\n            return False\n        self.saldo -= x\n        return True\n\n\nc = Conto()\ncmd = input("Operazione: ")\nwhile cmd != "fine":\n    x = int(cmd[1:])\n    if cmd[0] == "+":\n        c.deposita(x)\n    elif not c.preleva(x):\n        print(f"Rifiutato: {cmd}")\n    cmd = input("Operazione: ")\nprint(f"Saldo: {c.saldo}")',
     lambda r: [r.choice(["+", "-"]) + str(r.randint(1, 100)) for _ in range(r.randint(0, 6))] + ["fine"])
prog("classe-punti", "Punti e distanze", 9, "difficile",
     "<p>Scrivi una classe <code>Punto</code> con x, y e un metodo <code>distanza(altro)</code>. Il programma legge n e poi n punti come <code>3 4</code>, e stampa la coppia di punti più vicini e la loro distanza con due decimali: <code>(0, 0) (3, 4) 5.00</code> (a parità, la prima trovata).</p>",
     [("n", "Quanti punti", IN)],
     'import math\n\n\nclass Punto:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def distanza(self, altro):\n        return math.hypot(self.x - altro.x, self.y - altro.y)\n\n    def __str__(self):\n        return f"({self.x}, {self.y})"\n\n\npunti = []\nfor _ in range(n):\n    a, b = input("Punto: ").split()\n    punti.append(Punto(int(a), int(b)))\nbest = None\nfor i in range(len(punti)):\n    for j in range(i + 1, len(punti)):\n        d = punti[i].distanza(punti[j])\n        if best is None or d < best[0]:\n            best = (d, punti[i], punti[j])\nprint(f"{best[1]} {best[2]} {best[0]:.2f}")',
     lambda r: (lambda n: [n] + [f"{r.randint(-9, 9)} {r.randint(-9, 9)}" for _ in range(n)])(r.randint(2, 5)))

# ---------------------------------------------------------------- capitolo 11: ricorsione dentro un programma
RIC = [
    ("fatt", "Fattoriale ricorsivo", "n ≥ 0", "n! calcolato con una funzione ricorsiva: <code>6! = 720</code>", 'def fatt(n):\n    if n <= 1:\n        return 1\n    return n * fatt(n - 1)\n\n\nprint(f"{n}! = {fatt(n)}")', lambda r: [r.randint(0, 15)]),
    ("cifre", "Somma delle cifre ricorsiva", "un intero ≥ 0", "la somma delle cifre con una funzione ricorsiva: <code>Somma: 12</code>", 'def somma(n):\n    if n < 10:\n        return n\n    return n % 10 + somma(n // 10)\n\n\nprint(f"Somma: {somma(n)}")', lambda r: [r.randint(0, 10 ** 7)]),
    ("binario", "In binario, ricorsivamente", "un intero ≥ 0", "la sua rappresentazione binaria costruita con una funzione ricorsiva (senza bin): <code>13 in binario è 1101</code>", 'def binario(n):\n    if n < 2:\n        return str(n)\n    return binario(n // 2) + str(n % 2)\n\n\nprint(f"{n} in binario è {binario(n)}")', lambda r: [r.randint(0, 1000)]),
    ("hanoi", "Le torri di Hanoi", "il numero di dischi (da 1 a 4)", "le mosse per spostarli dal piolo A al piolo C, una per riga (<code>Sposta 1 da A a C</code>), e alla fine <code>Mosse: 7</code>",
     'def hanoi(k, da, a, via):\n    if k == 0:\n        return 0\n    m = hanoi(k - 1, da, via, a)\n    print(f"Sposta {k} da {da} a {a}")\n    return m + 1 + hanoi(k - 1, via, a, da)\n\n\nprint(f"Mosse: {hanoi(n, \'A\', \'C\', \'B\')}")', lambda r: [r.randint(1, 4)]),
]
for slug, title, cosa, out, body, gen in RIC:
    prog(f"ric-{slug}", title, 11, "medio", f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", [("n", "n", IN)], body, gen)

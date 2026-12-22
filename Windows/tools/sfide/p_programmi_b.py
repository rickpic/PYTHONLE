# Programmi completi, capitolo 4 (cicli) e i progetti del video: sentinelle, accumulatori,
# figure di asterischi, validazione dell'input, indovina il numero, carrello, banca, quiz, impiccato, cifrario.
from build import P, rng
from sfide.p_programmi_a import prog, casi, IN, FL

# ---------------------------------------------------------------- valori fino a una sentinella
# (slug, cosa stampa, inizializzazione, corpo del ciclo su x, dopo il ciclo)
OPS = [
    ("somma", "la somma", "s = 0", "s += x", 'print(f"Somma: {s}")'),
    ("media", "la media con due decimali (se non c'è nessun valore stampa <code>Nessun valore</code>)", "s = 0\nn = 0", "s += x\nn += 1",
     'if n > 0:\n    print(f"Media: {s / n:.2f}")\nelse:\n    print("Nessun valore")'),
    ("conta", "quanti valori sono stati inseriti", "n = 0", "n += 1", 'print(f"Valori: {n}")'),
    ("massimo", "il valore più grande (se non c'è nessun valore stampa <code>Nessun valore</code>)", "m = None", "if m is None or x > m:\n    m = x",
     'if m is None:\n    print("Nessun valore")\nelse:\n    print(f"Massimo: {m}")'),
    ("minimo", "il valore più piccolo (se non c'è nessun valore stampa <code>Nessun valore</code>)", "m = None", "if m is None or x < m:\n    m = x",
     'if m is None:\n    print("Nessun valore")\nelse:\n    print(f"Minimo: {m}")'),
    ("positivi-negativi", "quanti valori positivi e quanti negativi, su due righe", "p = 0\nq = 0", "if x > 0:\n    p += 1\nelif x < 0:\n    q += 1",
     'print(f"Positivi: {p}")\nprint(f"Negativi: {q}")'),
    ("pari", "la somma dei soli valori pari", "s = 0", "if x % 2 == 0:\n    s += x", 'print(f"Somma dei pari: {s}")'),
    ("sopra-soglia", "quanti valori superano 10", "n = 0", "if x > 10:\n    n += 1", 'print(f"Sopra 10: {n}")'),
]
ind = lambda code: "".join("    " + l + "\n" for l in code.split("\n"))
SENT = [
    ("zero", "0", 'x = int(input("Numero (0 per finire): "))\nwhile x != 0:\n', 'x = int(input("Numero (0 per finire): "))', lambda r: [r.randint(-30, 30) or 5 for _ in range(r.randint(0, 7))] + [0]),
    ("fine", "la parola <code>fine</code>", 'riga = input("Numero o fine: ")\nwhile riga != "fine":\n    x = int(riga)\n', 'riga = input("Numero o fine: ")', lambda r: [r.randint(-30, 30) for _ in range(r.randint(0, 7))] + ["fine"]),
]
for slug, cosa, init, corpo, dopo in OPS:
    for sslug, sdescr, head, tail, gen in SENT:
        body = init + "\n" + head + ind(corpo) + ind(tail) + dopo
        P(f"p-{slug}-{sslug}", f"{slug.replace('-', ' ').capitalize()} fino a {'0' if sslug == 'zero' else 'fine'}", 4, "facile" if slug in ("somma", "conta", "pari") else "medio",
          f"<p>Scrivi un programma che legge numeri interi, uno per riga, finché non arriva {sdescr} (che non conta), e poi stampa {cosa}.</p>",
          body, *casi(gen, f"{slug}-{sslug}"))

# prima quanti, poi i valori
for slug, cosa, init, corpo, dopo in OPS:
    if slug == "conta":
        continue
    body = init + '\nn_valori = int(input("Quanti numeri? "))\nfor _ in range(n_valori):\n    x = int(input("Numero: "))\n' + ind(corpo) + dopo
    P(f"p-{slug}-n", f"{slug.replace('-', ' ').capitalize()} di n numeri", 4, "facile",
      f"<p>Scrivi un programma che legge prima quanti numeri arriveranno, poi i numeri interi uno per riga, e stampa {cosa}.</p>",
      body, *casi(lambda r: (lambda k: [k] + [r.randint(-40, 40) for _ in range(k)])(r.randint(0, 6)), f"{slug}-n"))

# ---------------------------------------------------------------- classici con un ciclo
CLASSICI = [
    ("tabellina", "La tabellina", "un intero n", "la tabellina di n da 1 a 10, una riga per prodotto: <code>7 x 3 = 21</code>", "facile",
     [("n", "Numero", IN)], 'for i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")', lambda r: [r.randint(1, 12)]),
    ("pitagorica", "La tavola pitagorica", "un intero n (da 1 a 9)", "la tavola n × n: ogni riga contiene i prodotti separati da uno spazio (<code>1 2 3</code>, <code>2 4 6</code>, …)", "medio",
     [("n", "n", IN)], 'for i in range(1, n + 1):\n    print(" ".join(str(i * j) for j in range(1, n + 1)))', lambda r: [r.randint(1, 9)]),
    ("fattoriale", "Il fattoriale", "un intero n ≥ 0", "<code>5! = 120</code>, calcolato con un ciclo", "facile",
     [("n", "n", IN)], 'f = 1\nfor i in range(2, n + 1):\n    f *= i\nprint(f"{n}! = {f}")', lambda r: [r.randint(0, 20)]),
    ("potenza", "Potenza con un ciclo", "la base e l'esponente (intero ≥ 0)", "la potenza calcolata con un ciclo, senza ** né pow: <code>2^10 = 1024</code>", "facile",
     [("b", "Base", IN), ("e", "Esponente", IN)], 'p = 1\nfor _ in range(e):\n    p *= b\nprint(f"{b}^{e} = {p}")', lambda r: [r.randint(-5, 9), r.randint(0, 12)]),
    ("fibonacci-n", "I primi n numeri di Fibonacci", "un intero n ≥ 1", "i primi n termini (1, 1, 2, 3, 5, …) sulla stessa riga separati da spazi", "facile",
     [("n", "n", IN)], 'a, b = 1, 1\nout = []\nfor _ in range(n):\n    out.append(str(a))\n    a, b = b, a + b\nprint(" ".join(out))', lambda r: [r.randint(1, 25)]),
    ("cifre-somma", "La somma delle cifre", "un intero positivo", "la somma delle sue cifre, calcolata con while, // e %: <code>Somma delle cifre: 15</code>", "facile",
     [("n", "Numero", IN)], 's = 0\nwhile n > 0:\n    s += n % 10\n    n //= 10\nprint(f"Somma delle cifre: {s}")', lambda r: [r.randint(1, 10 ** r.randint(1, 9))]),
    ("cifre-inverti", "Il numero al contrario", "un intero positivo", "il numero con le cifre al contrario, calcolato con while senza usare stringhe: <code>4321</code>", "medio",
     [("n", "Numero", IN)], 'r = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n //= 10\nprint(r)', lambda r: [r.randint(1, 10 ** r.randint(1, 8))]),
    ("e-primo", "È primo?", "un intero", "<code>17 è primo</code> oppure <code>18 non è primo</code>", "facile",
     [("n", "Numero", IN)], 'primo = n >= 2\nd = 2\nwhile d * d <= n and primo:\n    if n % d == 0:\n        primo = False\n    d += 1\nif primo:\n    print(f"{n} è primo")\nelse:\n    print(f"{n} non è primo")', lambda r: [r.choice([1, 2, 9, 97, r.randint(0, 500)])]),
    ("primi-fino", "I numeri primi fino a n", "un intero n", "tutti i primi da 2 a n sulla stessa riga separati da spazi (se non ce ne sono, <code>Nessuno</code>)", "medio",
     [("n", "n", IN)], 'primi = []\nfor k in range(2, n + 1):\n    if all(k % d != 0 for d in range(2, int(k ** 0.5) + 1)):\n        primi.append(str(k))\nif primi:\n    print(" ".join(primi))\nelse:\n    print("Nessuno")', lambda r: [r.choice([1, 2, r.randint(3, 80)])]),
    ("divisori", "I divisori", "un intero positivo", "i suoi divisori in ordine crescente separati da spazi e, sulla riga dopo, quanti sono: <code>Divisori: 6</code>", "facile",
     [("n", "n", IN)], 'ds = [d for d in range(1, n + 1) if n % d == 0]\nprint(" ".join(map(str, ds)))\nprint(f"Divisori: {len(ds)}")', lambda r: [r.randint(1, 200)]),
    ("mcd", "Il massimo comun divisore", "due interi positivi", "il loro MCD calcolato con l'algoritmo di Euclide: <code>MCD: 6</code>", "medio",
     [("a", "a", IN), ("b", "b", IN)], 'x, y = a, b\nwhile y != 0:\n    x, y = y, x % y\nprint(f"MCD: {x}")', lambda r: [r.randint(1, 300), r.randint(1, 300)]),
    ("mcm", "Il minimo comune multiplo", "due interi positivi", "il loro mcm: <code>mcm: 36</code>", "medio",
     [("a", "a", IN), ("b", "b", IN)], 'm = max(a, b)\nwhile m % a != 0 or m % b != 0:\n    m += 1\nprint(f"mcm: {m}")', lambda r: [r.randint(1, 40), r.randint(1, 40)]),
    ("collatz", "La congettura di Collatz", "un intero positivo", "la sequenza di Collatz fino a 1 (se pari dividi per 2, se dispari moltiplica per 3 e aggiungi 1) su una riga, e sulla riga dopo <code>Passi: 7</code>", "medio",
     [("n", "n", IN)], 'seq = [n]\nwhile n != 1:\n    if n % 2 == 0:\n        n //= 2\n    else:\n        n = 3 * n + 1\n    seq.append(n)\nprint(" ".join(map(str, seq)))\nprint(f"Passi: {len(seq) - 1}")', lambda r: [r.randint(1, 60)]),
    ("countdown", "Il conto alla rovescia", "un intero n", "i numeri da n a 1, uno per riga, e alla fine <code>Via!</code>", "facile",
     [("n", "Da quanto", IN)], 'for i in range(n, 0, -1):\n    print(i)\nprint("Via!")', lambda r: [r.randint(0, 12)]),
    ("somma-1-n", "Somma da 1 a n", "un intero n", "la somma dei numeri da 1 a n e quella dei loro quadrati, su due righe (<code>Somma: 55</code>, <code>Quadrati: 385</code>)", "facile",
     [("n", "n", IN)], 's = 0\nq = 0\nfor i in range(1, n + 1):\n    s += i\n    q += i * i\nprint(f"Somma: {s}")\nprint(f"Quadrati: {q}")', lambda r: [r.randint(0, 100)]),
    ("raddoppio", "Quanti anni per raddoppiare", "il tasso di interesse annuo in percentuale", "dopo quanti anni un capitale raddoppia (l'esempio del libro), con il capitale finale a due decimali partendo da 10000: <code>Anni: 15</code> e <code>Capitale: 20789.28</code>", "medio",
     [("t", "Tasso %", FL)], 'c = 10000\nanni = 0\nwhile c < 20000:\n    c *= 1 + t / 100\n    anni += 1\nprint(f"Anni: {anni}")\nprint(f"Capitale: {c:.2f}")', lambda r: [r.choice([1, 2, 3.5, 5, 7, 10])]),
    ("obiettivo", "Risparmiare per un obiettivo", "la somma che vuoi raggiungere e quanto metti da parte ogni mese", "quanti mesi servono: <code>Mesi: 7</code>", "facile",
     [("obiettivo", "Obiettivo", FL), ("mese", "Al mese", FL)], 'mesi = 0\ntot = 0\nwhile tot < obiettivo:\n    tot += mese\n    mesi += 1\nprint(f"Mesi: {mesi}")', lambda r: [r.randint(100, 3000), r.choice([25, 50, 80, 120, 200])]),
]
for slug, title, cosa, out, d, inputs, body, gen in CLASSICI:
    prog(slug, title, 4, d, f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", inputs, body, gen)

# FizzBuzz e varianti
for a, b, wa, wb in ((3, 5, "Fizz", "Buzz"), (2, 7, "Tic", "Tac"), (4, 6, "Pim", "Pum")):
    prog(f"fizz-{wa.lower()}", f"{wa}{wb}", 4, "facile",
         f"<p>Scrivi un programma che legge n e stampa i numeri da 1 a n, uno per riga, ma al posto dei multipli di {a} scrive <code>{wa}</code>, dei multipli di {b} <code>{wb}</code> e dei multipli di entrambi <code>{wa}{wb}</code>.</p>",
         [("n", "n", IN)], f'for i in range(1, n + 1):\n    if i % {a} == 0 and i % {b} == 0:\n        print("{wa}{wb}")\n    elif i % {a} == 0:\n        print("{wa}")\n    elif i % {b} == 0:\n        print("{wb}")\n    else:\n        print(i)', lambda r: [r.randint(1, 30)])

# figure di caratteri
FIG = [
    ("rettangolo", "Rettangolo", "un rettangolo pieno di {c} con n righe e 2n colonne", 'for _ in range(n):\n    print("{c}" * (2 * n))', "facile"),
    ("triangolo", "Triangolo", "un triangolo rettangolo di {c}: la riga i ha i caratteri (da 1 a n)", 'for i in range(1, n + 1):\n    print("{c}" * i)', "facile"),
    ("triangolo-giu", "Triangolo rovesciato", "un triangolo rovesciato: la prima riga ha n caratteri {c}, l'ultima uno", 'for i in range(n, 0, -1):\n    print("{c}" * i)', "facile"),
    ("piramide", "Piramide", "una piramide centrata di {c}: la riga i ha 2i−1 caratteri preceduti da n−i spazi", 'for i in range(1, n + 1):\n    print(" " * (n - i) + "{c}" * (2 * i - 1))', "medio"),
    ("cornice", "Quadrato vuoto", "il bordo di un quadrato n × n di {c} (dentro spazi; per n = 1 un solo carattere)", 'for i in range(n):\n    if i == 0 or i == n - 1:\n        print("{c}" * n)\n    else:\n        print("{c}" + " " * (n - 2) + "{c}")', "medio"),
    ("diagonale", "La diagonale", "un quadrato n × n di punti con la diagonale principale fatta di {c}", 'for i in range(n):\n    print("".join("{c}" if j == i else "." for j in range(n)))', "medio"),
    ("scacchiera", "Scacchiera", "una scacchiera n × n: {c} dove la somma di riga e colonna è pari, spazio altrimenti", 'for i in range(n):\n    print("".join("{c}" if (i + j) % 2 == 0 else " " for j in range(n)))', "medio"),
]
for slug, title, cosa, body, d in FIG:
    for c in ("*", "#"):
        prog(f"fig-{slug}-{'stella' if c == '*' else 'cancelletto'}", f"{title} di {c}", 4, d,
             f"<p>Scrivi un programma che legge n (≥ 1) e disegna {cosa.format(c=c)}.</p>",
             [("n", "n", IN)], body.format(c=c), lambda r: [r.randint(1, 8)])

# ---------------------------------------------------------------- input da validare
prog("valida-intervallo", "Un numero tra 1 e 10", 4, "facile",
     "<p>Scrivi un programma che chiede un intero finché non è compreso tra 1 e 10: a ogni valore sbagliato stampa <code>Valore non valido</code>. Alla fine stampa <code>Hai scelto 7</code>.</p>",
     [], 'n = int(input("Numero tra 1 e 10: "))\nwhile n < 1 or n > 10:\n    print("Valore non valido")\n    n = int(input("Numero tra 1 e 10: "))\nprint(f"Hai scelto {n}")',
     lambda r: [r.choice([0, 11, -3, 50]) for _ in range(r.randint(0, 3))] + [r.randint(1, 10)])
prog("valida-intero", "Finché non è un numero", 7, "medio",
     "<p>Scrivi un programma che chiede un intero finché l'utente non ne scrive uno valido. Se <code>int()</code> solleva <code>ValueError</code> stampa <code>Non è un intero, riprova</code>. Alla fine stampa il doppio del numero: <code>Il doppio è 14</code>.</p>",
     [], 'while True:\n    try:\n        n = int(input("Intero: "))\n        break\n    except ValueError:\n        print("Non è un intero, riprova")\nprint(f"Il doppio è {n * 2}")',
     lambda r: [r.choice(["ciao", "3.5", "", "sette", "1e3"]) for _ in range(r.randint(0, 3))] + [r.randint(-50, 50)])

# ---------------------------------------------------------------- i progetti del video
for seg in (42, 17, 73):
    prog(f"indovina-{seg}", f"Indovina il numero ({seg})", 4, "medio",
         f"<p>Il gioco del video, senza numeri casuali: il numero segreto è {seg}, scritto nel programma. Il programma legge un tentativo alla volta e stampa <code>Troppo alto</code> o <code>Troppo basso</code>; quando il tentativo è giusto stampa <code>Indovinato in 4 tentativi!</code> (con il numero di tentativi fatti) e finisce.</p>",
         [], f'segreto = {seg}\ntentativi = 0\nwhile True:\n    t = int(input("Tentativo: "))\n    tentativi += 1\n    if t > segreto:\n        print("Troppo alto")\n    elif t < segreto:\n        print("Troppo basso")\n    else:\n        print(f"Indovinato in {{tentativi}} tentativi!")\n        break',
         lambda r, s=seg: [r.randint(1, 100) for _ in range(r.randint(0, 5))] + [s])

prog("carrello", "Il carrello della spesa", 4, "medio",
     "<p>Come nel video: il programma legge coppie di righe <i>prodotto</i> e <i>prezzo</i> finché come prodotto non arriva <code>q</code>. Poi stampa la lista (<code>pane: 1.20</code>, una riga per prodotto, prezzi con due decimali) e alla fine <code>Totale: 5.70</code>.</p>",
     [], 'nomi = []\nprezzi = []\nwhile True:\n    p = input("Prodotto (q per finire): ")\n    if p == "q":\n        break\n    nomi.append(p)\n    prezzi.append(float(input("Prezzo: ")))\nfor n, x in zip(nomi, prezzi):\n    print(f"{n}: {x:.2f}")\nprint(f"Totale: {sum(prezzi):.2f}")',
     lambda r: [v for _ in range(r.randint(0, 4)) for v in (r.choice(["pane", "latte", "uova", "pasta", "mele", "caffè"]), round(r.uniform(0.5, 9), 2))] + ["q"])
prog("banca", "Il programma della banca", 4, "medio",
     "<p>Come nel video, con comandi scritti: il saldo parte da 0; il programma legge comandi finché non arriva <code>esci</code>. "
     "<code>deposita</code> e <code>preleva</code> sono seguiti da una riga con l'importo; <code>saldo</code> stampa <code>Saldo: 50.00</code>. "
     "Un importo negativo stampa <code>Importo non valido</code>, un prelievo più grande del saldo <code>Fondi insufficienti</code>. Alla fine stampa <code>Arrivederci</code>.</p>",
     [], 'saldo = 0.0\ncmd = input("Comando: ")\nwhile cmd != "esci":\n    if cmd == "saldo":\n        print(f"Saldo: {saldo:.2f}")\n    elif cmd in ("deposita", "preleva"):\n        x = float(input("Importo: "))\n        if x < 0:\n            print("Importo non valido")\n        elif cmd == "deposita":\n            saldo += x\n        elif x > saldo:\n            print("Fondi insufficienti")\n        else:\n            saldo -= x\n    else:\n        print("Comando sconosciuto")\n    cmd = input("Comando: ")\nprint("Arrivederci")',
     lambda r: [v for _ in range(r.randint(1, 5)) for v in r.choice([["saldo"], ["deposita", r.randint(-20, 300)], ["preleva", r.randint(0, 200)], ["boh"]])] + ["saldo", "esci"])
prog("quiz-game", "Il gioco a quiz", 4, "medio",
     "<p>Come nel video: nel programma ci sono tre domande con le risposte giuste (<code>Capitale d'Italia?</code> → <code>roma</code>, <code>Quanto fa 7*8?</code> → <code>56</code>, <code>Linguaggio di questo corso?</code> → <code>python</code>). "
     "Il programma legge le tre risposte (senza distinguere maiuscole/minuscole e spazi ai lati), stampa <code>Giusto</code> o <code>Sbagliato, era roma</code> dopo ognuna e alla fine <code>Punteggio: 2/3</code>.</p>",
     [], 'domande = [("Capitale d\'Italia?", "roma"), ("Quanto fa 7*8?", "56"), ("Linguaggio di questo corso?", "python")]\npunti = 0\nfor d, giusta in domande:\n    r = input(d + " ").strip().lower()\n    if r == giusta:\n        print("Giusto")\n        punti += 1\n    else:\n        print(f"Sbagliato, era {giusta}")\nprint(f"Punteggio: {punti}/{len(domande)}")',
     lambda r: [r.choice(["Roma", "roma ", "Milano"]), r.choice(["56", "54"]), r.choice(["Python", "java", " PYTHON"])])
for parola in ("python", "ciclo", "lista"):
    prog(f"impiccato-{parola}", f"L'impiccato ({parola})", 4, "difficile",
         f"<p>Il gioco del video con una parola fissa: <code>{parola}</code>. Il programma legge una lettera alla volta. Dopo ogni lettera stampa la parola con le lettere indovinate e <code>_</code> al posto delle altre, separate da spazi (<code>p _ _ _ o _</code>). "
         "Una lettera che non c'è costa un errore: dopo 6 errori stampa <code>Hai perso! La parola era " + parola + "</code>; se scopri tutte le lettere stampa <code>Hai vinto!</code>. In entrambi i casi il programma finisce.</p>",
         [], f'parola = "{parola}"\nprese = set()\nerrori = 0\nwhile True:\n    c = input("Lettera: ").lower()\n    if c in parola:\n        prese.add(c)\n    else:\n        errori += 1\n    print(" ".join(x if x in prese else "_" for x in parola))\n    if all(x in prese for x in parola):\n        print("Hai vinto!")\n        break\n    if errori == 6:\n        print(f"Hai perso! La parola era {{parola}}")\n        break',
         lambda r, p=parola: (lambda guesses: guesses)(r.sample("abcdefghilmnopqrstuvz", 21)))
prog("cesare", "Il cifrario di Cesare", 4, "medio",
     "<p>Come nel progetto del video, con uno spostamento fisso: il programma legge una frase e uno spostamento k e stampa la frase cifrata, sostituendo ogni lettera minuscola con quella k posti dopo nell'alfabeto inglese (dopo la z si riparte dalla a). Gli altri caratteri restano uguali.</p>",
     [("frase", "Frase", None), ("k", "Spostamento", IN)], 'out = ""\nfor c in frase:\n    if "a" <= c <= "z":\n        out += chr((ord(c) - ord("a") + k) % 26 + ord("a"))\n    else:\n        out += c\nprint(out)',
     lambda r: [r.choice(["ciao mondo", "attacco all'alba", "python 3.12", "zaino e zucca"]), r.randint(1, 25)])
prog("slot", "La slot machine", 4, "medio",
     "<p>Il progetto del video senza numeri casuali: il programma legge la puntata e i tre simboli usciti (tra <code>ciliegia</code>, <code>anguria</code>, <code>limone</code>, <code>campana</code> e <code>stella</code>). "
     "Se i tre simboli sono uguali vinci la puntata moltiplicata per 3 (ciliegia), 4 (anguria), 5 (limone), 10 (campana) o 20 (stella); altrimenti perdi la puntata. Stampa <code>Hai vinto 30 euro</code> oppure <code>Hai perso 10 euro</code>.</p>",
     [("puntata", "Puntata", IN), ("a", "Simbolo 1", None), ("b", "Simbolo 2", None), ("c", "Simbolo 3", None)],
     'molt = {"ciliegia": 3, "anguria": 4, "limone": 5, "campana": 10, "stella": 20}\nif a == b == c:\n    print(f"Hai vinto {puntata * molt[a]} euro")\nelse:\n    print(f"Hai perso {puntata} euro")',
     lambda r: (lambda s: [r.choice([5, 10, 20]), s, s if r.random() < .6 else r.choice(["ciliegia", "stella"]), s])(r.choice(["ciliegia", "anguria", "limone", "campana", "stella"])))

# stringhe con i cicli
STR4 = [
    ("vocali-frase", "Le vocali di una frase", "una frase", "quante vocali e quante consonanti contiene, su due righe (<code>Vocali: 9</code>, <code>Consonanti: 12</code>); gli altri caratteri non contano", "facile",
     'v = 0\nk = 0\nfor c in frase.lower():\n    if c in "aeiou":\n        v += 1\n    elif c.isalpha():\n        k += 1\nprint(f"Vocali: {v}")\nprint(f"Consonanti: {k}")'),
    ("parola-lunga", "La parola più lunga", "una frase", "la parola più lunga (la prima, se sono più d'una) e la sua lunghezza: <code>informatica (11)</code>", "facile",
     'best = ""\nfor p in frase.split():\n    if len(p) > len(best):\n        best = p\nprint(f"{best} ({len(best)})")'),
    ("parole-contrario", "Le parole al contrario", "una frase", "la frase con le parole in ordine inverso (<code>mondo ciao</code>)", "facile",
     'print(" ".join(reversed(frase.split())))'),
    ("frase-palindroma", "Frase palindroma", "una frase", "<code>palindroma</code> se, considerando solo le lettere e senza maiuscole, si legge uguale nei due versi; altrimenti <code>non palindroma</code>", "medio",
     's = "".join(c for c in frase.lower() if c.isalpha())\nif s == s[::-1]:\n    print("palindroma")\nelse:\n    print("non palindroma")'),
    ("acronimo", "L'acronimo", "una frase", "l'acronimo fatto dalle iniziali maiuscole delle parole (<code>ONU</code>)", "facile",
     'print("".join(p[0].upper() for p in frase.split()))'),
    ("maiuscole-alterne", "MaIuScOlE aLtErNe", "una parola", "la parola con le lettere in posizione pari maiuscole e quelle in posizione dispari minuscole", "facile",
     'print("".join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(frase)))'),
    ("comprimi", "Comprimere le ripetizioni", "una stringa", "la stringa compressa: ogni gruppo di lettere uguali consecutive diventa la lettera seguita da quante sono (<code>aaabcc</code> → <code>a3b1c2</code>)", "medio",
     'out = ""\ni = 0\nwhile i < len(frase):\n    j = i\n    while j < len(frase) and frase[j] == frase[i]:\n        j += 1\n    out += frase[i] + str(j - i)\n    i = j\nprint(out)'),
]
FRASI = ["Nel mezzo del cammin di nostra vita", "I topi non avevano nipoti", "organizzazione delle nazioni unite", "programmare in python e divertente",
         "Amor ch a nullo amato amar perdona", "aaabccdddd", "ciao mondo", "Era la notte"]
for slug, title, cosa, out, d, body in STR4:
    prog(slug, title, 4, d, f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", [("frase", "Frase", None)], body, lambda r: [r.choice(FRASI)])

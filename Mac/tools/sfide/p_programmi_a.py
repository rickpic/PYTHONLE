# Programmi completi (input() → print()), capitoli 2 e 3: formule, stringhe e decisioni.
# Ispirati agli esempi del libro (volume della lattina, resto in monete, scala Richter, scaglioni delle tasse),
# ai progetti del video (convertitori, calcolatrice, mad libs, sasso-carta-forbici) e alle prove di laboratorio.
from build import P, rng

FL = "float"
IN = "int"


def leggi(inputs):
    """Le righe di input: (variabile, domanda, tipo)."""
    return "".join(f'{v} = {t}(input("{d}: "))\n' if t else f'{v} = input("{d}: ")\n' for v, d, t in inputs)


def casi(gen, seed, n=6):
    r = rng(seed)
    out, seen = [], set()
    for _ in range(n * 6):
        x = [str(v) for v in gen(r)]
        if tuple(x) not in seen:
            seen.add(tuple(x))
            out.append(x)
        if len(out) == n:
            break
    return out[:3], out[3:]


def prog(id, title, ch, diff, text, inputs, body, gen, files=None, extra=()):
    ref = leggi(inputs) + body.strip("\n") + "\n"
    vis, hid = casi(gen, id)
    P("p-" + id, title, ch, diff, text, ref, list(extra) + vis, hid, files=files)


def num(r, a, b, dec=1):
    return round(r.uniform(a, b), dec)


# ================================================================ capitolo 2: formule
FORMULE = [
    ("area-rettangolo", "Area del rettangolo", "la base e l'altezza di un rettangolo", "l'area con due decimali, come <code>Area: 12.50</code>",
     [("base", "Base", FL), ("altezza", "Altezza", FL)], 'print(f"Area: {base * altezza:.2f}")', lambda r: [num(r, 1, 30), num(r, 1, 30)]),
    ("perimetro-rettangolo", "Perimetro del rettangolo", "la base e l'altezza", "il perimetro con due decimali: <code>Perimetro: 21.00</code>",
     [("base", "Base", FL), ("altezza", "Altezza", FL)], 'print(f"Perimetro: {2 * (base + altezza):.2f}")', lambda r: [num(r, 1, 30), num(r, 1, 30)]),
    ("area-triangolo", "Area del triangolo", "base e altezza di un triangolo", "l'area con un decimale: <code>Area: 7.5</code>",
     [("b", "Base", FL), ("h", "Altezza", FL)], 'print(f"Area: {b * h / 2:.1f}")', lambda r: [num(r, 1, 20), num(r, 1, 20)]),
    ("area-cerchio", "Area del cerchio", "il raggio", "l'area con due decimali (usa <code>math.pi</code>): <code>Area: 78.54</code>",
     [("r", "Raggio", FL)], 'import math\nprint(f"Area: {math.pi * r ** 2:.2f}")', lambda r: [num(r, 0.5, 20)]),
    ("circonferenza", "Circonferenza", "il raggio", "la lunghezza della circonferenza con due decimali: <code>Circonferenza: 31.42</code>",
     [("r", "Raggio", FL)], 'import math\nprint(f"Circonferenza: {2 * math.pi * r:.2f}")', lambda r: [num(r, 0.5, 20)]),
    ("lattina", "Volume della lattina", "il raggio e l'altezza di una lattina cilindrica, in centimetri", "il volume in centimetri cubi e in litri (1 litro = 1000 cm³), con due decimali, su due righe: <code>Volume: 392.70 cm3</code> e <code>Litri: 0.39</code>",
     [("r", "Raggio in cm", FL), ("h", "Altezza in cm", FL)], 'import math\nv = math.pi * r ** 2 * h\nprint(f"Volume: {v:.2f} cm3")\nprint(f"Litri: {v / 1000:.2f}")', lambda r: [num(r, 2, 6), num(r, 8, 20)]),
    ("superficie-lattina", "Latta per la lattina", "raggio e altezza di una lattina", "quanta latta serve, cioè la superficie totale (due basi più la parete) con due decimali: <code>Superficie: 251.33</code>",
     [("r", "Raggio", FL), ("h", "Altezza", FL)], 'import math\nprint(f"Superficie: {2 * math.pi * r ** 2 + 2 * math.pi * r * h:.2f}")', lambda r: [num(r, 2, 6), num(r, 8, 20)]),
    ("volume-sfera", "Volume della sfera", "il raggio", "il volume (4/3 π r³) con due decimali: <code>Volume: 113.10</code>",
     [("r", "Raggio", FL)], 'import math\nprint(f"Volume: {4 / 3 * math.pi * r ** 3:.2f}")', lambda r: [num(r, 1, 10)]),
    ("trapezio", "Area del trapezio", "base maggiore, base minore e altezza", "l'area con due decimali: <code>Area: 24.00</code>",
     [("B", "Base maggiore", FL), ("b", "Base minore", FL), ("h", "Altezza", FL)], 'print(f"Area: {(B + b) * h / 2:.2f}")', lambda r: [num(r, 10, 20), num(r, 1, 9), num(r, 1, 10)]),
    ("ipotenusa", "Ipotenusa", "i due cateti di un triangolo rettangolo", "l'ipotenusa con tre decimali: <code>Ipotenusa: 5.000</code>",
     [("a", "Cateto a", FL), ("b", "Cateto b", FL)], 'import math\nprint(f"Ipotenusa: {math.sqrt(a ** 2 + b ** 2):.3f}")', lambda r: [num(r, 1, 20), num(r, 1, 20)]),
    ("distanza", "Distanza tra due punti", "le coordinate x1, y1, x2, y2 (una per riga)", "la distanza con due decimali: <code>Distanza: 5.00</code>",
     [("x1", "x1", FL), ("y1", "y1", FL), ("x2", "x2", FL), ("y2", "y2", FL)], 'import math\nprint(f"Distanza: {math.hypot(x2 - x1, y2 - y1):.2f}")', lambda r: [num(r, -10, 10) for _ in range(4)]),
    ("celsius-fahrenheit", "Da Celsius a Fahrenheit", "una temperatura in gradi Celsius", "la stessa temperatura in Fahrenheit (F = C × 9/5 + 32) con un decimale: <code>98.6 F</code>",
     [("c", "Gradi Celsius", FL)], 'print(f"{c * 9 / 5 + 32:.1f} F")', lambda r: [num(r, -30, 45)]),
    ("fahrenheit-celsius", "Da Fahrenheit a Celsius", "una temperatura in Fahrenheit", "la temperatura in Celsius (C = (F − 32) × 5/9) con un decimale: <code>37.0 C</code>",
     [("f", "Gradi Fahrenheit", FL)], 'print(f"{(f - 32) * 5 / 9:.1f} C")', lambda r: [num(r, -20, 110)]),
    ("km-miglia", "Da chilometri a miglia", "una distanza in km", "la distanza in miglia (1 miglio = 1.609344 km) con due decimali: <code>6.21 miglia</code>",
     [("km", "Chilometri", FL)], 'print(f"{km / 1.609344:.2f} miglia")', lambda r: [num(r, 1, 500)]),
    ("kg-libbre", "Convertitore di peso", "un peso in kg", "il peso in libbre (1 kg = 2.20462 lb) con un decimale: <code>154.3 lb</code>",
     [("kg", "Peso in kg", FL)], 'print(f"{kg * 2.20462:.1f} lb")', lambda r: [num(r, 1, 150)]),
    ("pollici-cm", "Da pollici a centimetri", "una misura in pollici", "la misura in centimetri (1 pollice = 2.54 cm) con un decimale: <code>15.6 pollici = 39.6 cm</code>",
     [("p", "Pollici", FL)], 'print(f"{p} pollici = {p * 2.54:.1f} cm")', lambda r: [num(r, 1, 80)]),
    ("media-tre", "Media di tre voti", "tre voti", "la media con due decimali: <code>Media: 26.33</code>",
     [("a", "Primo voto", FL), ("b", "Secondo voto", FL), ("c", "Terzo voto", FL)], 'print(f"Media: {(a + b + c) / 3:.2f}")', lambda r: [r.randint(18, 30) for _ in range(3)]),
    ("sconto", "Prezzo scontato", "il prezzo di un articolo e la percentuale di sconto", "lo sconto e il prezzo finale con due decimali, su due righe: <code>Sconto: 12.00</code> e <code>Da pagare: 48.00</code>",
     [("prezzo", "Prezzo", FL), ("perc", "Sconto in %", FL)], 'sconto = prezzo * perc / 100\nprint(f"Sconto: {sconto:.2f}")\nprint(f"Da pagare: {prezzo - sconto:.2f}")', lambda r: [num(r, 5, 300, 2), r.choice([5, 10, 15, 20, 25, 30, 50])]),
    ("iva", "Prezzo con IVA", "un prezzo senza IVA", "l'IVA al 22% e il prezzo ivato, con due decimali: <code>IVA: 22.00</code> e <code>Totale: 122.00</code>",
     [("netto", "Prezzo senza IVA", FL)], 'iva = netto * 0.22\nprint(f"IVA: {iva:.2f}")\nprint(f"Totale: {netto + iva:.2f}")', lambda r: [num(r, 1, 500, 2)]),
    ("bmi", "Indice di massa corporea", "il peso in kg e l'altezza in metri", "il BMI (peso diviso altezza al quadrato) con un decimale: <code>BMI: 22.9</code>",
     [("peso", "Peso (kg)", FL), ("alt", "Altezza (m)", FL)], 'print(f"BMI: {peso / alt ** 2:.1f}")', lambda r: [num(r, 45, 110), num(r, 1.5, 2.0, 2)]),
    ("interesse-composto", "Interesse composto", "il capitale, il tasso annuo in percentuale e il numero di anni (intero)", "il capitale finale con due decimali: <code>Capitale finale: 1102.50</code>",
     [("c", "Capitale", FL), ("t", "Tasso %", FL), ("n", "Anni", IN)], 'print(f"Capitale finale: {c * (1 + t / 100) ** n:.2f}")', lambda r: [r.choice([500, 1000, 2500, 10000]), r.choice([1.5, 2, 3, 4.5, 5]), r.randint(1, 20)]),
    ("consumo", "Consumo dell'auto", "i km percorsi e i litri di carburante usati", "i km fatti con un litro e i litri ogni 100 km, con un decimale, su due righe: <code>km/l: 15.0</code> e <code>l/100km: 6.7</code>",
     [("km", "Chilometri", FL), ("l", "Litri", FL)], 'print(f"km/l: {km / l:.1f}")\nprint(f"l/100km: {l / km * 100:.1f}")', lambda r: [num(r, 100, 900), num(r, 10, 60)]),
    ("velocita", "Velocità media", "i km percorsi e i minuti impiegati", "la velocità in km/h con un decimale: <code>Velocità: 72.0 km/h</code>",
     [("km", "Chilometri", FL), ("minuti", "Minuti", FL)], 'print(f"Velocità: {km / (minuti / 60):.1f} km/h")', lambda r: [num(r, 5, 300), r.randint(10, 240)]),
    ("mancia", "Conto con la mancia", "il conto e la percentuale di mancia", "la mancia e il totale con due decimali: <code>Mancia: 6.00</code> e <code>Totale: 46.00</code>",
     [("conto", "Conto", FL), ("perc", "Mancia %", FL)], 'm = conto * perc / 100\nprint(f"Mancia: {m:.2f}")\nprint(f"Totale: {conto + m:.2f}")', lambda r: [num(r, 10, 200, 2), r.choice([5, 10, 12, 15, 18, 20])]),
    ("dividi-conto", "Dividere il conto", "il totale e il numero di persone (intero)", "quanto paga ciascuno con due decimali: <code>A testa: 12.50</code>",
     [("tot", "Totale", FL), ("n", "Persone", IN)], 'print(f"A testa: {tot / n:.2f}")', lambda r: [num(r, 20, 400, 2), r.randint(2, 12)]),
    ("primo-grado", "Equazione di primo grado", "i coefficienti a (diverso da zero) e b dell'equazione a·x + b = 0", "la soluzione con tre decimali: <code>x = -2.500</code>",
     [("a", "a", FL), ("b", "b", FL)], 'print(f"x = {-b / a:.3f}")', lambda r: [r.choice([-5, -2, -1, 1, 2, 3, 4, 8]), r.randint(-20, 20)]),
]
for slug, title, cosa, out, inputs, body, gen in FORMULE:
    prog(slug, title, 2, "facile", f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", inputs, body, gen)

# ---------------------------------------------------------------- capitolo 2: interi, // e %
INTERI = [
    ("secondi-hms", "Ore, minuti e secondi", "un numero di secondi", "lo stesso tempo in ore, minuti e secondi: <code>1 h 2 min 5 s</code>",
     [("s", "Secondi", IN)], 'print(f"{s // 3600} h {s % 3600 // 60} min {s % 60} s")', lambda r: [r.randint(0, 100000)], "facile"),
    ("minuti-giorni", "Giorni, ore e minuti", "un numero di minuti", "<code>2 giorni 3 ore 15 minuti</code>",
     [("m", "Minuti", IN)], 'print(f"{m // 1440} giorni {m % 1440 // 60} ore {m % 60} minuti")', lambda r: [r.randint(0, 20000)], "facile"),
    ("resto-monete", "Il resto in monete", "un importo in centesimi", "quante monete da 2 €, 1 €, 50, 20, 10, 5, 2 e 1 centesimo servono, usando sempre la moneta più grande possibile, una per riga come <code>200: 3</code> (stampa anche gli zeri)",
     [("c", "Centesimi", IN)], 'for m in [200, 100, 50, 20, 10, 5, 2, 1]:\n    print(f"{m}: {c // m}")\n    c = c % m', lambda r: [r.randint(1, 1500)], "medio"),
    ("somma-cifre-4", "Somma delle cifre", "un intero di quattro cifre", "la somma delle sue cifre usando solo // e %: <code>Somma: 10</code>",
     [("n", "Numero di 4 cifre", IN)], 'print(f"Somma: {n // 1000 + n // 100 % 10 + n // 10 % 10 + n % 10}")', lambda r: [r.randint(1000, 9999)], "facile"),
    ("ultime-cifre", "Unità, decine, centinaia", "un intero positivo", "le sue ultime tre cifre, una per riga: <code>Unità: 4</code>, <code>Decine: 3</code>, <code>Centinaia: 2</code>",
     [("n", "Numero", IN)], 'print(f"Unità: {n % 10}")\nprint(f"Decine: {n // 10 % 10}")\nprint(f"Centinaia: {n // 100 % 10}")', lambda r: [r.randint(100, 99999)], "facile"),
    ("orologio", "Che ore saranno", "l'ora attuale (0-23), i minuti (0-59) e quanti minuti aspettare", "l'orario dopo l'attesa nel formato <code>08:05</code>",
     [("h", "Ora", IN), ("m", "Minuti", IN), ("d", "Minuti di attesa", IN)], 't = h * 60 + m + d\nprint(f"{t // 60 % 24:02}:{t % 60:02}")', lambda r: [r.randint(0, 23), r.randint(0, 59), r.randint(0, 3000)], "medio"),
    ("scatole", "Scatole e avanzi", "il numero di oggetti e quanti ne stanno in una scatola", "quante scatole si riempiono e quanti oggetti avanzano: <code>Scatole piene: 4</code> e <code>Avanzano: 3</code>",
     [("n", "Oggetti", IN), ("k", "Per scatola", IN)], 'print(f"Scatole piene: {n // k}")\nprint(f"Avanzano: {n % k}")', lambda r: [r.randint(0, 500), r.randint(2, 24)], "facile"),
]
for slug, title, cosa, out, inputs, body, gen, d in INTERI:
    prog(slug, title, 2, d, f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", inputs, body, gen)

# ---------------------------------------------------------------- capitolo 2: stringhe
NOMI = ["Mario", "Giulia", "Luca", "Sara", "Andrea", "Chiara", "Paolo", "Elena", "Marco", "Anna"]
COGNOMI = ["Rossi", "Bianchi", "Esposito", "Romano", "Colombo", "Ricci", "Marino", "Greco", "Bruno", "Gallo"]
PAROLE = ["programma", "Colosseo", "python", "informatica", "laboratorio", "ricorsione", "Sapienza", "stringa", "variabile", "ciclo"]
STRINGHE = [
    ("iniziali", "Le iniziali", "nome e cognome", "le iniziali maiuscole con il punto: <code>M.R.</code>",
     [("nome", "Nome", None), ("cognome", "Cognome", None)], 'print(nome[0].upper() + "." + cognome[0].upper() + ".")', lambda r: [r.choice(NOMI).lower(), r.choice(COGNOMI)]),
    ("username", "Nome utente", "nome e cognome", "un nome utente fatto dalla prima lettera del nome e dal cognome, tutto minuscolo: <code>mrossi</code>",
     [("nome", "Nome", None), ("cognome", "Cognome", None)], 'print((nome[0] + cognome).lower())', lambda r: [r.choice(NOMI), r.choice(COGNOMI)]),
    ("email", "Indirizzo email", "nome e cognome", "l'indirizzo <code>nome.cognome@studenti.it</code> tutto minuscolo",
     [("nome", "Nome", None), ("cognome", "Cognome", None)], 'print(f"{nome.lower()}.{cognome.lower()}@studenti.it")', lambda r: [r.choice(NOMI), r.choice(COGNOMI)]),
    ("parola-info", "Com'è fatta una parola", "una parola", "su tre righe: la parola in maiuscolo, quante lettere ha e la parola al contrario (<code>PYTHON</code>, <code>6 lettere</code>, <code>nohtyp</code>)",
     [("p", "Parola", None)], 'print(p.upper())\nprint(f"{len(p)} lettere")\nprint(p[::-1])', lambda r: [r.choice(PAROLE)]),
    ("prima-ultima", "Prima e ultima lettera", "una parola di almeno due lettere", "la prima e l'ultima lettera e la parte centrale, su tre righe: <code>Prima: p</code>, <code>Ultima: a</code>, <code>Centro: rogramm</code>",
     [("p", "Parola", None)], 'print(f"Prima: {p[0]}")\nprint(f"Ultima: {p[-1]}")\nprint(f"Centro: {p[1:-1]}")', lambda r: [r.choice(PAROLE)]),
    ("mad-libs", "Mad libs", "un aggettivo, un nome e un verbo all'infinito", "la frase <code>Oggi ho visto un AGGETTIVO NOME che voleva VERBO tutto il giorno.</code> con le parole al loro posto",
     [("agg", "Aggettivo", None), ("nome", "Nome", None), ("verbo", "Verbo", None)], 'print(f"Oggi ho visto un {agg} {nome} che voleva {verbo} tutto il giorno.")',
     lambda r: [r.choice(["enorme", "verde", "timido", "veloce"]), r.choice(["drago", "gatto", "professore", "robot"]), r.choice(["ballare", "studiare", "dormire", "programmare"])]),
    ("cornice", "Parola nella cornice", "una parola", "la parola dentro una cornice di asterischi larga quanto serve (tre righe: <code>********</code>, <code>* ciao *</code>, <code>********</code>)",
     [("p", "Parola", None)], 'bordo = "*" * (len(p) + 4)\nprint(bordo)\nprint(f"* {p} *")\nprint(bordo)', lambda r: [r.choice(PAROLE)]),
    ("conta-lettera", "Quante volte compare", "una frase e una lettera", "quante volte la lettera compare nella frase, senza distinguere maiuscole e minuscole: <code>La lettera a compare 3 volte</code>",
     [("frase", "Frase", None), ("c", "Lettera", None)], 'print(f"La lettera {c} compare {frase.lower().count(c.lower())} volte")',
     lambda r: [r.choice(["Nel mezzo del cammin di nostra vita", "Amor ch'a nullo amato amar perdona", "La Sapienza di Roma", "Python e bello"]), r.choice("aeiorst")]),
    ("sostituisci", "Cambia una parola", "una frase, una parola da cercare e quella che la sostituisce", "la frase con tutte le sostituzioni fatte",
     [("frase", "Frase", None), ("vecchia", "Da sostituire", None), ("nuova", "Nuova parola", None)], 'print(frase.replace(vecchia, nuova))',
     lambda r: [r.choice(["il gatto mangia il pesce", "oggi studio e domani studio ancora", "uno due tre uno due"]), r.choice(["il", "studio", "uno", "due"]), r.choice(["X", "leggo", "zero"])]),
]
for slug, title, cosa, out, inputs, body, gen in STRINGHE:
    prog(slug, title, 2, "facile", f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", inputs, body, gen)

# ================================================================ capitolo 3: decisioni
DEC = [
    ("segno", "Positivo, negativo o zero", "un intero", "<code>positivo</code>, <code>negativo</code> oppure <code>zero</code>", "facile",
     [("n", "Numero", IN)], 'if n > 0:\n    print("positivo")\nelif n < 0:\n    print("negativo")\nelse:\n    print("zero")', lambda r: [r.choice([0, r.randint(-99, -1), r.randint(1, 99)])]),
    ("pari-dispari", "Pari o dispari", "un intero", "<code>12 è pari</code> oppure <code>7 è dispari</code>", "facile",
     [("n", "Numero", IN)], 'if n % 2 == 0:\n    print(f"{n} è pari")\nelse:\n    print(f"{n} è dispari")', lambda r: [r.randint(-50, 200)]),
    ("max-due", "Il più grande di due", "due numeri", "il più grande senza usare <code>max</code>: <code>Massimo: 7.0</code> (se sono uguali, <code>Sono uguali</code>)", "facile",
     [("a", "Primo", FL), ("b", "Secondo", FL)], 'if a > b:\n    print(f"Massimo: {a}")\nelif b > a:\n    print(f"Massimo: {b}")\nelse:\n    print("Sono uguali")', lambda r: [r.randint(-10, 10), r.randint(-10, 10)]),
    ("max-tre", "Il più grande di tre", "tre interi", "il più grande, senza usare <code>max</code>: <code>Massimo: 9</code>", "facile",
     [("a", "a", IN), ("b", "b", IN), ("c", "c", IN)], 'm = a\nif b > m:\n    m = b\nif c > m:\n    m = c\nprint(f"Massimo: {m}")', lambda r: [r.randint(-20, 20) for _ in range(3)]),
    ("ordina-tre", "Tre numeri in ordine", "tre interi", "i tre numeri in ordine crescente separati da spazi, senza usare <code>sorted</code> né liste: <code>2 5 9</code>", "medio",
     [("a", "a", IN), ("b", "b", IN), ("c", "c", IN)], 'if a > b:\n    a, b = b, a\nif b > c:\n    b, c = c, b\nif a > b:\n    a, b = b, a\nprint(a, b, c)', lambda r: [r.randint(-20, 20) for _ in range(3)]),
    ("bisestile", "Anno bisestile", "un anno", "<code>2024 è bisestile</code> oppure <code>2023 non è bisestile</code> (bisestile: divisibile per 4, ma non per 100 a meno che lo sia per 400)", "facile",
     [("a", "Anno", IN)], 'if a % 4 == 0 and (a % 100 != 0 or a % 400 == 0):\n    print(f"{a} è bisestile")\nelse:\n    print(f"{a} non è bisestile")', lambda r: [r.choice([1900, 2000, 2024, 2023, 2100, 1996, r.randint(1800, 2400)])]),
    ("giudizio-compito", "Il giudizio del compito", "il voto in decimi (un intero da 0 a 10)", "il giudizio: <code>insufficiente</code> sotto 6, <code>sufficiente</code> con 6, <code>buono</code> con 7, <code>distinto</code> con 8, <code>ottimo</code> da 9 in su", "facile",
     [("v", "Voto", IN)], 'if v < 6:\n    print("insufficiente")\nelif v == 6:\n    print("sufficiente")\nelif v == 7:\n    print("buono")\nelif v == 8:\n    print("distinto")\nelse:\n    print("ottimo")', lambda r: [r.choice([2, 5, 6, 7, 8, 9, 10, r.randint(0, 10)])]),
    ("voto-lettera", "Dal voto alla lettera", "un punteggio da 0 a 100", "la lettera come nel libro: A da 90, B da 80, C da 70, D da 60, altrimenti F (<code>Voto: B</code>)", "facile",
     [("p", "Punteggio", IN)], 'if p >= 90:\n    v = "A"\nelif p >= 80:\n    v = "B"\nelif p >= 70:\n    v = "C"\nelif p >= 60:\n    v = "D"\nelse:\n    v = "F"\nprint(f"Voto: {v}")', lambda r: [r.randint(0, 100)]),
    ("richter", "La scala Richter", "una magnitudo (numero con la virgola)", "la descrizione del libro: <code>Distruzione di molti edifici</code> da 8.0, <code>Molti edifici crollano</code> da 7.0, <code>Molti edifici danneggiati</code> da 6.0, <code>Danni agli edifici deboli</code> da 4.5, altrimenti <code>Nessun danno</code>", "facile",
     [("m", "Magnitudo", FL)], 'if m >= 8.0:\n    print("Distruzione di molti edifici")\nelif m >= 7.0:\n    print("Molti edifici crollano")\nelif m >= 6.0:\n    print("Molti edifici danneggiati")\nelif m >= 4.5:\n    print("Danni agli edifici deboli")\nelse:\n    print("Nessun danno")', lambda r: [num(r, 2, 9.5)]),
    ("tasse", "Le tasse a scaglioni", "un reddito annuo", "l'imposta con due decimali: 23% fino a 28000 €, 35% sulla parte da 28000 a 50000, 43% sulla parte oltre 50000 (<code>Imposta: 8240.00</code>)", "medio",
     [("x", "Reddito", FL)], 'if x <= 28000:\n    t = x * 0.23\nelif x <= 50000:\n    t = 28000 * 0.23 + (x - 28000) * 0.35\nelse:\n    t = 28000 * 0.23 + 22000 * 0.35 + (x - 50000) * 0.43\nprint(f"Imposta: {t:.2f}")', lambda r: [r.choice([12000, 28000, 35000, 50000, 72000, r.randint(5000, 120000)])]),
    ("triangolo-tipo", "Che triangolo è", "le lunghezze dei tre lati", "<code>non è un triangolo</code> se un lato è maggiore o uguale alla somma degli altri due, altrimenti <code>equilatero</code>, <code>isoscele</code> o <code>scalene</code>", "medio",
     [("a", "a", FL), ("b", "b", FL), ("c", "c", FL)], 'if a >= b + c or b >= a + c or c >= a + b:\n    print("non è un triangolo")\nelif a == b == c:\n    print("equilatero")\nelif a == b or b == c or a == c:\n    print("isoscele")\nelse:\n    print("scaleno")', lambda r: r.choice([[3, 3, 3], [3, 3, 5], [3, 4, 5], [1, 2, 8], [r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)]])),
    ("secondo-grado", "Equazione di secondo grado", "i coefficienti a (diverso da zero), b e c di a·x² + b·x + c = 0", "<code>Nessuna soluzione reale</code>, oppure <code>x = 2.00</code> se c'è una sola soluzione, oppure le due soluzioni dalla più piccola alla più grande su due righe (<code>x1 = -3.00</code>, <code>x2 = 2.00</code>)", "medio",
     [("a", "a", FL), ("b", "b", FL), ("c", "c", FL)], 'import math\nd = b * b - 4 * a * c\nif d < 0:\n    print("Nessuna soluzione reale")\nelif d == 0:\n    print(f"x = {-b / (2 * a):.2f}")\nelse:\n    x1 = (-b - math.sqrt(d)) / (2 * a)\n    x2 = (-b + math.sqrt(d)) / (2 * a)\n    print(f"x1 = {min(x1, x2):.2f}")\n    print(f"x2 = {max(x1, x2):.2f}")',
     lambda r: r.choice([[1, -1, -6], [1, 2, 1], [1, 0, 4], [2, 3, -2], [r.choice([1, 2, -1]), r.randint(-6, 6), r.randint(-6, 6)]])),
    ("quadrante", "In quale quadrante", "le coordinate x e y di un punto", "<code>primo quadrante</code>, <code>secondo quadrante</code>, <code>terzo quadrante</code>, <code>quarto quadrante</code>, oppure <code>sull'asse x</code>/<code>sull'asse y</code>/<code>origine</code>", "medio",
     [("x", "x", FL), ("y", "y", FL)], 'if x == 0 and y == 0:\n    print("origine")\nelif y == 0:\n    print("sull\'asse x")\nelif x == 0:\n    print("sull\'asse y")\nelif x > 0 and y > 0:\n    print("primo quadrante")\nelif x < 0 < y:\n    print("secondo quadrante")\nelif x < 0 and y < 0:\n    print("terzo quadrante")\nelse:\n    print("quarto quadrante")', lambda r: [r.choice([0, r.randint(-9, 9)]), r.choice([0, r.randint(-9, 9)])]),
    ("biglietto", "Il prezzo del biglietto", "l'età", "il prezzo del museo: gratis sotto i 6 anni, 5 € fino a 17, 12 € fino a 64, 7 € da 65 in su (<code>Biglietto: 12 euro</code> oppure <code>Biglietto: gratis</code>)", "facile",
     [("e", "Età", IN)], 'if e < 6:\n    print("Biglietto: gratis")\nelif e <= 17:\n    print("Biglietto: 5 euro")\nelif e <= 64:\n    print("Biglietto: 12 euro")\nelse:\n    print("Biglietto: 7 euro")', lambda r: [r.choice([3, 6, 17, 18, 64, 65, r.randint(0, 99)])]),
    ("acqua", "Lo stato dell'acqua", "una temperatura in gradi Celsius", "<code>ghiaccio</code> (0 o meno), <code>vapore</code> (100 o più) oppure <code>liquida</code>", "facile",
     [("t", "Temperatura", FL)], 'if t <= 0:\n    print("ghiaccio")\nelif t >= 100:\n    print("vapore")\nelse:\n    print("liquida")', lambda r: [r.choice([0, 100, num(r, -40, 140)])]),
    ("morra", "Sasso, carta, forbici", "la mossa del giocatore 1 e quella del giocatore 2 (<code>sasso</code>, <code>carta</code> o <code>forbici</code>)", "<code>Pareggio</code>, <code>Vince il giocatore 1</code> oppure <code>Vince il giocatore 2</code>", "facile",
     [("a", "Giocatore 1", None), ("b", "Giocatore 2", None)], 'batte = {"sasso": "forbici", "forbici": "carta", "carta": "sasso"}\nif a == b:\n    print("Pareggio")\nelif batte[a] == b:\n    print("Vince il giocatore 1")\nelse:\n    print("Vince il giocatore 2")', lambda r: [r.choice(["sasso", "carta", "forbici"]), r.choice(["sasso", "carta", "forbici"])]),
    ("calcolatrice", "La calcolatrice", "un numero, un operatore (+, -, *, /) e un altro numero, uno per riga", "il risultato con due decimali (<code>Risultato: 7.50</code>); se si divide per zero stampa <code>Errore: divisione per zero</code>, se l'operatore non esiste <code>Operatore non valido</code>", "medio",
     [("a", "Primo numero", FL), ("op", "Operatore", None), ("b", "Secondo numero", FL)], 'if op == "+":\n    print(f"Risultato: {a + b:.2f}")\nelif op == "-":\n    print(f"Risultato: {a - b:.2f}")\nelif op == "*":\n    print(f"Risultato: {a * b:.2f}")\nelif op == "/":\n    if b == 0:\n        print("Errore: divisione per zero")\n    else:\n        print(f"Risultato: {a / b:.2f}")\nelse:\n    print("Operatore non valido")',
     lambda r: [r.randint(-20, 20), r.choice("+-*/^"), r.choice([0, r.randint(-9, 9)])]),
    ("alfabetico", "Chi viene prima", "due parole", "la parola che viene prima in ordine alfabetico senza distinguere maiuscole e minuscole (<code>Prima: casa</code>), oppure <code>Sono uguali</code>", "facile",
     [("a", "Prima parola", None), ("b", "Seconda parola", None)], 'if a.lower() < b.lower():\n    print(f"Prima: {a}")\nelif b.lower() < a.lower():\n    print(f"Prima: {b}")\nelse:\n    print("Sono uguali")', lambda r: [r.choice(PAROLE), r.choice(PAROLE)]),
    ("giorni-mese", "Quanti giorni ha il mese", "il numero del mese (1-12) e l'anno", "<code>31 giorni</code>, tenendo conto degli anni bisestili per febbraio", "medio",
     [("m", "Mese", IN), ("a", "Anno", IN)], 'if m == 2:\n    if a % 4 == 0 and (a % 100 != 0 or a % 400 == 0):\n        g = 29\n    else:\n        g = 28\nelif m in (4, 6, 9, 11):\n    g = 30\nelse:\n    g = 31\nprint(f"{g} giorni")', lambda r: [r.randint(1, 12), r.choice([1900, 2000, 2023, 2024])]),
    ("orario-valido", "Orario valido", "un orario scritto come <code>hh:mm</code>", "<code>valido</code> se le ore sono da 0 a 23 e i minuti da 0 a 59, altrimenti <code>non valido</code>", "medio",
     [("s", "Orario", None)], 'parti = s.split(":")\nif len(parti) == 2 and parti[0].isdigit() and parti[1].isdigit() and int(parti[0]) < 24 and int(parti[1]) < 60:\n    print("valido")\nelse:\n    print("non valido")', lambda r: [r.choice(["08:30", "23:59", "24:00", "12:60", "7:5", "ab:cd", "12-30", f"{r.randint(0, 30)}:{r.randint(0, 70)}"])]),
    ("password", "Password sicura", "una password", "<code>sicura</code> se ha almeno 8 caratteri, almeno una cifra e almeno una maiuscola; altrimenti <code>debole</code>", "medio",
     [("p", "Password", None)], 'cifra = any(c.isdigit() for c in p)\nmaiuscola = any(c.isupper() for c in p)\nif len(p) >= 8 and cifra and maiuscola:\n    print("sicura")\nelse:\n    print("debole")', lambda r: [r.choice(["ciao", "Password1", "password12", "PASSWORD", "Sapienza2026", "Ab3", "abcdefgH9"])]),
    ("spedizione", "Il costo della spedizione", "il totale dell'ordine e il peso in kg", "il costo della spedizione: gratis da 50 € in su, altrimenti 5 € fino a 2 kg e 9 € oltre (<code>Spedizione: 5 euro</code> o <code>Spedizione: gratis</code>)", "facile",
     [("tot", "Totale", FL), ("kg", "Peso", FL)], 'if tot >= 50:\n    print("Spedizione: gratis")\nelif kg <= 2:\n    print("Spedizione: 5 euro")\nelse:\n    print("Spedizione: 9 euro")', lambda r: [r.choice([49.99, 50, num(r, 5, 120, 2)]), r.choice([2, num(r, 0.2, 10)])]),
    ("bmi-categoria", "Sottopeso, normopeso o sovrappeso", "peso in kg e altezza in metri", "il BMI con un decimale e la categoria su due righe: sotto 18.5 <code>sottopeso</code>, sotto 25 <code>normopeso</code>, sotto 30 <code>sovrappeso</code>, altrimenti <code>obesità</code>", "facile",
     [("p", "Peso", FL), ("h", "Altezza", FL)], 'bmi = p / h ** 2\nprint(f"BMI: {bmi:.1f}")\nif bmi < 18.5:\n    print("sottopeso")\nelif bmi < 25:\n    print("normopeso")\nelif bmi < 30:\n    print("sovrappeso")\nelse:\n    print("obesità")', lambda r: [num(r, 40, 130), num(r, 1.5, 2.0, 2)]),
    ("dadi", "Il lancio di due dadi", "i valori di due dadi (da 1 a 6)", "la somma (<code>Somma: 7</code>) e, sulla riga dopo, <code>Doppio!</code> se i dadi sono uguali oppure <code>Sette!</code> se la somma è 7 (altrimenti nient'altro)", "facile",
     [("a", "Dado 1", IN), ("b", "Dado 2", IN)], 'print(f"Somma: {a + b}")\nif a == b:\n    print("Doppio!")\nelif a + b == 7:\n    print("Sette!")', lambda r: [r.randint(1, 6), r.randint(1, 6)]),
    ("generazione", "Che generazione sei", "l'anno di nascita", "<code>Baby boomer</code> (1946-1964), <code>Generazione X</code> (1965-1980), <code>Millennial</code> (1981-1996), <code>Generazione Z</code> (1997-2012), <code>Generazione Alpha</code> dal 2013, altrimenti <code>Altra generazione</code>", "facile",
     [("a", "Anno", IN)], 'if 1946 <= a <= 1964:\n    print("Baby boomer")\nelif 1965 <= a <= 1980:\n    print("Generazione X")\nelif 1981 <= a <= 1996:\n    print("Millennial")\nelif 1997 <= a <= 2012:\n    print("Generazione Z")\nelif a >= 2013:\n    print("Generazione Alpha")\nelse:\n    print("Altra generazione")', lambda r: [r.randint(1930, 2020)]),
    ("taxi", "La corsa in taxi", "i km percorsi", "il costo con due decimali: 3.50 € di partenza, 1.20 €/km per i primi 10 km e 0.90 €/km per quelli dopo (<code>Costo: 15.50</code>)", "medio",
     [("km", "Chilometri", FL)], 'if km <= 10:\n    c = 3.5 + km * 1.2\nelse:\n    c = 3.5 + 10 * 1.2 + (km - 10) * 0.9\nprint(f"Costo: {c:.2f}")', lambda r: [r.choice([0, 10, num(r, 1, 40)])]),
    ("indovina-una", "Indovina il numero (un tentativo)", "un tentativo", "<code>Troppo alto</code>, <code>Troppo basso</code> o <code>Indovinato!</code> rispetto al numero segreto 42, scritto nel programma", "facile",
     [("t", "Tentativo", IN)], 'segreto = 42\nif t > segreto:\n    print("Troppo alto")\nelif t < segreto:\n    print("Troppo basso")\nelse:\n    print("Indovinato!")', lambda r: [r.choice([42, r.randint(1, 100)])]),
    ("stipendio", "Lo stipendio con gli straordinari", "le ore lavorate nella settimana e la paga oraria", "lo stipendio con due decimali; le ore oltre 40 sono pagate una volta e mezza (<code>Stipendio: 690.00</code>)", "facile",
     [("ore", "Ore", FL), ("paga", "Paga oraria", FL)], 'if ore <= 40:\n    s = ore * paga\nelse:\n    s = 40 * paga + (ore - 40) * paga * 1.5\nprint(f"Stipendio: {s:.2f}")', lambda r: [r.choice([40, r.randint(10, 60)]), r.choice([9, 12.5, 15, 20])]),
]
for slug, title, cosa, out, d, inputs, body, gen in DEC:
    prog(slug, title, 3, d, f"<p>Scrivi un programma che legge {cosa} e stampa {out}.</p>", inputs, body, gen)

# multipli e divisibilità: una famiglia
for k in (3, 4, 5, 7, 9, 11):
    prog(f"multiplo-{k}", f"Multiplo di {k}", 3, "facile", f"<p>Scrivi un programma che legge un intero e stampa <code>multiplo di {k}</code> oppure <code>non multiplo di {k}</code>.</p>",
         [("n", "Numero", IN)], f'if n % {k} == 0:\n    print("multiplo di {k}")\nelse:\n    print("non multiplo di {k}")', lambda r, k=k: [r.choice([k * r.randint(-20, 20), r.randint(-200, 200)])])
for a, b in ((2, 3), (3, 5), (4, 6), (5, 7)):
    prog(f"divisibile-{a}-{b}", f"Divisibile per {a} e per {b}", 3, "facile",
         f"<p>Scrivi un programma che legge un intero e stampa <code>entrambi</code> se è divisibile per {a} e per {b}, <code>solo {a}</code>, <code>solo {b}</code> oppure <code>nessuno</code>.</p>",
         [("n", "Numero", IN)], f'if n % {a} == 0 and n % {b} == 0:\n    print("entrambi")\nelif n % {a} == 0:\n    print("solo {a}")\nelif n % {b} == 0:\n    print("solo {b}")\nelse:\n    print("nessuno")', lambda r, a=a, b=b: [r.choice([a * b * r.randint(1, 9), a * r.randint(1, 30), b * r.randint(1, 30), r.randint(1, 300)])])

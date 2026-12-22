# PYTHONLE — esercizi "programma" per C e C++: il programma completo legge da stdin e stampa.
# Ogni famiglia scrive la stessa logica per i due linguaggi con Codice (lettura e stampa cambiano da sole).
# Le famiglie seguono il video di Bro Code (calcolatrici, convertitori, carrello, banca, quiz…) e CS50 (Mario, cifrario…).
from .codice import Codice
from .core import rng


def casi(gen, seed, n=6):
    """n casi di test diversi. Se gen accetta anche l'indice del caso, può alternare i tipi di input (gen(r, i))."""
    r, out, visti = rng(seed), [], set()
    due = gen.__code__.co_argcount - len(gen.__defaults__ or ()) >= 2
    for k in range(n * 30):
        x = [str(v) for v in (gen(r, len(out)) if due else gen(r))]
        if tuple(x) not in visti:
            visti.add(tuple(x))
            out.append(x)
        if len(out) == n:
            break
    return out


def K(L):
    return Codice(L)


def code(x):
    return f"<code>{x}</code>"


# ------------------------------------------------------------------ capitolo 2: formule (input → un risultato)
FORMULE = [
    # id, titolo, input [(tipo, nome, descrizione)], calcolo [righe], stampa, gen, testo dell'output
    ("area-rettangolo", "Area del rettangolo", [("double", "b", "la base"), ("double", "h", "l'altezza")], [], "Area: {b * h:f}",
     lambda r: [r.randint(1, 50), r.randint(1, 50)], "l'area con due decimali"),
    ("perimetro-rettangolo", "Perimetro del rettangolo", [("double", "b", "la base"), ("double", "h", "l'altezza")], [], "Perimetro: {2 * (b + h):f}",
     lambda r: [r.randint(1, 50), r.randint(1, 50)], "il perimetro con due decimali"),
    ("area-triangolo", "Area del triangolo", [("double", "b", "la base"), ("double", "h", "l'altezza")], [], "Area: {b * h / 2:f}",
     lambda r: [r.randint(1, 40), r.randint(1, 40)], "l'area con due decimali"),
    ("area-cerchio", "Area del cerchio", [("double", "r", "il raggio")], ["double pi = 3.14159265358979;"], "Area: {pi * r * r:f}",
     lambda r: [r.randint(1, 30)], "l'area (usa pi = 3.14159265358979) con due decimali"),
    ("circonferenza", "La circonferenza", [("double", "r", "il raggio")], ["double pi = 3.14159265358979;"], "Circonferenza: {2 * pi * r:f}",
     lambda r: [r.randint(1, 30)], "la circonferenza con due decimali (pi = 3.14159265358979)"),
    ("volume-cubo", "Volume del cubo", [("double", "l", "il lato")], [], "Volume: {l * l * l:f}", lambda r: [r.randint(1, 20)], "il volume con due decimali"),
    ("volume-sfera", "Volume della sfera", [("double", "r", "il raggio")], ["double pi = 3.14159265358979;"], "Volume: {4.0 / 3.0 * pi * r * r * r:f}",
     lambda r: [r.randint(1, 15)], "il volume (4/3 · pi · r³) con due decimali"),
    ("volume-cilindro", "Volume del cilindro", [("double", "r", "il raggio"), ("double", "h", "l'altezza")], ["double pi = 3.14159265358979;"],
     "Volume: {pi * r * r * h:f}", lambda r: [r.randint(1, 15), r.randint(1, 30)], "il volume con due decimali"),
    ("km-miglia", "Da chilometri a miglia", [("double", "km", "una distanza in km")], [], "{km / 1.609344:f} miglia",
     lambda r: [r.randint(1, 500)], "la distanza in miglia (1 miglio = 1.609344 km), come <code>31.07 miglia</code>"),
    ("celsius-fahrenheit", "Da Celsius a Fahrenheit", [("double", "c", "una temperatura in °C")], [], "{c * 9 / 5 + 32:f} F",
     lambda r: [r.randint(-30, 45)], "la temperatura in Fahrenheit (F = C · 9/5 + 32), come <code>98.60 F</code>"),
    ("fahrenheit-celsius", "Da Fahrenheit a Celsius", [("double", "f", "una temperatura in °F")], [], "{(f - 32) * 5 / 9:f} C",
     lambda r: [r.randint(-20, 110)], "la temperatura in Celsius, come <code>37.00 C</code>"),
    ("kg-libbre", "Da chili a libbre", [("double", "kg", "un peso in kg")], [], "{kg * 2.20462:f} lbs",
     lambda r: [r.randint(1, 150)], "il peso in libbre (1 kg = 2.20462 lbs), come nel convertitore del video"),
    ("libbre-kg", "Da libbre a chili", [("double", "lb", "un peso in libbre")], [], "{lb / 2.20462:f} kg",
     lambda r: [r.randint(1, 300)], "il peso in kg (1 kg = 2.20462 lbs)"),
    ("media-tre", "Media di tre voti", [("double", "a", "il primo voto"), ("double", "b", "il secondo"), ("double", "c", "il terzo")], [],
     "Media: {(a + b + c) / 3:f}", lambda r: [r.randint(18, 30) for _ in range(3)], "la media con due decimali"),
    ("iva", "Prezzo con IVA", [("double", "p", "un prezzo senza IVA")], [], "Con IVA: {p * 1.22:f}",
     lambda r: [r.randint(1, 999)], "il prezzo con l'IVA al 22% con due decimali"),
    ("sconto", "Prezzo scontato", [("double", "p", "il prezzo"), ("double", "s", "lo sconto in percentuale")], [],
     "Prezzo scontato: {p * (100 - s) / 100:f}", lambda r: [r.randint(10, 500), r.choice([5, 10, 15, 20, 25, 30, 50])], "il prezzo scontato con due decimali"),
    ("interesse-semplice", "Interesse semplice", [("double", "c", "il capitale"), ("double", "t", "il tasso annuo in percentuale"), ("int", "anni", "gli anni")], [],
     "Interesse: {c * t / 100 * anni:f}", lambda r: [r.randint(100, 10000), r.randint(1, 8), r.randint(1, 10)], "l'interesse semplice maturato con due decimali"),
    ("interesse-composto", "Interesse composto", [("double", "c", "il capitale"), ("double", "t", "il tasso annuo in percentuale"), ("int", "anni", "gli anni")],
     ["double totale = c * pow(1 + t / 100, anni);"], "Totale: {totale:f}", lambda r: [r.randint(100, 10000), r.randint(1, 8), r.randint(1, 20)],
     "il capitale finale con interesse composto annuo (c · (1 + t/100)<sup>anni</sup>), come nel progetto del video"),
    ("velocita", "Velocità media", [("double", "km", "i km percorsi"), ("double", "ore", "le ore impiegate")], [], "Velocità: {km / ore:f} km/h",
     lambda r: [r.randint(10, 900), r.randint(1, 12)], "la velocità media con due decimali"),
    ("bmi", "Indice di massa corporea", [("double", "peso", "il peso in kg"), ("double", "alt", "l'altezza in metri")], [], "BMI: {peso / (alt * alt):f}",
     lambda r: [r.randint(45, 110), r.choice([1.55, 1.62, 1.70, 1.75, 1.80, 1.88])], "il BMI (peso / altezza²) con due decimali"),
    ("ipotenusa", "L'ipotenusa", [("double", "a", "il primo cateto"), ("double", "b", "il secondo cateto")], ["double c = sqrt(a * a + b * b);"],
     "Ipotenusa: {c:f}", lambda r: [r.randint(1, 30), r.randint(1, 30)], "l'ipotenusa con due decimali (come il progetto del video)"),
    ("consumo", "Consumo dell'auto", [("double", "litri", "i litri di carburante"), ("double", "km", "i km percorsi")], [], "{litri / km * 100:f} l/100km",
     lambda r: [r.randint(10, 60), r.randint(150, 900)], "il consumo in litri ogni 100 km con due decimali"),
    ("trapezio", "Area del trapezio", [("double", "B", "la base maggiore"), ("double", "b", "la base minore"), ("double", "h", "l'altezza")], [],
     "Area: {(B + b) * h / 2:f}", lambda r: [r.randint(10, 40), r.randint(1, 9), r.randint(1, 20)], "l'area con due decimali"),
    ("euro-dollari", "Cambio euro dollari", [("double", "eur", "un importo in euro"), ("double", "cambio", "il cambio (dollari per un euro)")], [],
     "{eur * cambio:f} dollari", lambda r: [r.randint(1, 1000), r.choice([1.05, 1.08, 1.1, 1.12])], "l'importo in dollari con due decimali"),
    ("media-pesata", "Media pesata", [("double", "v1", "il primo voto"), ("int", "c1", "i suoi crediti"), ("double", "v2", "il secondo voto"), ("int", "c2", "i suoi crediti")], [],
     "Media: {(v1 * c1 + v2 * c2) / (c1 + c2):f}", lambda r: [r.randint(18, 30), r.choice([6, 9, 12]), r.randint(18, 30), r.choice([6, 9, 12])],
     "la media pesata sui crediti con due decimali"),
    ("carrello", "Carrello della spesa", [("double", "prezzo", "il prezzo di un articolo"), ("int", "quanti", "la quantità")], [],
     "Totale: {prezzo * quanti:f} euro", lambda r: [r.choice([0.99, 1.5, 2.49, 3.2, 9.99, 15]), r.randint(1, 12)],
     "il totale con due decimali, come il carrello della spesa del video"),
]

INTERI = [
    ("divisione-resto", "Divisione intera e resto", [("int", "a", "il dividendo"), ("int", "b", "il divisore (diverso da 0)")], [],
     ["Quoziente: {a / b:d}", "Resto: {a % b:d}"], lambda r: [r.randint(1, 200), r.randint(1, 15)], "il quoziente intero e il resto, su due righe"),
    ("ore-minuti", "Da minuti a ore", [("int", "m", "un numero di minuti")], [], ["{m / 60:d} ore e {m % 60:d} minuti"],
     lambda r: [r.randint(0, 1500)], "quante ore e minuti sono, come <code>2 ore e 5 minuti</code>"),
    ("secondi-hms", "Secondi in ore, minuti e secondi", [("int", "s", "un numero di secondi")], [],
     ["{s / 3600:d}:{s / 60 % 60:d}:{s % 60:d}"], lambda r: [r.randint(0, 90000)], "la durata come <code>ore:minuti:secondi</code> (senza zeri davanti)"),
    ("giorni-settimane", "Giorni e settimane", [("int", "g", "un numero di giorni")], [], ["{g / 7:d} settimane e {g % 7:d} giorni"],
     lambda r: [r.randint(0, 400)], "quante settimane e giorni sono"),
    ("ultima-cifra", "L'ultima cifra", [("int", "n", "un intero positivo")], [], ["Ultima cifra: {n % 10:d}"],
     lambda r: [r.randint(1, 99999)], "l'ultima cifra (con %)"),
    ("somma-cifre-3", "Somma delle tre cifre", [("int", "n", "un numero di tre cifre")], [], ["Somma: {n / 100 + n / 10 % 10 + n % 10:d}"],
     lambda r: [r.randint(100, 999)], "la somma delle sue cifre, con / e %"),
    ("scambio", "Scambio di variabili", [("int", "a", "il primo numero"), ("int", "b", "il secondo")], ["int tmp = a;", "a = b;", "b = tmp;"],
     ["a = {a:d}, b = {b:d}"], lambda r: [r.randint(-50, 50), r.randint(-50, 50)], "i due valori dopo averli scambiati con una variabile d'appoggio"),
    ("monete", "Il resto in monete", [("int", "c", "un resto in centesimi")],
     ["int da50 = c / 50;", "c = c % 50;", "int da20 = c / 20;", "c = c % 20;", "int da10 = c / 10;", "c = c % 10;", "int da5 = c / 5;", "c = c % 5;"],
     ["50: {da50:d}", "20: {da20:d}", "10: {da10:d}", "5: {da5:d}", "1: {c:d}"], lambda r: [r.randint(0, 300)],
     "quante monete da 50, 20, 10, 5 e 1 centesimo servono (prima le più grandi), una riga per taglio come <code>50: 2</code>"),
    ("euro-centesimi", "Euro e centesimi", [("int", "c", "un importo in centesimi")], [], ["{c / 100:d} euro e {c % 100:d} centesimi"],
     lambda r: [r.randint(0, 99999)], "l'importo in euro e centesimi"),
]

CONVERSIONI = [("cm", "m", 100, "centimetri", "metri"), ("m", "km", 1000, "metri", "chilometri"), ("g", "kg", 1000, "grammi", "chili"),
               ("ml", "l", 1000, "millilitri", "litri"), ("min", "h", 60, "minuti", "ore"), ("s", "min", 60, "secondi", "minuti"),
               ("mm", "cm", 10, "millimetri", "centimetri"), ("byte", "KB", 1024, "byte", "kilobyte"), ("KB", "MB", 1024, "kilobyte", "megabyte"),
               ("h", "giorni", 24, "ore", "giorni"), ("cent", "euro", 100, "centesimi", "euro"), ("giorni", "anni", 365, "giorni", "anni")]


def formule(R, L):
    for id, title, ins, calc, out, gen, desc in FORMULE:
        k = K(L).include(c="math.h", cpp="cmath")
        for tipo, n, _ in ins:
            k.leggi(tipo, n)
        k.ln(*calc)
        k.stampa(out)
        lett = ", ".join(f"{d} ({code(n)})" for _, n, d in ins)
        R.P(f"f2-{id}", title, 2, "facile", f"<p>Leggi {lett} e stampa {desc}.</p>", k.testo(), casi(gen, L + id))
    for id, title, ins, calc, outs, gen, desc in INTERI:
        k = K(L)
        for tipo, n, _ in ins:
            k.leggi(tipo, n)
        k.ln(*calc)
        for o in outs:
            k.stampa(o)
        lett = ", ".join(f"{d} ({code(n)})" for _, n, d in ins)
        R.P(f"i2-{id}", title, 2, "facile" if len(calc) < 3 else "medio", f"<p>Leggi {lett} e stampa {desc}.</p>", k.testo(), casi(gen, L + id))
    for a, b, f, na, nb in CONVERSIONI:
        k = K(L).leggi("double", "x").stampa(f"{{x / {f}:f}} {b}")
        R.P(f"conv2-{a}-{b}", f"Da {na} a {nb}", 2, "facile", f"<p>Leggi una quantità in {na} e stampala in {nb} con due decimali, come <code>1.50 {b}</code> (1 {b} = {f} {a}).</p>",
            k.testo(), casi(lambda r: [r.randint(1, f * 20)], L + a + b))


# ------------------------------------------------------------------ capitolo 3: decisioni
def decisioni(R, L):
    def P(id, title, diff, text, k, gen):
        R.P(f"d3-{id}", title, 3, diff, text, k.testo(), casi(gen, L + id))

    k = K(L).leggi("int", "n").ln("if (n % 2 == 0) {", "    " + K(L).s("pari"), "} else {", "    " + K(L).s("dispari"), "}")
    P("pari-dispari", "Pari o dispari", "facile", "<p>Leggi un intero e stampa <code>pari</code> o <code>dispari</code>.</p>", k, lambda r: [r.randint(-100, 100)])
    k = K(L).leggi("int", "n").ln("if (n > 0) {", "    " + K(L).s("positivo"), "} else if (n < 0) {", "    " + K(L).s("negativo"), "} else {", "    " + K(L).s("zero"), "}")
    P("segno", "Positivo, negativo o zero", "facile", "<p>Leggi un intero e stampa <code>positivo</code>, <code>negativo</code> o <code>zero</code>.</p>", k,
      lambda r: [r.choice([0, r.randint(-99, -1), r.randint(1, 99)])])
    k = K(L).leggi("int", "a", "b").ln("int m = a;", "if (b > m) {", "    m = b;", "}").stampa("Massimo: {m:d}")
    P("max2", "Il maggiore di due", "facile", "<p>Leggi due interi e stampa il maggiore, come <code>Massimo: 7</code>.</p>", k, lambda r: [r.randint(-50, 50), r.randint(-50, 50)])
    k = K(L).leggi("int", "a", "b", "c").ln("int m = a;", "if (b > m) {", "    m = b;", "}", "if (c > m) {", "    m = c;", "}").stampa("Massimo: {m:d}")
    P("max3", "Il maggiore di tre", "facile", "<p>Leggi tre interi e stampa il maggiore, come <code>Massimo: 9</code>.</p>", k, lambda r: [r.randint(-50, 50) for _ in range(3)])
    k = K(L).leggi("int", "a", "b", "c").ln("int m = a;", "if (b < m) {", "    m = b;", "}", "if (c < m) {", "    m = c;", "}").stampa("Minimo: {m:d}")
    P("min3", "Il minore di tre", "facile", "<p>Leggi tre interi e stampa il minore, come <code>Minimo: 2</code>.</p>", k, lambda r: [r.randint(-50, 50) for _ in range(3)])
    k = K(L).leggi("int", "a", "b", "c").ln("int t;", "if (a > b) { t = a; a = b; b = t; }", "if (b > c) { t = b; b = c; c = t; }", "if (a > b) { t = a; a = b; b = t; }").stampa("{a:d} {b:d} {c:d}")
    P("ordina3", "Tre numeri in ordine", "medio", "<p>Leggi tre interi e stampali in ordine crescente separati da spazi, senza usare array né funzioni di ordinamento.</p>", k,
      lambda r: [r.randint(-30, 30) for _ in range(3)])
    k = K(L).leggi("int", "a").ln("if ((a % 4 == 0 && a % 100 != 0) || a % 400 == 0) {", "    " + K(L).s("{a:d} è bisestile"), "} else {", "    " + K(L).s("{a:d} non è bisestile"), "}")
    P("bisestile", "Anno bisestile", "facile", "<p>Leggi un anno e stampa <code>2024 è bisestile</code> oppure <code>2023 non è bisestile</code> (divisibile per 4 ma non per 100, a meno che lo sia per 400).</p>", k,
      lambda r: [r.choice([1900, 2000, 2024, 2023, 2100, 1996, r.randint(1800, 2400)])])
    k = K(L).leggi("int", "v").ln('if (v < 6) {', "    " + K(L).s("insufficiente"), "} else if (v == 6) {", "    " + K(L).s("sufficiente"), "} else if (v == 7) {",
                                  "    " + K(L).s("buono"), "} else if (v == 8) {", "    " + K(L).s("distinto"), "} else {", "    " + K(L).s("ottimo"), "}")
    P("giudizio", "Il giudizio del compito", "facile", "<p>Leggi un voto in decimi (da 0 a 10) e stampa <code>insufficiente</code> sotto 6, <code>sufficiente</code> con 6, <code>buono</code> con 7, <code>distinto</code> con 8, <code>ottimo</code> da 9.</p>", k,
      lambda r: [r.choice([2, 5, 6, 7, 8, 9, 10, r.randint(0, 10)])])
    k = K(L).leggi("int", "p").ln("char v;", "if (p >= 90) {", "    v = 'A';", "} else if (p >= 80) {", "    v = 'B';", "} else if (p >= 70) {", "    v = 'C';", "} else if (p >= 60) {", "    v = 'D';", "} else {", "    v = 'F';", "}").stampa("Voto: {v:c}")
    P("lettera", "Dal punteggio alla lettera", "facile", "<p>Leggi un punteggio da 0 a 100 e stampa la lettera: A da 90, B da 80, C da 70, D da 60, altrimenti F (<code>Voto: B</code>).</p>", k, lambda r: [r.randint(0, 100)])
    k = K(L).leggi("int", "a", "b", "c").ln("if (a + b <= c || a + c <= b || b + c <= a) {", "    " + K(L).s("non è un triangolo"), "} else if (a == b && b == c) {", "    " + K(L).s("equilatero"),
                                           "} else if (a == b || b == c || a == c) {", "    " + K(L).s("isoscele"), "} else {", "    " + K(L).s("scaleno"), "}")
    P("triangolo", "Che triangolo è?", "medio", "<p>Leggi tre lati interi e stampa <code>non è un triangolo</code> (se un lato è maggiore o uguale alla somma degli altri due), oppure <code>equilatero</code>, <code>isoscele</code> o <code>scaleno</code>.</p>", k,
      lambda r: r.choice([[5, 5, 5], [3, 4, 5], [5, 5, 8], [1, 2, 9], [r.randint(1, 10), r.randint(1, 10), r.randint(1, 10)]]))
    k = K(L).include(c="math.h", cpp="cmath").leggi("double", "a", "b", "c").ln("double d = b * b - 4 * a * c;", "if (d < 0) {", "    " + K(L).s("nessuna soluzione reale"), "} else if (d == 0) {",
                                                                          "    " + K(L).s("x = {-b / (2 * a):f}"), "} else {", "    " + K(L).s("x1 = {(-b + sqrt(d)) / (2 * a):f}"), "    " + K(L).s("x2 = {(-b - sqrt(d)) / (2 * a):f}"), "}")
    P("secondo-grado", "Equazione di secondo grado", "medio", "<p>Leggi i coefficienti <code>a</code> (diverso da 0), <code>b</code>, <code>c</code> di a·x² + b·x + c = 0. Se il discriminante è negativo stampa <code>nessuna soluzione reale</code>; se è zero <code>x = …</code>; altrimenti <code>x1 = …</code> (con +√Δ) e <code>x2 = …</code>, con due decimali.</p>", k,
      lambda r: r.choice([[1, -3, 2], [1, 2, 1], [1, 0, 4], [2, 5, -3], [r.randint(1, 5), r.randint(-9, 9), r.randint(-9, 9)]]))
    k = K(L).leggi("double", "a").ln("char op;").ln(*(['scanf(" %c", &op);'] if L == "c" else ["cin >> op;"])).leggi("double", "b").ln(
        "switch (op) {", "    case '+': " + K(L).s("{a + b:f}"), "        break;", "    case '-': " + K(L).s("{a - b:f}"), "        break;", "    case '*': " + K(L).s("{a * b:f}"), "        break;",
        "    case '/':", "        if (b == 0) {", "            " + K(L).s("divisione per zero"), "        } else {", "            " + K(L).s("{a / b:f}"), "        }", "        break;",
        "    default: " + K(L).s("operatore non valido"), "}")
    P("calcolatrice", "Calcolatrice", "medio", "<p>Leggi un numero, un operatore (<code>+ - * /</code>) e un altro numero, e stampa il risultato con due decimali usando <code>switch</code>, come la calcolatrice del video. Per la divisione per zero stampa <code>divisione per zero</code>, per un operatore diverso <code>operatore non valido</code>.</p>", k,
      lambda r: [r.randint(-20, 50), r.choice("+-*/"), r.choice([0, r.randint(1, 20)])])
    k = K(L).leggi("double", "x").ln("char u;").ln(*(['scanf(" %c", &u);'] if L == "c" else ["cin >> u;"])).ln(
        "if (u == 'K' || u == 'k') {", "    " + K(L).s("{x * 2.20462:f} lbs"), "} else if (u == 'L' || u == 'l') {", "    " + K(L).s("{x / 2.20462:f} kg"), "} else {", "    " + K(L).s("unità non valida"), "}")
    P("convertitore-peso", "Convertitore di peso", "facile", "<p>Leggi un peso e una lettera: <code>K</code> se è in kg (stampa le libbre, come <code>22.05 lbs</code>), <code>L</code> se è in libbre (stampa i kg). Accetta anche le minuscole; per un'altra lettera stampa <code>unità non valida</code>. 1 kg = 2.20462 lbs.</p>", k,
      lambda r: [r.randint(1, 200), r.choice("KkLlX")])
    k = K(L).leggi("double", "m").ln("if (m >= 8.0) {", "    " + K(L).s("Distruzione di molti edifici"), "} else if (m >= 7.0) {", "    " + K(L).s("Molti edifici crollano"), "} else if (m >= 6.0) {",
                                     "    " + K(L).s("Molti edifici danneggiati"), "} else if (m >= 4.5) {", "    " + K(L).s("Danni agli edifici deboli"), "} else {", "    " + K(L).s("Nessun danno"), "}")
    P("richter", "La scala Richter", "facile", "<p>Leggi una magnitudo e stampa la descrizione: <code>Distruzione di molti edifici</code> da 8.0, <code>Molti edifici crollano</code> da 7.0, <code>Molti edifici danneggiati</code> da 6.0, <code>Danni agli edifici deboli</code> da 4.5, altrimenti <code>Nessun danno</code>.</p>", k,
      lambda r: [r.choice([2.5, 4.5, 5.0, 6.0, 6.9, 7.3, 8.0, 9.1])])
    k = K(L).leggi("double", "r").ln("double t;", "if (r <= 15000) {", "    t = r * 0.23;", "} else if (r <= 28000) {", "    t = 15000 * 0.23 + (r - 15000) * 0.25;", "} else {", "    t = 15000 * 0.23 + 13000 * 0.25 + (r - 28000) * 0.35;", "}").stampa("Imposta: {t:f}")
    P("scaglioni", "Imposta a scaglioni", "medio", "<p>Leggi un reddito e stampa l'imposta con due decimali: 23% fino a 15000, 25% sulla parte fra 15000 e 28000, 35% sulla parte oltre 28000.</p>", k,
      lambda r: [r.choice([10000, 15000, 20000, 28000, 40000, r.randint(0, 80000)])])
    k = K(L).leggi("int", "m").ln("int g;", "if (m == 2) {", "    g = 28;", "} else if (m == 4 || m == 6 || m == 9 || m == 11) {", "    g = 30;", "} else {", "    g = 31;", "}").stampa("{g:d} giorni")
    P("giorni-mese", "I giorni del mese", "facile", "<p>Leggi il numero di un mese (1–12, anno non bisestile) e stampa quanti giorni ha, come <code>30 giorni</code>.</p>", k, lambda r: [r.randint(1, 12)])
    k = K(L).leggi("int", "eta").ln("if (eta < 13) {", "    " + K(L).s("bambino"), "} else if (eta < 18) {", "    " + K(L).s("adolescente"), "} else if (eta < 65) {", "    " + K(L).s("adulto"), "} else {", "    " + K(L).s("anziano"), "}")
    P("eta", "La fascia d'età", "facile", "<p>Leggi un'età e stampa <code>bambino</code> sotto i 13 anni, <code>adolescente</code> sotto i 18, <code>adulto</code> sotto i 65, altrimenti <code>anziano</code>.</p>", k,
      lambda r: [r.choice([5, 12, 13, 17, 18, 40, 64, 65, 80])])
    k = K(L).leggi("double", "t").ln("if (t <= 0) {", "    " + K(L).s("ghiaccio"), "} else if (t < 100) {", "    " + K(L).s("liquida"), "} else {", "    " + K(L).s("vapore"), "}")
    P("acqua", "Lo stato dell'acqua", "facile", "<p>Leggi una temperatura in °C e stampa lo stato dell'acqua: <code>ghiaccio</code> fino a 0, <code>liquida</code> sotto 100, altrimenti <code>vapore</code>.</p>", k,
      lambda r: [r.choice([-10, 0, 1, 37, 99, 100, 120])])
    k = K(L).leggi("int", "h", "m").ln("if (h >= 0 && h < 24 && m >= 0 && m < 60) {", "    " + K(L).s("orario valido"), "} else {", "    " + K(L).s("orario non valido"), "}")
    P("orario", "Orario valido", "facile", "<p>Leggi ore e minuti e stampa <code>orario valido</code> se le ore sono fra 0 e 23 e i minuti fra 0 e 59, altrimenti <code>orario non valido</code>.</p>", k,
      lambda r: [r.choice([0, 12, 23, 24, -1]), r.choice([0, 30, 59, 60])])
    k = K(L).leggi("int", "a", "b").ln("if (a % b == 0) {", "    " + K(L).s("{a:d} è multiplo di {b:d}"), "} else {", "    " + K(L).s("{a:d} non è multiplo di {b:d}"), "}")
    P("multiplo-di", "Multiplo di un altro", "facile", "<p>Leggi due interi positivi <code>a</code> e <code>b</code> e stampa <code>12 è multiplo di 4</code> oppure <code>12 non è multiplo di 5</code>.</p>", k,
      lambda r: [r.randint(1, 100), r.randint(1, 12)])
    k = K(L).leggi("double", "spesa").ln("double s = 0;", "if (spesa >= 100) {", "    s = 0.15;", "} else if (spesa >= 50) {", "    s = 0.10;", "} else if (spesa >= 20) {", "    s = 0.05;", "}").stampa("Da pagare: {spesa * (1 - s):f}")
    P("sconto-fasce", "Sconto a fasce", "facile", "<p>Leggi una spesa e stampa quanto si paga con due decimali: sconto del 15% da 100 euro, del 10% da 50, del 5% da 20, nessuno sotto.</p>", k,
      lambda r: [r.choice([10, 20, 35, 50, 75, 100, 250])])
    k = K(L).leggi("int", "a").ln("int s = (a - 1) / 100 + 1;").stampa("Secolo: {s:d}")
    P("secolo", "Il secolo", "facile", "<p>Leggi un anno (positivo) e stampa il secolo, come <code>Secolo: 21</code> per il 2024 e <code>Secolo: 20</code> per il 2000.</p>", k,
      lambda r: [r.choice([1, 100, 101, 1900, 1901, 2000, 2024, r.randint(1, 3000)])])
    k = K(L).leggi("int", "x", "y").ln("if (x > 0 && y > 0) {", "    " + K(L).s("primo quadrante"), "} else if (x < 0 && y > 0) {", "    " + K(L).s("secondo quadrante"), "} else if (x < 0 && y < 0) {",
                                       "    " + K(L).s("terzo quadrante"), "} else if (x > 0 && y < 0) {", "    " + K(L).s("quarto quadrante"), "} else {", "    " + K(L).s("su un asse"), "}")
    P("quadrante", "Il quadrante", "facile", "<p>Leggi le coordinate x e y di un punto e stampa in quale quadrante si trova (<code>primo quadrante</code> … <code>quarto quadrante</code>) oppure <code>su un asse</code>.</p>", k,
      lambda r: [r.choice([-5, 0, 3]), r.choice([-2, 0, 7])])
    # famiglie parametriche
    for kk in range(2, 14):
        k = K(L).leggi("int", "n").ln(f"if (n % {kk} == 0) {{", "    " + K(L).s(f"multiplo di {kk}"), "} else {", "    " + K(L).s(f"non multiplo di {kk}"), "}")
        P(f"multiplo-{kk}", f"Multiplo di {kk}", "facile", f"<p>Leggi un intero e stampa <code>multiplo di {kk}</code> oppure <code>non multiplo di {kk}</code>.</p>", k,
          lambda r, i, kk=kk: [kk * r.randint(-9, 20) if i % 2 == 0 else kk * r.randint(-9, 20) + r.randint(1, kk - 1)])
    for a, b in [(2, 3), (3, 5), (2, 5), (4, 6), (3, 7), (5, 7)]:
        k = K(L).leggi("int", "n").ln(f"if (n % {a} == 0 && n % {b} == 0) {{", "    " + K(L).s(f"divisibile per {a} e per {b}"), f"}} else if (n % {a} == 0 || n % {b} == 0) {{",
                                      "    " + K(L).s(f"divisibile per uno solo"), "} else {", "    " + K(L).s(f"divisibile per nessuno"), "}")
        P(f"divisibile-{a}-{b}", f"Divisibile per {a} e per {b}", "facile", f"<p>Leggi un intero e stampa <code>divisibile per {a} e per {b}</code>, <code>divisibile per uno solo</code> oppure <code>divisibile per nessuno</code>.</p>", k,
          lambda r, i, a=a, b=b: [[a * b * r.randint(1, 9), a * b * r.randint(1, 9) + a, a * b * r.randint(1, 9) + 1][i % 3]])
    for lo, hi in [(1, 10), (18, 30), (0, 100), (-5, 5), (10, 20), (60, 90)]:
        k = K(L).leggi("int", "n").ln(f"if (n >= {lo} && n <= {hi}) {{", "    " + K(L).s("dentro"), "} else {", "    " + K(L).s("fuori"), "}")
        P(f"intervallo-{lo}-{hi}".replace("--", "-m"), f"Fra {lo} e {hi}", "facile", f"<p>Leggi un intero e stampa <code>dentro</code> se è compreso fra {lo} e {hi} (estremi inclusi), altrimenti <code>fuori</code>.</p>", k,
          lambda r, lo=lo, hi=hi: [r.choice([lo, hi, lo - 1, hi + 1, r.randint(lo - 20, hi + 20)])])


# ------------------------------------------------------------------ capitolo 4: cicli
PRED = [  # nome, condizione su x, descrizione
    ("pari", "x % 2 == 0", "pari"), ("dispari", "x % 2 != 0", "dispari"), ("positivi", "x > 0", "positivi"), ("negativi", "x < 0", "negativi"),
    ("mult3", "x % 3 == 0", "multipli di 3"), ("mult5", "x % 5 == 0", "multipli di 5"), ("mult7", "x % 7 == 0", "multipli di 7"),
    ("grandi", "x > 10", "maggiori di 10"), ("cifra", "x >= 0 && x < 10", "di una sola cifra (da 0 a 9)"), ("fine3", "x % 10 == 3 || x % 10 == -3", "che finiscono con la cifra 3"),
]


# le stesse proprietà in Python, per costruire input che contengano davvero qualche caso giusto
PYPRED = {"pari": lambda x: x % 2 == 0, "dispari": lambda x: x % 2 != 0, "positivi": lambda x: x > 0, "negativi": lambda x: x < 0,
          "mult3": lambda x: x % 3 == 0, "mult5": lambda x: x % 5 == 0, "mult7": lambda x: x % 7 == 0, "grandi": lambda x: x > 10,
          "cifra": lambda x: 0 <= x < 10, "fine3": lambda x: abs(x) % 10 == 3}


def lista_con(pid, r, i, lo=-20, hi=50, nmin=1, nmax=9):
    """Una lista di numeri casuali; nei casi pari contiene almeno un elemento con la proprietà, nei dispari a volte nessuno."""
    xs = [r.randint(lo, hi) for _ in range(r.randint(nmin, nmax))]
    buoni = [x for x in range(lo, hi + 1) if PYPRED[pid](x)]
    if i % 2 == 0 or i == 1:
        xs[r.randrange(len(xs))] = r.choice(buoni)
    return xs


def cicli(R, L):
    def P(id, title, diff, text, k, gen, ch=4):
        R.P(f"c4-{id}", title, ch, diff, text, k.testo(), casi(gen, L + id))

    # somme e prodotti da 1 a n
    for id, title, init, upd, cond, out, desc in [
        ("somma-n", "Somma da 1 a n", "int s = 0;", "s += i;", None, "Somma: {s:d}", "la somma dei numeri da 1 a n"),
        ("somma-pari", "Somma dei pari", "int s = 0;", "s += i;", "i % 2 == 0", "Somma: {s:d}", "la somma dei numeri pari da 1 a n"),
        ("somma-dispari", "Somma dei dispari", "int s = 0;", "s += i;", "i % 2 != 0", "Somma: {s:d}", "la somma dei numeri dispari da 1 a n"),
        ("somma-quadrati", "Somma dei quadrati", "int s = 0;", "s += i * i;", None, "Somma: {s:d}", "la somma dei quadrati 1² + 2² + … + n²"),
        ("fattoriale", "Il fattoriale", "long long s = 1;", "s *= i;", None, "{n:d}! = {s:d}", "il fattoriale n! = 1 · 2 · … · n"),
        ("triangolare", "Numero triangolare", "int s = 0;", "s += i;", None, "T({n:d}) = {s:d}", "il numero triangolare 1 + 2 + … + n"),
    ]:
        k = K(L).leggi("int", "n").ln(init, "for (int i = 1; i <= n; i++) {")
        k.ln(("    if (" + cond + ") {\n        " + upd + "\n    }") if cond else "    " + upd).ln("}")
        stmp = out.replace("{s:d}", "{(int) s:d}") if "long long" in init and L == "c" else out
        if "long long" in init:
            stmp = out.replace("{s:d}", "%lld") if False else out
            if L == "c":
                k.ln(f'printf("%d! = %lld\\n", n, s);')
            else:
                k.stampa(out)
        else:
            k.stampa(out)
        P(id, title, "facile", f"<p>Leggi un intero <code>n</code> (positivo) e stampa {desc}, come <code>{out.replace('{s:d}', '…').replace('{n:d}', 'n')}</code>.</p>", k,
          lambda r, id=id: [r.randint(1, 15 if id == "fattoriale" else 100)])
    for kk in range(3, 8):
        k = K(L).leggi("int", "a", "b").ln("int conta = 0, somma = 0;", "for (int x = a; x <= b; x++) {", f"    if (x % {kk} == 0) {{", "        conta++;", "        somma += x;", "    }", "}").stampa(
            f"Multipli di {kk}: {{conta:d}}").stampa("Somma: {somma:d}")
        P(f"multipli-{kk}", f"I multipli di {kk} fra a e b", "facile", f"<p>Leggi due interi <code>a</code> ≤ <code>b</code> e stampa quanti multipli di {kk} ci sono fra a e b (estremi inclusi) e la loro somma, su due righe come <code>Multipli di {kk}: 4</code> e <code>Somma: 60</code>.</p>", k,
          lambda r: (lambda a: [a, a + r.randint(0, 60)])(r.randint(-20, 40)))
    for kk in range(2, 13):
        k = K(L).leggi("int", "n").ln("for (int i = 1; i <= n; i++) {", "    " + K(L).s(f"{kk} x {{i:d}} = {{{kk} * i:d}}"), "}")
        P(f"tabellina-{kk}", f"La tabellina del {kk}", "facile", f"<p>Leggi <code>n</code> e stampa le prime n righe della tabellina del {kk}, come <code>{kk} x 3 = {kk * 3}</code>.</p>", k, lambda r: [r.randint(1, 12)])
    for p in range(1, 6):
        k = K(L).leggi("int", "a", "b").ln(f"for (int i = a; i <= b; i += {p}) {{", "    " + K(L).s("{i:d}"), "}")
        P(f"passo-{p}", f"Da a a b con passo {p}", "facile", f"<p>Leggi due interi <code>a</code> ≤ <code>b</code> e stampa i numeri da a a b andando avanti di {p} alla volta, uno per riga.</p>", k,
          lambda r: (lambda a: [a, a + r.randint(0, 25)])(r.randint(-10, 30)))
    k = K(L).leggi("int", "n").ln("while (n > 0) {", "    " + K(L).s("{n:d}"), "    n--;", "}").stampa("Via!")
    P("rovescia", "Conto alla rovescia", "facile", "<p>Leggi un intero positivo <code>n</code> e stampa il conto alla rovescia da n a 1 con un ciclo <code>while</code>, poi <code>Via!</code>.</p>", k, lambda r: [r.randint(1, 15)])
    # cifre di un numero
    for id, title, init, corpo, out, desc in [
        ("somma-cifre", "Somma delle cifre", "int s = 0;", "s += n % 10;", "Somma: {s:d}", "la somma delle sue cifre"),
        ("conta-cifre", "Quante cifre", "int s = 0;", "s++;", "Cifre: {s:d}", "quante cifre ha"),
        ("prodotto-cifre", "Prodotto delle cifre", "int s = 1;", "s *= n % 10;", "Prodotto: {s:d}", "il prodotto delle sue cifre"),
        ("cifra-max", "La cifra più grande", "int s = 0;", "if (n % 10 > s) {\n        s = n % 10;\n    }", "Cifra massima: {s:d}", "la cifra più grande"),
        ("cifre-pari", "Cifre pari", "int s = 0;", "if (n % 10 % 2 == 0) {\n        s++;\n    }", "Cifre pari: {s:d}", "quante delle sue cifre sono pari"),
        ("inverti", "Numero al contrario", "int s = 0;", "s = s * 10 + n % 10;", "Al contrario: {s:d}", "il numero con le cifre al contrario (1230 → 321)"),
    ]:
        k = K(L).leggi("int", "n").ln(init, "do {" if id == "conta-cifre" else "while (n > 0) {", "    " + corpo.replace("\n", "\n"), "    n /= 10;",
                                      "} while (n > 0);" if id == "conta-cifre" else "}").stampa(out)
        P(id, title, "facile" if id in ("somma-cifre", "conta-cifre") else "medio", f"<p>Leggi un intero non negativo e stampa {desc}, come <code>{out.split('{')[0]}…</code>. Usa <code>% 10</code> e <code>/ 10</code>.</p>", k,
          lambda r: [r.choice([0, 7, r.randint(10, 99), r.randint(100, 99999)])] if True else None)
    k = K(L).leggi("int", "n").ln("int m = n, inv = 0;", "while (m > 0) {", "    inv = inv * 10 + m % 10;", "    m /= 10;", "}", "if (inv == n) {", "    " + K(L).s("palindromo"), "} else {", "    " + K(L).s("non palindromo"), "}")
    P("palindromo-num", "Numero palindromo", "medio", "<p>Leggi un intero positivo e stampa <code>palindromo</code> se si legge uguale al contrario (12321), altrimenti <code>non palindromo</code>.</p>", k,
      lambda r: [r.choice([121, 12321, 7, 10, 1221, r.randint(1, 99999)])])
    # numeri
    k = K(L).leggi("int", "n").ln("int primo = n >= 2;", "for (int d = 2; d * d <= n; d++) {", "    if (n % d == 0) {", "        primo = 0;", "        break;", "    }", "}",
                                  "if (primo) {", "    " + K(L).s("{n:d} è primo"), "} else {", "    " + K(L).s("{n:d} non è primo"), "}")
    P("primo", "Numero primo", "medio", "<p>Leggi un intero e stampa <code>7 è primo</code> oppure <code>8 non è primo</code> (0 e 1 non sono primi). Cerca un divisore con un ciclo e fermati con <code>break</code>.</p>", k,
      lambda r: [r.choice([0, 1, 2, 9, 97, 91, r.randint(2, 500)])])
    k = K(L).leggi("int", "n").ln("int conta = 0;", "for (int d = 1; d <= n; d++) {", "    if (n % d == 0) {", "        conta++;", "    }", "}").stampa("Divisori: {conta:d}")
    P("conta-divisori", "Quanti divisori", "facile", "<p>Leggi un intero positivo e stampa quanti divisori ha (1 e lui stesso compresi), come <code>Divisori: 6</code>.</p>", k, lambda r: [r.randint(1, 200)])
    k = K(L).leggi("int", "n").ln("for (int d = 1; d <= n; d++) {", "    if (n % d == 0) {", "        " + K(L).s("{d:d} ", a_capo=False), "    }", "}").stampa("")
    P("divisori", "I divisori", "facile", "<p>Leggi un intero positivo e stampa i suoi divisori in ordine crescente, separati da spazi, su una riga.</p>", k, lambda r: [r.randint(1, 120)])
    k = K(L).leggi("int", "a", "b").ln("while (b != 0) {", "    int r = a % b;", "    a = b;", "    b = r;", "}").stampa("MCD: {a:d}")
    P("mcd", "Massimo comun divisore", "medio", "<p>Leggi due interi positivi e stampa il loro MCD con l'algoritmo di Euclide (finché b non è 0: a, b = b, a % b), come <code>MCD: 6</code>.</p>", k,
      lambda r: [r.randint(1, 200), r.randint(1, 200)])
    k = K(L).leggi("int", "a", "b").ln("int m = a;", "while (m % b != 0) {", "    m += a;", "}").stampa("mcm: {m:d}")
    P("mcm", "Minimo comune multiplo", "medio", "<p>Leggi due interi positivi e stampa il loro minimo comune multiplo, come <code>mcm: 12</code>.</p>", k, lambda r: [r.randint(1, 30), r.randint(1, 30)])
    k = K(L).leggi("int", "n").ln("int a = 0, b = 1;", "for (int i = 0; i < n; i++) {", "    " + K(L).s("{a:d} ", a_capo=False), "    int c = a + b;", "    a = b;", "    b = c;", "}").stampa("")
    P("fibonacci", "Successione di Fibonacci", "medio", "<p>Leggi <code>n</code> e stampa i primi n numeri di Fibonacci (0 1 1 2 3 5 …) separati da spazi, su una riga.</p>", k, lambda r: [r.randint(1, 25)])
    k = K(L).leggi("int", "n").ln("int passi = 0;", "while (n != 1) {", "    if (n % 2 == 0) {", "        n /= 2;", "    } else {", "        n = 3 * n + 1;", "    }", "    passi++;", "}").stampa("Passi: {passi:d}")
    P("collatz", "La congettura di Collatz", "medio", "<p>Leggi un intero positivo e conta i passi per arrivare a 1: se è pari dimezzalo, se è dispari fai 3n + 1. Stampa <code>Passi: …</code>.</p>", k, lambda r: [r.randint(1, 1000)])
    k = K(L).leggi("int", "n").ln("int s = 0;", "for (int d = 1; d < n; d++) {", "    if (n % d == 0) {", "        s += d;", "    }", "}", "if (s == n) {", "    " + K(L).s("perfetto"), "} else {", "    " + K(L).s("non perfetto"), "}")
    P("perfetto", "Numero perfetto", "medio", "<p>Un numero è <b>perfetto</b> se è uguale alla somma dei suoi divisori escluso sé stesso (6 = 1 + 2 + 3). Leggi un intero positivo e stampa <code>perfetto</code> o <code>non perfetto</code>.</p>", k,
      lambda r: [r.choice([6, 28, 496, 12, 1, r.randint(2, 500)])])
    k = K(L).leggi("int", "b", "e").ln("long long p = 1;", "for (int i = 0; i < e; i++) {", "    p *= b;", "}").ln(*(['printf("%lld\\n", p);'] if L == "c" else ["cout << p << \"\\n\";"]))
    P("potenza", "Potenza con un ciclo", "facile", "<p>Leggi una base e un esponente non negativo e stampa la potenza calcolata con un ciclo (senza <code>pow</code>).</p>", k, lambda r: [r.randint(-5, 9), r.randint(0, 10)])
    # sentinella: numeri fino a 0 (o -1)
    for sent in (0, -1):
        for id, title, init, upd, out, desc in [
            ("somma", "Somma", "int s = 0;", "s += x;", "Somma: {s:d}", "la loro somma"),
            ("conta", "Quanti numeri", "int s = 0;", "s++;", "Numeri letti: {s:d}", "quanti sono (senza contare il {sent})"),
            ("max", "Il massimo", "int s = 0, primo = 1;", "if (primo || x > s) {\n        s = x;\n        primo = 0;\n    }", "Massimo: {s:d}", "il più grande (almeno un numero c'è sempre)"),
            ("min", "Il minimo", "int s = 0, primo = 1;", "if (primo || x < s) {\n        s = x;\n        primo = 0;\n    }", "Minimo: {s:d}", "il più piccolo (almeno un numero c'è sempre)"),
            ("media", "La media", "int s = 0, n = 0;", "s += x;\n    n++;", "Media: {(double) s / n:f}", "la media con due decimali (almeno un numero c'è sempre)"),
        ] + [(f"conta-{pid}", f"Quanti {pd}", "int s = 0;", f"if ({pc}) {{\n        s++;\n    }}", f"Numeri {pd}: {{s:d}}", f"quanti sono {pd}") for pid, pc, pd in PRED[:6]]:
            if sent == -1 and id not in ("somma", "media", "max", "conta-positivi", "conta-pari"):
                continue
            cond = f"x != {sent}"
            k = K(L).ln(init, "int x;").leggi_in("int", "x").ln(f"while ({cond}) {{", "    " + upd, *(f"    {l}" for l in []), ).leggi_in("int", "x", ind="    ").ln("}").stampa(out)
            esempio = out.split("{")[0] + "…"
            R.P(f"c4-sent{sent}-{id}".replace("-1", "m1"), f"{title} fino a {sent}", 4, "facile" if id in ("somma", "conta") else "medio",
                f"<p>Leggi numeri interi uno dopo l'altro finché non arriva {code(sent)} (che non conta), poi stampa {desc.format(sent=sent)}, come <code>{esempio}</code>. È un ciclo <code>while</code> con il valore sentinella, come nei progetti del video.</p>",
                k.testo(), casi(lambda r, sent=sent: [r.choice([r.randint(-30, 50) for _ in range(9)]) if False else v for v in ([x for x in [r.randint(-30, 50) for _ in range(r.randint(1, 7))] if x != sent] or [5]) + [sent]], L + "sent" + str(sent) + id))
    # n numeri
    for id, title, init, upd, out, desc in [
        ("somma", "Somma di n numeri", "int s = 0;", "s += x;", "Somma: {s:d}", "la loro somma"),
        ("media", "Media di n numeri", "int s = 0;", "s += x;", "Media: {(double) s / n:f}", "la media con due decimali"),
        ("max", "Il massimo di n numeri", "int s = 0;", "if (i == 0 || x > s) {\n        s = x;\n    }", "Massimo: {s:d}", "il più grande"),
        ("min", "Il minimo di n numeri", "int s = 0;", "if (i == 0 || x < s) {\n        s = x;\n    }", "Minimo: {s:d}", "il più piccolo"),
    ] + [(f"conta-{pid}", f"Quanti {pd} fra n numeri", "int s = 0;", f"if ({pc}) {{\n        s++;\n    }}", f"{pd.capitalize()}: {{s:d}}", f"quanti sono {pd}") for pid, pc, pd in PRED] \
            + [(f"somma-{pid}", f"Somma dei {pd}", "int s = 0;", f"if ({pc}) {{\n        s += x;\n    }}", "Somma: {s:d}", f"la somma di quelli {pd}") for pid, pc, pd in PRED[:6]]:
        k = K(L).leggi("int", "n").ln(init, "for (int i = 0; i < n; i++) {", "    int x;").leggi_in("int", "x", ind="    ").ln("    " + upd, "}").stampa(out)
        R.P(f"c4-n-{id}", title, 4, "facile", f"<p>Leggi un intero <code>n</code> (almeno 1), poi n numeri interi, e stampa {desc}, come <code>{out.split('{')[0]}…</code>.</p>",
            k.testo(), casi(lambda r, i, id=id: (lambda xs: [len(xs)] + xs)(lista_con(id.split("-")[1], r, i, -40, 60, 1, 8) if "-" in id else [r.randint(-40, 60) for _ in range(r.randint(1, 8))]), L + "n" + id))
    # figure con i caratteri (il "Mario" di CS50)
    for ch in "*#+":
        for id, title, corpo, desc in [
            ("quadrato", "Quadrato", ["for (int r = 0; r < n; r++) {", "    for (int c = 0; c < n; c++) {", "        {P}", "    }", "    {NL}", "}"], "un quadrato n × n"),
            ("triangolo", "Triangolo", ["for (int r = 1; r <= n; r++) {", "    for (int c = 0; c < r; c++) {", "        {P}", "    }", "    {NL}", "}"], "un triangolo: 1 carattere nella prima riga, 2 nella seconda… n nell'ultima"),
            ("triangolo-rovescio", "Triangolo rovesciato", ["for (int r = n; r >= 1; r--) {", "    for (int c = 0; c < r; c++) {", "        {P}", "    }", "    {NL}", "}"], "un triangolo rovesciato: n caratteri nella prima riga, poi uno in meno a ogni riga"),
            ("mario", "La piramide di Mario", ["for (int r = 1; r <= n; r++) {", "    for (int c = 0; c < n - r; c++) {", "        {S}", "    }", "    for (int c = 0; c < r; c++) {", "        {P}", "    }", "    {NL}", "}"],
             "la piramide allineata a destra di CS50 (lezione 1): nella riga r ci sono n − r spazi e poi r caratteri"),
            ("rettangolo-vuoto", "Rettangolo vuoto", ["for (int r = 0; r < n; r++) {", "    for (int c = 0; c < m; c++) {", "        if (r == 0 || r == n - 1 || c == 0 || c == m - 1) {", "            {P}", "        } else {", "            {S}", "        }", "    }", "    {NL}", "}"],
             "il bordo di un rettangolo di n righe e m colonne (dentro spazi)"),
            ("diagonale", "La diagonale", ["for (int r = 0; r < n; r++) {", "    for (int c = 0; c < r; c++) {", "        {S}", "    }", "    {P}", "    {NL}", "}"], "una diagonale: nella riga r, r spazi e poi il carattere"),
        ]:
            k = K(L)
            k.leggi("int", "n", "m") if id == "rettangolo-vuoto" else k.leggi("int", "n")
            stampa_c = K(L).s(ch, a_capo=False)
            k.ln(*[l.replace("{P}", stampa_c).replace("{S}", K(L).s(" ", a_capo=False)).replace("{NL}", K(L).s("")) for l in corpo])
            nome = {"*": "asterischi", "#": "cancelletti", "+": "più"}[ch]
            R.P(f"c4-fig-{id}-{nome}", f"{title} di {ch}", 4, "medio" if id in ("mario", "rettangolo-vuoto") else "facile",
                f"<p>Leggi {'<code>n</code> e <code>m</code>' if id == 'rettangolo-vuoto' else '<code>n</code>'} e stampa {desc}, fatto con il carattere <code>{ch}</code>, usando due cicli <code>for</code> annidati.</p>",
                k.testo(), casi(lambda r, id=id: [r.randint(1, 7), r.randint(2, 9)] if id == "rettangolo-vuoto" else [r.randint(1, 8)], L + id + ch), esatto=True)
    # validazione con do-while
    for lo, hi in [(1, 10), (1, 100), (18, 30)]:
        k = K(L).ln("int x;", "do {").leggi_in("int", "x", ind="    ").ln(f"}} while (x < {lo} || x > {hi});").stampa("Hai scelto {x:d}")
        R.P(f"c4-valida-{lo}-{hi}", f"Un numero fra {lo} e {hi}", 4, "facile", f"<p>Continua a leggere numeri finché non ne arriva uno fra {lo} e {hi}, poi stampa <code>Hai scelto …</code>. Usa <code>do … while</code>, come nel video per validare l'input.</p>",
            k.testo(), casi(lambda r, lo=lo, hi=hi: [r.randint(hi + 1, hi + 50) for _ in range(r.randint(0, 3))] + [r.randint(lo, hi)], L + "val" + str(lo)))
    # indovina il numero (numero da indovinare letto per primo, così i test sono ripetibili)
    k = K(L).leggi("int", "segreto").ln("int tentativi = 0, x;", "do {").leggi_in("int", "x", ind="    ").ln("    tentativi++;", "    if (x < segreto) {", "        " + K(L).s("Troppo basso"),
                                                                                                          "    } else if (x > segreto) {", "        " + K(L).s("Troppo alto"), "    }", "} while (x != segreto);").stampa("Indovinato in {tentativi:d} tentativi")
    R.P("c4-indovina", "Indovina il numero", 4, "medio", "<p>Il progetto del video, ma con il numero segreto letto per primo (così i test sono ripetibili). Poi leggi i tentativi: per ognuno stampa <code>Troppo basso</code> o <code>Troppo alto</code>; quando è giusto stampa <code>Indovinato in 3 tentativi</code>.</p>",
        k.testo(), casi(lambda r: (lambda s: [s] + [r.randint(1, 100) for _ in range(r.randint(0, 4))] + [s])(r.randint(1, 100)), L + "indovina"))
    # tabella di conversione
    for passo in (5, 10, 20):
        k = K(L).leggi("int", "a", "b").ln(f"for (int c = a; c <= b; c += {passo}) {{", "    " + K(L).s("{c:d} C = {c * 9.0 / 5 + 32:f} F"), "}")
        R.P(f"c4-tabella-{passo}", f"Tabella di conversione (passo {passo})", 4, "facile", f"<p>Leggi due temperature a ≤ b in °C e stampa una riga per ogni temperatura da a a b con passo {passo}, come <code>20 C = 68.00 F</code>.</p>",
            k.testo(), casi(lambda r: (lambda a: [a, a + r.randint(0, 80)])(r.randint(-20, 40)), L + "tab" + str(passo)))
    # FizzBuzz e varianti
    for a, b, wa, wb in [(3, 5, "Fizz", "Buzz"), (2, 7, "Pim", "Pum"), (4, 6, "Tic", "Tac")]:
        k = K(L).leggi("int", "n").ln("for (int i = 1; i <= n; i++) {", f"    if (i % {a} == 0 && i % {b} == 0) {{", "        " + K(L).s(wa + wb), f"    }} else if (i % {a} == 0) {{", "        " + K(L).s(wa),
                                      f"    }} else if (i % {b} == 0) {{", "        " + K(L).s(wb), "    } else {", "        " + K(L).s("{i:d}"), "    }", "}")
        R.P(f"c4-{wa.lower()}{wb.lower()}", wa + wb, 4, "facile", f"<p>Leggi <code>n</code> e stampa i numeri da 1 a n, uno per riga, ma al posto dei multipli di {a} scrivi <code>{wa}</code>, dei multipli di {b} <code>{wb}</code>, dei multipli di entrambi <code>{wa}{wb}</code>.</p>",
            k.testo(), casi(lambda r: [r.randint(1, 40)], L + wa))
    # quanti numeri da 1 a n soddisfano una proprietà
    for pid, pc, pd in PRED:
        if pid in ("negativi", "positivi"):
            continue
        k = K(L).leggi("int", "a", "b").ln("for (int x = a; x <= b; x++) {", f"    if ({pc}) {{", "        " + K(L).s("{x:d} ", a_capo=False), "    }", "}").stampa("")
        R.P(f"c4-stampa-{pid}", f"Stampa i {pd}", 4, "facile", f"<p>Leggi due interi a ≤ b e stampa su una riga, separati da spazi, i numeri da a a b che sono {pd}.</p>", k.testo(),
            casi(lambda r: (lambda a: [a, a + r.randint(16, 40)])(r.randint(-5, 5)), L + "st" + pid))


# ------------------------------------------------------------------ capitolo 6: array
def array(R, L):
    def leggi_array(k):
        if L == "c":
            k.leggi("int", "n").ln("int a[100];", "for (int i = 0; i < n; i++) {").leggi_in("int", "a[i]", ind="    ").ln("}")
        else:
            k.include(cpp="vector").leggi("int", "n").ln("vector<int> a(n);", "for (int i = 0; i < n; i++) {").leggi_in("int", "a[i]", ind="    ").ln("}")
        return k

    def gen_arr(lo=-20, hi=50, nmin=1, nmax=9):
        return lambda r: (lambda xs: [len(xs)] + xs)([r.randint(lo, hi) for _ in range(r.randint(nmin, nmax))])

    def P(id, title, diff, text, k, gen=None):
        R.P(f"a6-{id}", title, 6, diff, f"<p>Leggi un intero <code>n</code> (al massimo 100), poi n numeri interi in un array. {text}</p>", k.testo(), casi(gen or gen_arr(), L + "a" + id))

    k = leggi_array(K(L)).ln("for (int i = n - 1; i >= 0; i--) {", "    " + K(L).s("{a[i]:d} ", a_capo=False), "}").stampa("")
    P("inverti", "Array al contrario", "facile", "Stampali al contrario su una riga, separati da spazi.", k)
    k = leggi_array(K(L)).ln("int pos = 0;", "for (int i = 1; i < n; i++) {", "    if (a[i] > a[pos]) {", "        pos = i;", "    }", "}").stampa("Massimo {a[pos]:d} in posizione {pos:d}")
    P("max-pos", "Massimo e posizione", "facile", "Stampa il massimo e la posizione (indice da 0) della sua prima comparsa, come <code>Massimo 9 in posizione 3</code>.", k)
    k = leggi_array(K(L)).ln("double s = 0;", "for (int i = 0; i < n; i++) {", "    s += a[i];", "}", "double media = s / n;", "int sopra = 0;", "for (int i = 0; i < n; i++) {", "    if (a[i] > media) {", "        sopra++;", "    }", "}").stampa("Media: {media:f}").stampa("Sopra la media: {sopra:d}")
    P("sopra-media", "Sopra la media", "medio", "Stampa la media con due decimali e quanti numeri sono strettamente sopra la media, su due righe.", k)
    k = leggi_array(K(L)).leggi("int", "x").ln("int conta = 0;", "for (int i = 0; i < n; i++) {", "    if (a[i] == x) {", "        conta++;", "    }", "}").stampa("{x:d} compare {conta:d} volte")
    P("occorrenze", "Quante volte compare", "facile", "Poi leggi un numero x e stampa quante volte compare, come <code>4 compare 2 volte</code>.", k,
      lambda r: (lambda xs: [len(xs)] + xs + [r.choice(xs + [99])])([r.randint(0, 6) for _ in range(r.randint(1, 10))]))
    k = leggi_array(K(L)).leggi("int", "x").ln("int pos = -1;", "for (int i = 0; i < n; i++) {", "    if (a[i] == x) {", "        pos = i;", "        break;", "    }", "}",
                                              "if (pos >= 0) {", "    " + K(L).s("Trovato in posizione {pos:d}"), "} else {", "    " + K(L).s("Non trovato"), "}")
    P("cerca", "Ricerca lineare", "facile", "Poi leggi x e stampa <code>Trovato in posizione 2</code> (la prima) oppure <code>Non trovato</code>: è la ricerca lineare di CS50 (lezione 3).", k,
      lambda r: (lambda xs: [len(xs)] + xs + [r.choice(xs + [999])])([r.randint(0, 30) for _ in range(r.randint(1, 10))]))
    k = leggi_array(K(L)).ln("for (int i = 0; i < n - 1; i++) {", "    for (int j = 0; j < n - 1 - i; j++) {", "        if (a[j] > a[j + 1]) {", "            int t = a[j];", "            a[j] = a[j + 1];", "            a[j + 1] = t;", "        }", "    }", "}",
                             "for (int i = 0; i < n; i++) {", "    " + K(L).s("{a[i]:d} ", a_capo=False), "}").stampa("")
    P("bubble", "Bubble sort", "medio", "Ordinali in modo crescente con il bubble sort (scambiando le coppie vicine fuori ordine, come nel video e in CS50) e stampali su una riga.", k)
    k = leggi_array(K(L)).ln("for (int i = 0; i < n - 1; i++) {", "    int m = i;", "    for (int j = i + 1; j < n; j++) {", "        if (a[j] > a[m]) {", "            m = j;", "        }", "    }", "    int t = a[i];", "    a[i] = a[m];", "    a[m] = t;", "}",
                             "for (int i = 0; i < n; i++) {", "    " + K(L).s("{a[i]:d} ", a_capo=False), "}").stampa("")
    P("selection-dec", "Selection sort decrescente", "medio", "Ordinali dal più grande al più piccolo con il selection sort (a ogni passo cerca il massimo della parte non ordinata) e stampali su una riga.", k)
    k = leggi_array(K(L)).ln("int primo = a[0], secondo = a[0];", "int trovato = 0;", "for (int i = 1; i < n; i++) {", "    if (a[i] > primo) {", "        secondo = primo;", "        primo = a[i];", "        trovato = 1;",
                             "    } else if (a[i] < primo && (!trovato || a[i] > secondo)) {", "        secondo = a[i];", "        trovato = 1;", "    }", "}",
                             "if (trovato) {", "    " + K(L).s("Secondo massimo: {secondo:d}"), "} else {", "    " + K(L).s("Nessun secondo massimo"), "}")
    P("secondo-max", "Il secondo massimo", "difficile", "Stampa il secondo valore più grande <b>diverso</b> dal massimo (<code>Secondo massimo: 7</code>), oppure <code>Nessun secondo massimo</code> se i numeri sono tutti uguali.", k,
      gen_arr(0, 12, 1, 8))
    k = leggi_array(K(L)).ln("for (int i = 0; i < n; i++) {", "    int visto = 0;", "    for (int j = 0; j < i; j++) {", "        if (a[j] == a[i]) {", "            visto = 1;", "        }", "    }", "    if (!visto) {",
                             "        " + K(L).s("{a[i]:d} ", a_capo=False), "    }", "}").stampa("")
    P("senza-doppioni", "Senza doppioni", "medio", "Stampa su una riga i numeri senza ripetizioni, nell'ordine della prima comparsa.", k, gen_arr(0, 6, 1, 10))
    k = leggi_array(K(L)).ln("for (int i = 1; i <= n; i++) {", "    " + K(L).s("{a[i % n]:d} ", a_capo=False), "}").stampa("")
    P("ruota", "Ruota a sinistra", "facile", "Stampa su una riga l'array ruotato di una posizione a sinistra (il primo va in fondo).", k)
    k = leggi_array(K(L)).ln("for (int i = 0; i < n; i++) {", "    " + K(L).s("{a[i]:d}: ", a_capo=False), "    for (int j = 0; j < a[i]; j++) {", "        " + K(L).s("*", a_capo=False), "    }", "    " + K(L).s(""), "}")
    P("istogramma", "Istogramma", "facile", "I numeri sono fra 0 e 10: per ognuno stampa una riga con il numero, due punti, uno spazio e tanti asterischi quanto vale, come <code>3: ***</code>.", k, gen_arr(0, 10, 1, 7))
    k = leggi_array(K(L)).ln("int f[7] = {0};" if L == "c" else "int f[7] = {0};", "for (int i = 0; i < n; i++) {", "    f[a[i]]++;", "}", "for (int v = 1; v <= 6; v++) {", "    " + K(L).s("{v:d}: {f[v]:d}"), "}")
    P("frequenze-dado", "Frequenze dei lanci", "facile", "I numeri sono lanci di un dado (da 1 a 6): stampa per ogni faccia quante volte è uscita, una riga per faccia come <code>4: 2</code>. Usa un array di contatori.", k, gen_arr(1, 6, 1, 15))
    k = leggi_array(K(L)).ln("int crescente = 1;", "for (int i = 1; i < n; i++) {", "    if (a[i] < a[i - 1]) {", "        crescente = 0;", "    }", "}", "if (crescente) {", "    " + K(L).s("ordinato"), "} else {", "    " + K(L).s("non ordinato"), "}")
    P("ordinato", "È ordinato?", "facile", "Stampa <code>ordinato</code> se ogni numero è maggiore o uguale al precedente, altrimenti <code>non ordinato</code>.", k,
      lambda r: (lambda xs: [len(xs)] + xs)(sorted([r.randint(0, 20) for _ in range(r.randint(1, 8))]) if r.random() < 0.5 else [r.randint(0, 20) for _ in range(r.randint(2, 8))]))
    k = leggi_array(K(L)).ln("for (int i = 0; i + 1 < n; i++) {", "    " + K(L).s("{a[i] + a[i + 1]:d} ", a_capo=False), "}").stampa("")
    P("somme-vicine", "Somme dei vicini", "facile", "Stampa su una riga le somme delle coppie vicine: a[0]+a[1], a[1]+a[2], … (n − 1 numeri; per n = 1 una riga vuota).", k, gen_arr(-10, 20, 2, 9))
    k = leggi_array(K(L)).ln("int lun = 1, best = 1;", "for (int i = 1; i < n; i++) {", "    if (a[i] > a[i - 1]) {", "        lun++;", "    } else {", "        lun = 1;", "    }", "    if (lun > best) {", "        best = lun;", "    }", "}").stampa("Tratto crescente più lungo: {best:d}")
    P("tratto", "Il tratto crescente più lungo", "difficile", "Stampa la lunghezza del tratto di numeri consecutivi strettamente crescenti più lungo, come <code>Tratto crescente più lungo: 3</code>.", k, gen_arr(0, 15, 1, 12))
    for pid, pc, pd in PRED:
        k = leggi_array(K(L)).ln("int conta = 0, somma = 0;", "for (int i = 0; i < n; i++) {", "    int x = a[i];", f"    if ({pc}) {{", "        " + K(L).s("{x:d} ", a_capo=False), "        conta++;", "        somma += x;", "    }", "}").stampa("").stampa(f"{pd.capitalize()}: {{conta:d}}, somma {{somma:d}}")
        P(f"filtra-{pid}", f"Gli elementi {pd}", "facile", f"Stampa su una riga gli elementi {pd} (nell'ordine), poi su una seconda riga quanti sono e la loro somma, come <code>{pd.capitalize()}: 3, somma 12</code>.", k,
          lambda r, i, pid=pid: (lambda xs: [len(xs)] + xs)(lista_con(pid, r, i)))
    # matrici
    def leggi_mat(k):
        k.leggi("int", "r", "c").ln("int m[10][10];", "for (int i = 0; i < r; i++) {", "    for (int j = 0; j < c; j++) {").leggi_in("int", "m[i][j]", ind="        ").ln("    }", "}")
        return k
    gen_m = lambda r: (lambda rr, cc: [rr, cc] + [r.randint(-9, 20) for _ in range(rr * cc)])(r.randint(1, 4), r.randint(1, 4))
    for id, title, corpo, desc in [
        ("somme-righe", "Somme delle righe", ["for (int i = 0; i < r; i++) {", "    int s = 0;", "    for (int j = 0; j < c; j++) {", "        s += m[i][j];", "    }", "    " + K(L).s("Riga {i:d}: {s:d}"), "}"], "la somma di ogni riga, come <code>Riga 0: 12</code>"),
        ("somme-colonne", "Somme delle colonne", ["for (int j = 0; j < c; j++) {", "    int s = 0;", "    for (int i = 0; i < r; i++) {", "        s += m[i][j];", "    }", "    " + K(L).s("Colonna {j:d}: {s:d}"), "}"], "la somma di ogni colonna, come <code>Colonna 0: 7</code>"),
        ("trasposta", "La trasposta", ["for (int j = 0; j < c; j++) {", "    for (int i = 0; i < r; i++) {", "        " + K(L).s("{m[i][j]:d} ", a_capo=False), "    }", "    " + K(L).s(""), "}"], "la trasposta (le righe diventano colonne), una riga per riga con i numeri separati da spazi"),
        ("massimo-mat", "Massimo della matrice", ["int mx = m[0][0], ri = 0, co = 0;", "for (int i = 0; i < r; i++) {", "    for (int j = 0; j < c; j++) {", "        if (m[i][j] > mx) {", "            mx = m[i][j];", "            ri = i;", "            co = j;", "        }", "    }", "}", K(L).s("Massimo {mx:d} in ({ri:d}, {co:d})")],
         "il massimo e la sua posizione (la prima, per righe), come <code>Massimo 9 in (1, 2)</code>"),
    ]:
        k = leggi_mat(K(L)).ln(*corpo)
        R.P(f"a6-mat-{id}", title, 6, "medio", f"<p>Leggi il numero di righe <code>r</code> e di colonne <code>c</code> (al massimo 10), poi la matrice riga per riga. Stampa {desc}.</p>", k.testo(), casi(gen_m, L + id))
    k = K(L).leggi("int", "n").ln("for (int i = 1; i <= n; i++) {", "    for (int j = 1; j <= n; j++) {", "        " + K(L).s("{i * j:d}\t", a_capo=False) if False else "        " + (f'printf("%4d", i * j);' if L == "c" else 'cout << setw(4) << i * j;'), "    }", "    " + K(L).s(""), "}")
    if L == "cpp":
        k.include(cpp="iomanip")
    R.P("a6-tavola-pitagorica", "La tavola pitagorica", 6, "facile", "<p>Leggi <code>n</code> e stampa la tavola pitagorica n × n: ogni numero allineato a destra in 4 caratteri (<code>%4d</code> in C, <code>setw(4)</code> in C++).</p>", k.testo(), casi(lambda r: [r.randint(1, 10)], L + "pit"), esatto=True)


def tutti(R, L):
    formule(R, L)
    decisioni(R, L)
    cicli(R, L)
    array(R, L)

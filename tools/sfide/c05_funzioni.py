# Capitolo 5 — Funzioni: parametri, valori di ritorno, lambda, funzioni come valori, chiusure
from build import C, T, ts, rng

CH = 5


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c05-" + id, title, CH, diff, text, ref, tests, hidden)


# ---------------------------------------------------------------- famiglia: coppie di lambda (f, g)
F = [
    ("f(c1, c2, c3, k)</code> restituisce <code>True</code> se la <b>media</b> dei tre numeri è maggiore di <code>k</code>",
     "lambda c1, c2, c3, k: (c1 + c2 + c3) / 3 > k", ["f(1.0, 2.0, 3.0, 1.5)", "f(1.0, 2.0, 3.0, 2.0)"], ["f(0.0, 0.0, 0.0, -1.0)", "f(9.0, 9.0, 9.0, 9.0)"]),
    ("f(c1, c2, c3, k)</code> restituisce <code>True</code> se <b>esattamente uno</b> dei tre numeri è maggiore di <code>k</code>",
     "lambda c1, c2, c3, k: (c1 > k) + (c2 > k) + (c3 > k) == 1", ["f(1.0, 5.0, 2.0, 3.0)", "f(4.0, 5.0, 2.0, 3.0)"], ["f(1.0, 1.0, 1.0, 1.0)", "f(0.0, 0.0, 7.0, 6.9)"]),
    ("f(c1, c2, c3, k)</code> restituisce <code>True</code> se <code>c1, c2, c3</code>, in quest'ordine, sono in <b>progressione aritmetica</b> di ragione <code>k</code> (<code>c2 - c1 == k</code> e <code>c3 - c2 == k</code>)",
     "lambda c1, c2, c3, k: c2 - c1 == k and c3 - c2 == k", ["f(1.0, 3.0, 5.0, 2.0)", "f(1.0, 3.0, 6.0, 2.0)"], ["f(5.0, 3.0, 1.0, -2.0)", "f(0.0, 0.0, 0.0, 0.0)"]),
    ("f(c1, c2, c3, k)</code> restituisce <b>quanti</b> dei tre interi sono multipli di <code>k</code>",
     "lambda c1, c2, c3, k: sum(c % k == 0 for c in (c1, c2, c3))", ["f(3, 6, 7, 3)", "f(1, 2, 4, 5)"], ["f(0, 10, 20, 10)", "f(-4, 4, 5, 2)"]),
    ("f(c1, c2, c3, k)</code> restituisce <code>True</code> se il <b>prodotto</b> dei tre numeri è uguale a <code>k</code>",
     "lambda c1, c2, c3, k: c1 * c2 * c3 == k", ["f(2.0, 3.0, 4.0, 24.0)", "f(1.0, 1.0, 1.0, 2.0)"], ["f(0.0, 5.0, 9.0, 0.0)", "f(-1.0, -1.0, 2.0, 2.0)"]),
    ("f(c1, c2, c3, k)</code> restituisce quello dei tre numeri <b>più vicino</b> a <code>k</code> (a parità, il primo nell'ordine <code>c1, c2, c3</code>)",
     "lambda c1, c2, c3, k: min((c1, c2, c3), key=lambda c: abs(c - k))", ["f(1.0, 5.0, 9.0, 6.0)", "f(1.0, 3.0, 9.0, 2.0)"], ["f(7.0, 7.0, 7.0, 0.0)", "f(-5.0, 5.0, 0.5, 0.0)"]),
    ("f(c1, c2, c3, k)</code> restituisce <code>True</code> se i tre numeri sono tutti <b>diversi</b> e il più piccolo è almeno <code>k</code>",
     "lambda c1, c2, c3, k: len({c1, c2, c3}) == 3 and min(c1, c2, c3) >= k", ["f(3.0, 4.0, 5.0, 3.0)", "f(3.0, 3.0, 5.0, 1.0)"], ["f(1.0, 2.0, 3.0, 1.5)", "f(9.0, 8.0, 7.0, 7.0)"]),
]
G = [
    ("g(l)</code> prende una lista di stringhe e restituisce la lista delle stringhe <b>rovesciate</b>", "lambda l: [s[::-1] for s in l]"),
    ("g(l)</code> restituisce la lista delle <b>lunghezze</b> delle stringhe di <code>l</code>", "lambda l: [len(s) for s in l]"),
    ("g(l)</code> restituisce le sole stringhe <b>palindrome</b> di <code>l</code>, nell'ordine originale", "lambda l: [s for s in l if s == s[::-1]]"),
    ("g(l)</code> restituisce le stringhe lunghe più di 3 caratteri, scritte in <b>maiuscolo</b>", "lambda l: [s.upper() for s in l if len(s) > 3]"),
    ("g(l)</code> restituisce una nuova lista con le stringhe ordinate per <b>lunghezza</b> e, a parità, alfabeticamente", "lambda l: sorted(l, key=lambda s: (len(s), s))"),
    ("g(l)</code> restituisce un'unica stringa con le <b>iniziali</b> di tutte le stringhe non vuote", "lambda l: ''.join(s[0] for s in l if s)"),
    ("g(l)</code> restituisce una nuova lista in cui ogni <code>'a'</code> è sostituita da <code>'4'</code> e ogni <code>'e'</code> da <code>'3'</code>", "lambda l: [s.replace('a', '4').replace('e', '3') for s in l]"),
]
GT = ["g(['otto', 'anna', 'ciao'])", "g([])", "g(['abc', 'radar', 'xy', 'programma', 'e', ''])", "g(['zebra', 'ape', 'casa', 'serra'])"]
pairs = [(i, j) for i in range(len(F)) for j in range(len(G)) if (i + 2 * j) % 3 == 0]
for n, (i, j) in enumerate(pairs):
    fd, fl, fv, fh = F[i]
    gd, gl = G[j]
    C(f"c05-coppia-{n + 1:02}", f"Coppia di lambda #{n + 1}", CH, "medio",
      f"<p>Scrivi <code>coppia()</code>, senza parametri, che restituisce una coppia di funzioni <code>(f, g)</code> definite con <code>lambda</code>:</p>"
      f"<ul><li><code>{fd};</li><li><code>{gd}.</li></ul>",
      f"def coppia():\n    f = {fl}\n    g = {gl}\n    return f, g\n",
      [T(setup="f, g = coppia()", code=c) for c in fv + GT[:1]],
      [T(setup="f, g = coppia()", code=c) for c in fh + GT[1:]])

# ---------------------------------------------------------------- famiglia: ordinare con key=
KEYS = [
    ("lunghezza", "per lunghezza crescente (a parità di lunghezza resta l'ordine originale)", "sorted(parole, key=len)", "parole"),
    ("ultima", "in base all'<b>ultima</b> lettera (a parità, ordine originale)", "sorted(parole, key=lambda p: p[-1])", "parole"),
    ("vocali", "per numero di vocali crescente (a parità, ordine originale)", "sorted(parole, key=lambda p: sum(c in 'aeiou' for c in p))", "parole"),
    ("nocase", "in ordine alfabetico <b>ignorando</b> maiuscole e minuscole", "sorted(parole, key=str.lower)", "parole"),
    ("lung-desc", "per lunghezza <b>decrescente</b> e, a parità, in ordine alfabetico", "sorted(parole, key=lambda p: (-len(p), p))", "parole"),
    ("assoluto", "per valore assoluto crescente (a parità, ordine originale)", "sorted(numeri, key=abs)", "numeri"),
    ("somma-cifre", "per somma delle cifre crescente (a parità, ordine originale); i numeri sono non negativi", "sorted(numeri, key=lambda n: sum(int(c) for c in str(n)))", "numeri"),
    ("pari-prima", "mettendo prima tutti i pari e poi i dispari, ciascun gruppo in ordine crescente", "sorted(numeri, key=lambda n: (n % 2, n))", "numeri"),
    ("unita", "in base alla cifra delle unità (<code>n % 10</code>), a parità in ordine decrescente", "sorted(numeri, key=lambda n: (n % 10, -n))", "numeri"),
]
WORDS = [["banana", "Kiwi", "mela", "fico", "ananas", "Uva"], ["programma", "a", "serra", "zz", "Bb"], []]
NUMS = [[5, -3, 12, 7, 40, 101, 8], [0, 9, 18, 27, 1], []]
for slug, desc, expr, arg in KEYS:
    data = WORDS if arg == "parole" else NUMS
    C(f"c05-ordina-{slug}", f"Ordina: {slug.replace('-', ' ')}", CH, "facile",
      f"<p>Scrivi <code>ordina(lista)</code> che restituisce una <b>nuova</b> lista con gli elementi ordinati {desc}. Usa <code>sorted</code> con il parametro <code>key</code>.</p>",
      f"def ordina(lista):\n    {arg} = lista\n    return {expr}\n", ts((data[0],), (data[2],)), ts((data[1],), (data[0][::-1],)))

C("c05-ordina-voti", "Classifica dei voti", CH, "medio",
  "<p><code>studenti</code> è una lista di tuple <code>(nome, voto)</code>. Scrivi <code>classifica(studenti)</code> che la restituisce ordinata per voto <b>decrescente</b> e, a parità, per nome in ordine alfabetico.</p>", '''
def classifica(studenti):
    return sorted(studenti, key=lambda s: (-s[1], s[0]))
''', ts(([("Anna", 28), ("Luca", 30), ("Bea", 28)],), ([],)), ts(([("z", 1), ("a", 1), ("m", 2)],),))

C("c05-ordina-cognome", "Per cognome", CH, "medio",
  "<p>Scrivi <code>per_cognome(nomi)</code>: ogni elemento è <code>'Nome Cognome'</code>. Restituisci la lista ordinata per cognome e, a parità, per nome.</p>", '''
def per_cognome(nomi):
    return sorted(nomi, key=lambda s: (s.split()[1], s.split()[0]))
''', ts((["Mario Rossi", "Anna Bianchi", "Luca Rossi"],), ([],)), ts((["Zoe Alfa", "Ada Alfa", "Bo Beta"],),))

# ---------------------------------------------------------------- funzioni di ordine superiore e chiusure
E("applica", "Applica a tutti", "facile", "<p>Scrivi <code>applica(f, lista)</code> che restituisce la lista dei risultati di <code>f</code> applicata a ogni elemento (senza usare <code>map</code>).</p>", '''
def applica(f, lista):
    out = []
    for x in lista:
        out.append(f(x))
    return out
''', [T(code="applica(lambda x: x * 2, [1, 2, 3])"), T(code="applica(str.upper, ['a', 'b'])"), T(code="applica(len, [])")],
  [T(code="applica(abs, [-1, 0, 1])"), T(code="applica(lambda s: s[::-1], ['abc'])")])

E("filtra", "Filtra", "facile", "<p>Scrivi <code>filtra(pred, lista)</code> che restituisce gli elementi per cui la funzione <code>pred</code> restituisce <code>True</code> (senza usare <code>filter</code>).</p>", '''
def filtra(pred, lista):
    return [x for x in lista if pred(x)]
''', [T(code="filtra(lambda x: x > 0, [3, -1, 0, 5])"), T(code="filtra(str.isdigit, ['1', 'a', '22'])"), T(code="filtra(bool, [])")],
  [T(code="filtra(lambda s: len(s) == 2, ['ab', 'c', 'de'])")])

E("riduci", "Riduci", "medio", "<p>Scrivi <code>riduci(f, lista, iniziale)</code>: parte da <code>acc = iniziale</code> e per ogni elemento <code>x</code> esegue <code>acc = f(acc, x)</code>; restituisce <code>acc</code>.</p>", '''
def riduci(f, lista, iniziale):
    acc = iniziale
    for x in lista:
        acc = f(acc, x)
    return acc
''', [T(code="riduci(lambda a, b: a + b, [1, 2, 3], 0)"), T(code="riduci(lambda a, b: a * b, [1, 2, 3, 4], 1)"), T(code="riduci(max, [], -1)")],
  [T(code="riduci(lambda a, s: a + len(s), ['ab', 'c'], 10)"), T(code="riduci(lambda a, b: b + a, ['a', 'b', 'c'], '')")])

E("componi", "Composizione", "medio", "<p>Scrivi <code>componi(f, g)</code> che restituisce una <b>nuova funzione</b> <code>h</code> tale che <code>h(x) == f(g(x))</code>.</p>", '''
def componi(f, g):
    return lambda x: f(g(x))
''', [T(setup="h = componi(abs, lambda x: x - 10)", code="h(3)"), T(setup="h = componi(len, str)", code="h(12345)"), T(setup="h = componi(str.upper, str.strip)", code="h('  ciao ')")],
  [T(setup="h = componi(lambda x: x * 2, lambda x: x + 1)", code="h(5)"), T(setup="h = componi(lambda x: x + 1, lambda x: x * 2)", code="h(5)")])

E("ripeti", "Applica n volte", "medio", "<p>Scrivi <code>ripeti(f, n)</code> che restituisce una funzione che applica <code>f</code> per <code>n</code> volte di seguito al suo argomento (con <code>n = 0</code> restituisce l'argomento invariato).</p>", '''
def ripeti(f, n):
    def g(x):
        for _ in range(n):
            x = f(x)
        return x
    return g
''', [T(setup="g = ripeti(lambda x: x * 2, 3)", code="g(1)"), T(setup="g = ripeti(lambda s: s + '!', 2)", code="g('ciao')"), T(setup="g = ripeti(abs, 0)", code="g(-5)")],
  [T(setup="g = ripeti(lambda x: x + 3, 10)", code="g(0)")])

E("moltiplicatore", "Fabbrica di funzioni", "facile", "<p>Scrivi <code>moltiplicatore(k)</code> che restituisce una funzione di un argomento che moltiplica per <code>k</code>.</p>", '''
def moltiplicatore(k):
    return lambda x: x * k
''', [T(setup="per3 = moltiplicatore(3)", code="per3(5)"), T(setup="f = moltiplicatore('ab')", code="f(2)"), T(setup="z = moltiplicatore(0)", code="z(99)")],
  [T(code="[moltiplicatore(i)(10) for i in range(4)]")])

E("contatore", "Contatore con chiusura", "difficile", "<p>Scrivi <code>contatore()</code> che restituisce una funzione senza argomenti: ogni volta che la chiami restituisce un numero in più, partendo da 1. Contatori diversi sono indipendenti. (Serve <code>nonlocal</code> o un oggetto mutabile.)</p>", '''
def contatore():
    n = 0
    def avanti():
        nonlocal n
        n += 1
        return n
    return avanti
''', [T(setup="c = contatore()", code="c()"), T(setup="c = contatore()\nc()\nc()", code="c()"), T(setup="a = contatore()\nb = contatore()\na()\na()", code="(a(), b())")],
  [T(setup="c = contatore()", code="[c() for _ in range(5)]")])

E("somma-args", "Quanti argomenti vuoi", "facile", "<p>Scrivi <code>somma(*numeri)</code> che accetta un numero qualsiasi di argomenti e ne restituisce la somma (0 se non ce ne sono).</p>", '''
def somma(*numeri):
    t = 0
    for x in numeri:
        t += x
    return t
''', [T(code="somma(1, 2, 3)"), T(code="somma()"), T(code="somma(5)")], [T(code="somma(*range(10))"), T(code="somma(1.5, 2.5)")])

E("media-args", "Media variabile", "facile", "<p>Scrivi <code>media(*valori)</code> che restituisce la media degli argomenti, oppure <code>None</code> se non ce ne sono.</p>", '''
def media(*valori):
    if not valori:
        return None
    return sum(valori) / len(valori)
''', [T(code="media(1, 2, 3, 4)"), T(code="media()"), T(code="media(7)")], [T(code="media(-1, 1)")])

E("kwargs", "Solo i valori presenti", "medio", "<p>Scrivi <code>profilo(**campi)</code> che restituisce un dizionario con i soli argomenti con nome il cui valore <b>non</b> è <code>None</code>.</p>", '''
def profilo(**campi):
    return {k: v for k, v in campi.items() if v is not None}
''', [T(code="profilo(nome='Ada', eta=None, citta='Roma')"), T(code="profilo()"), T(code="profilo(x=0, y='')")], [T(code="profilo(a=None)")])

E("default", "Parametri con default", "facile", "<p>Scrivi <code>saluta(nome, saluto='Ciao', punto='!')</code> che restituisce per esempio <code>'Ciao, Ada!'</code>.</p>", '''
def saluta(nome, saluto='Ciao', punto='!'):
    return f'{saluto}, {nome}{punto}'
''', [T(code="saluta('Ada')"), T(code="saluta('Bob', 'Buongiorno')"), T(code="saluta('Eva', punto='?')")], [T(code="saluta('X', 'Hey', '.')")])

E("potenza-default", "Potenza", "facile", "<p>Scrivi <code>potenza(base, esp=2)</code> che restituisce <code>base</code> elevato a <code>esp</code> calcolato con un ciclo (esp intero ≥ 0).</p>", '''
def potenza(base, esp=2):
    r = 1
    for _ in range(esp):
        r *= base
    return r
''', [T(code="potenza(3)"), T(code="potenza(2, 10)"), T(code="potenza(5, 0)")], [T(code="potenza(-2, 3)"), T(code="potenza(esp=3, base=4)")])

E("conta-se", "Conta se", "facile", "<p>Scrivi <code>conta_se(pred, lista)</code> che restituisce quanti elementi soddisfano <code>pred</code>.</p>", '''
def conta_se(pred, lista):
    return sum(1 for x in lista if pred(x))
''', [T(code="conta_se(lambda x: x % 2 == 0, [1, 2, 3, 4])"), T(code="conta_se(str.isupper, ['A', 'b', 'C'])"), T(code="conta_se(bool, [])")], [T(code="conta_se(lambda s: 'a' in s, ['casa', 'mondo', 'a'])")])

E("trova-primo", "Il primo che soddisfa", "facile", "<p>Scrivi <code>trova(pred, lista)</code> che restituisce il primo elemento per cui <code>pred</code> è vero, oppure <code>None</code>.</p>", '''
def trova(pred, lista):
    for x in lista:
        if pred(x):
            return x
    return None
''', [T(code="trova(lambda x: x > 10, [5, 12, 20])"), T(code="trova(lambda x: x < 0, [1, 2])"), T(code="trova(str.isdigit, ['a', '7', '8'])")], [T(code="trova(bool, [0, '', None, [], 'x'])")])

E("argmax", "L'elemento migliore", "medio", "<p>Scrivi <code>migliore(f, lista)</code> che restituisce l'elemento della lista (non vuota) per cui <code>f</code> è massima; a parità, il primo. Non usare <code>max</code> con <code>key</code>: scrivi il ciclo.</p>", '''
def migliore(f, lista):
    best = lista[0]
    for x in lista[1:]:
        if f(x) > f(best):
            best = x
    return best
''', [T(code="migliore(len, ['a', 'ccc', 'bb', 'ddd'])"), T(code="migliore(lambda x: -abs(x - 5), [1, 4, 9, 6])"), T(code="migliore(abs, [-7])")], [T(code="migliore(lambda s: s.count('a'), ['banana', 'ananas', 'cane'])")])

E("derivata", "Derivata numerica", "medio", "<p>Scrivi <code>derivata(f, x, h=1e-6)</code> che approssima la derivata con <code>(f(x + h) - f(x - h)) / (2h)</code> e arrotonda a 4 decimali.</p>", '''
def derivata(f, x, h=1e-6):
    return round((f(x + h) - f(x - h)) / (2 * h), 4)
''', [T(code="derivata(lambda x: x ** 2, 3)"), T(code="derivata(lambda x: 5 * x + 1, 0)"), T(code="derivata(lambda x: x ** 3, 1)")], [T(code="derivata(abs, 2)")])

E("tabula", "Tabella di una funzione", "facile", "<p>Scrivi <code>tabula(f, a, b)</code> che restituisce la lista delle coppie <code>(x, f(x))</code> per <code>x</code> intero da <code>a</code> a <code>b</code> inclusi.</p>", '''
def tabula(f, a, b):
    return [(x, f(x)) for x in range(a, b + 1)]
''', [T(code="tabula(lambda x: x * x, 1, 4)"), T(code="tabula(abs, -2, 1)"), T(code="tabula(str, 5, 4)")], [T(code="tabula(lambda x: x % 3, 0, 6)")])

E("zip-con", "Combina due liste", "facile", "<p>Scrivi <code>combina(f, a, b)</code> che restituisce la lista <code>[f(a[0], b[0]), f(a[1], b[1]), …]</code> fermandosi alla lista più corta.</p>", '''
def combina(f, a, b):
    return [f(x, y) for x, y in zip(a, b)]
''', [T(code="combina(lambda x, y: x + y, [1, 2, 3], [10, 20, 30])"), T(code="combina(max, [1, 9], [5, 2, 7])"), T(code="combina(pow, [], [1])")], [T(code="combina(lambda s, n: s * n, ['a', 'b'], [3, 1])")])

E("curry", "Un argomento alla volta", "medio", "<p>Scrivi <code>curry(f)</code> che trasforma una funzione di due argomenti in una funzione che li prende uno alla volta: <code>curry(f)(a)(b) == f(a, b)</code>.</p>", '''
def curry(f):
    return lambda a: lambda b: f(a, b)
''', [T(code="curry(lambda a, b: a - b)(10)(3)"), T(setup="add = curry(lambda a, b: a + b)\ninc = add(1)", code="inc(41)"), T(code="curry(max)(2)(7)")], [T(code="curry(pow)(2)(10)")])

E("bisezione", "Metodo di bisezione", "difficile", "<p>Scrivi <code>bisezione(f, a, b, eps=1e-9)</code>: <code>f(a)</code> e <code>f(b)</code> hanno segno opposto. Dimezza ripetutamente l'intervallo tenendo la metà in cui <code>f</code> cambia segno, finché <code>b - a &lt; eps</code>; restituisci il punto medio arrotondato a 6 decimali.</p>", '''
def bisezione(f, a, b, eps=1e-9):
    while b - a >= eps:
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return round((a + b) / 2, 6)
''', [T(code="bisezione(lambda x: x * x - 2, 0, 2)"), T(code="bisezione(lambda x: x - 3, 0, 10)"), T(code="bisezione(lambda x: x ** 3 + x - 1, 0, 1)")], [T(code="bisezione(lambda x: 1 - x * x, 0, 5)")])

E("adiacenti", "Coppie vicine", "facile", "<p>Scrivi <code>su_coppie(f, lista)</code> che restituisce <code>[f(lista[0], lista[1]), f(lista[1], lista[2]), …]</code>.</p>", '''
def su_coppie(f, lista):
    return [f(a, b) for a, b in zip(lista, lista[1:])]
''', [T(code="su_coppie(lambda a, b: b - a, [1, 4, 9, 16])"), T(code="su_coppie(max, [3])"), T(code="su_coppie(lambda a, b: a + b, ['a', 'b', 'c'])")], [T(code="su_coppie(lambda a, b: a < b, [1, 2, 2, 5])")])

E("map-int", "Da stringa a numeri", "facile", "<p>Scrivi <code>numeri(s)</code> che riceve una stringa di interi separati da virgole (con eventuali spazi) e restituisce la lista di interi. Usa <code>map</code>.</p>", '''
def numeri(s):
    return list(map(int, s.split(',')))
''', ts("1, 2, 3", "42", " -5 ,10"), ts("0,0,0",))

E("massimo-key", "Parola più lunga", "facile", "<p>Scrivi <code>piu_lunga(frase)</code> che restituisce la parola più lunga della frase (la prima, a parità) usando <code>max</code> con <code>key</code>.</p>", '''
def piu_lunga(frase):
    return max(frase.split(), key=len)
''', ts("il gatto mangia la pappa", "uno due tre", "x"), ts("abc abcd abce",))

E("valuta-polinomio", "Valutare un polinomio", "medio", "<p>Scrivi <code>polinomio(coeff)</code> che restituisce una <b>funzione</b> <code>p(x)</code>; <code>coeff</code> elenca i coefficienti dal grado più alto: <code>[2, 0, 1]</code> è 2x² + 1. Usa lo schema di Horner.</p>", '''
def polinomio(coeff):
    def p(x):
        r = 0
        for c in coeff:
            r = r * x + c
        return r
    return p
''', [T(code="polinomio([2, 0, 1])(3)"), T(code="polinomio([1, -1])(1)"), T(code="polinomio([])(5)")], [T(code="[polinomio([1, 2, 3])(x) for x in range(-2, 3)]")])

E("memo", "Ricordati i risultati", "difficile", "<p>Scrivi <code>memorizza(f)</code> che restituisce una versione di <code>f</code> (funzione di un argomento) che <b>ricorda</b> i risultati già calcolati in un dizionario e non richiama <code>f</code> per un argomento già visto.</p>", '''
def memorizza(f):
    cache = {}
    def g(x):
        if x not in cache:
            cache[x] = f(x)
        return cache[x]
    return g
''', [T(setup="chiamate = []\ndef lento(x):\n    chiamate.append(x)\n    return x * x\nv = memorizza(lento)\nv(3)\nv(3)\nv(4)", code="chiamate"),
      T(setup="v = memorizza(abs)", code="(v(-2), v(-2), v(3))"), T(setup="v = memorizza(str)", code="v(10)")],
  [T(setup="c = []\ndef f(x):\n    c.append(1)\n    return -x\ng = memorizza(f)\nr = [g(i % 3) for i in range(30)]", code="(len(c), r[:4])")])

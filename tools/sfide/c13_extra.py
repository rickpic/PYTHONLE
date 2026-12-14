# Sfide extra: algoritmi classici oltre il programma del libro (le 18 sfide originali di PYTHONLE)
import random
from build import C, T

R = random.Random(2026)


def grid(rows, cols, p):
    return ["".join("#" if R.random() < p else "." for _ in range(cols)) for _ in range(rows)]


def expr(depth):
    if depth == 0 or R.random() < 0.3:
        return str(R.randint(0, 20))
    a, b = expr(depth - 1), expr(depth - 1)
    e = f"{a} {R.choice('+-*')} {b}"
    return f"({e})" if R.random() < 0.5 else e


CHALLENGES = [
    dict(
        id="spirale", title="Spirale", diff="medio", fn="spirale", sig="spirale(m: list[list[int]]) -> list[int]",
        text="""<p>Data una matrice rettangolare <code>m</code>, restituisci i suoi elementi letti <b>a spirale</b>:
prima riga da sinistra a destra, poi giù lungo l'ultima colonna, poi l'ultima riga all'indietro, e così via verso il centro.</p>
<p>La matrice può essere vuota (<code>[]</code>) o avere una sola riga o colonna.</p>""",
        tests=[([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), ([[1, 2, 3, 4], [5, 6, 7, 8]],), ([[1], [2], [3]],)],
        hidden=[([],), ([[7]],), ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],),
                ([[i * 6 + j for j in range(6)] for i in range(5)],)],
        ref='''def spirale(m):
    return m and [*m[0], *spirale([*zip(*m[1:])][::-1])]
''',
    ),
    dict(
        id="decodifica", title="Decodifica", diff="difficile", fn="decodifica", sig="decodifica(s: str) -> str",
        text="""<p>Una stringa è codificata così: <code>k[testo]</code> significa "<code>testo</code> ripetuto <code>k</code> volte".
Le codifiche si possono <b>annidare</b> e <code>k</code> può avere più cifre.</p>
<p>Restituisci la stringa decodificata. Le lettere sono sempre minuscole e la codifica è sempre valida.</p>""",
        tests=[("3[a]2[bc]",), ("3[a2[c]]",), ("2[ab]3[x]y",)],
        hidden=[("",), ("abc",), ("10[z]",), ("2[a2[b2[c]]]d",), ("x1[y]3[]z",), ("12[ab3[q]]",)],
        ref='''import re
def decodifica(s):
    while '[' in s:
        s = re.sub(r'(\\d+)\\[([a-z]*)\\]', lambda m: int(m[1]) * m[2], s)
    return s
''',
    ),
    dict(
        id="anagrammi", title="Anagrammi", diff="medio", fn="anagrammi", sig="anagrammi(parole: list[str]) -> list[list[str]]",
        text="""<p>Raggruppa le <code>parole</code> che sono <b>anagrammi</b> l'una dell'altra.</p>
<p>Ogni gruppo va ordinato alfabeticamente; i gruppi vanno ordinati dal più numeroso al meno numeroso e, a parità di dimensione, alfabeticamente per la prima parola.</p>""",
        tests=[(["roma", "amor", "mora", "ramo", "pane", "nape", "sole"],), (["abc"],), (["ab", "ba", "cd", "dc", "x"],)],
        hidden=[([],), (["aa", "a", "aaa"],), (["lago", "gola", "algo", "orma", "mora", "roma", "amor", "zeta"],),
                (["tre", "ert", "ret", "tre2", "2ter", "uno"],)],
        ref='''from collections import defaultdict
def anagrammi(parole):
    g = defaultdict(list)
    for p in parole:
        g[''.join(sorted(p))].append(p)
    return sorted((sorted(v) for v in g.values()), key=lambda v: (-len(v), v[0]))
''',
    ),
    dict(
        id="parentesi", title="Parentesi", diff="medio", fn="parentesi", sig="parentesi(n: int) -> list[str]",
        text="""<p>Restituisci <b>tutte</b> le stringhe formate da <code>n</code> coppie di parentesi tonde <b>ben bilanciate</b>,
in ordine lessicografico (in Python <code>'(' &lt; ')'</code>).</p>
<p>Per <code>n = 0</code> l'unica stringa è quella vuota.</p>""",
        tests=[(1,), (2,), (3,)],
        hidden=[(0,), (4,), (6,)],
        ref='''def parentesi(n, a=0, c=0, s=''):
    if c == n:
        return [s]
    return (parentesi(n, a + 1, c, s + '(') if a < n else []) + (parentesi(n, a, c + 1, s + ')') if c < a else [])
''',
    ),
    dict(
        id="isole", title="Isole", diff="medio", fn="isole", sig="isole(griglia: list[str]) -> int",
        text="""<p>Una mappa è una lista di stringhe della stessa lunghezza: <code>#</code> è terra, <code>.</code> è mare.</p>
<p>Conta le <b>isole</b>: gruppi di terra collegati in orizzontale o verticale (le diagonali non contano).</p>""",
        tests=[(["##..", "#..#", "..##"],), (["#.#", ".#.", "#.#"],), (["....", "...."],)],
        hidden=[([],), (["#"],), (["####", "#..#", "####"],), (grid(30, 40, 0.45),), (grid(25, 25, 0.6),)],
        ref='''def isole(griglia):
    terra = {(r, c) for r, riga in enumerate(griglia) for c, x in enumerate(riga) if x == '#'}
    n = 0
    while terra:
        n += 1
        pila = [terra.pop()]
        while pila:
            r, c = pila.pop()
            for v in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if v in terra:
                    terra.remove(v)
                    pila.append(v)
    return n
''',
    ),
    dict(
        id="romano", title="Numeri romani", diff="medio", fn="romano", sig="romano(n: int) -> str",
        text="""<p>Converti un intero <code>1 ≤ n ≤ 3999</code> in <b>numero romano</b>, usando la forma sottrattiva standard
(<code>IV</code>, <code>IX</code>, <code>XL</code>, <code>XC</code>, <code>CD</code>, <code>CM</code>).</p>""",
        tests=[(4,), (58,), (1994,)],
        hidden=[(1,), (9,), (40,), (444,), (2026,), (3999,), (3888,)],
        ref='''def romano(n):
    s = ''
    for v, r in zip((1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1), 'M CM D CD C XC L XL X IX V IV I'.split()):
        q, n = divmod(n, v)
        s += r * q
    return s
''',
    ),
    dict(
        id="lis", title="Sempre più su", diff="difficile", fn="lis", sig="lis(nums: list[int]) -> int",
        text="""<p>Restituisci la lunghezza della più lunga <b>sottosequenza strettamente crescente</b> di <code>nums</code>
(gli elementi non devono essere contigui, ma devono restare nell'ordine originale).</p>
<p>I test nascosti hanno liste fino a 3000 elementi: un algoritmo esponenziale non basta.</p>""",
        tests=[([10, 9, 2, 5, 3, 7, 101, 18],), ([0, 1, 0, 3, 2, 3],), ([7, 7, 7, 7],)],
        hidden=[([],), ([5],), (list(range(50, 0, -1)),), ([R.randint(0, 1000) for _ in range(3000)],),
                ([R.randint(-50, 50) for _ in range(500)],)],
        ref='''from bisect import bisect_left
def lis(nums):
    t = []
    for x in nums:
        i = bisect_left(t, x)
        t[i:i + 1] = [x]
    return len(t)
''',
    ),
    dict(
        id="monete", title="Il resto", diff="medio", fn="monete", sig="monete(importo: int, tagli: list[int]) -> int",
        text="""<p>In quanti <b>modi diversi</b> puoi comporre <code>importo</code> centesimi usando monete dei <code>tagli</code> dati
(ognuno disponibile in quantità illimitata)?</p>
<p>L'ordine delle monete non conta: <code>1+2</code> e <code>2+1</code> sono lo stesso modo. Per <code>importo = 0</code> c'è un solo modo.</p>""",
        tests=[(5, [1, 2, 5]), (3, [2]), (10, [10])],
        hidden=[(0, [1, 2]), (7, []), (100, [1, 2, 5, 10, 20, 50]), (500, [1, 2, 5, 10, 20, 50, 100, 200]), (37, [4, 6, 9])],
        ref='''def monete(importo, tagli):
    w = [1] + [0] * importo
    for t in tagli:
        for i in range(t, importo + 1):
            w[i] += w[i - t]
    return w[importo]
''',
    ),
    dict(
        id="calcola", title="Calcolatrice", diff="difficile", fn="calcola", sig="calcola(espr: str) -> int",
        text="""<p>Valuta un'espressione con interi non negativi, gli operatori <code>+ - *</code> e le parentesi tonde,
rispettando le precedenze (<code>*</code> prima di <code>+</code> e <code>-</code>, che sono associativi a sinistra).
Gli spazi possono esserci o no.</p>
<p><b>Vietato</b> usare <code>eval</code>, <code>exec</code> e simili: il parser lo scrivi tu.</p>""",
        tests=[("1 + 2 * 3",), ("(1+2)*3",), ("10 - 4 - 3",)],
        hidden=[("42",), ("2*(3+(4-1))*2",), ("100-(2*(3+4))-5*0",)] + [(expr(4),) for _ in range(4)],
        ref='''import re
def calcola(espr):
    t = re.findall(r'\\d+|\\S', espr)[::-1]
    def atomo():
        x = t.pop()
        if x == '(':
            v = somma()
            t.pop()
            return v
        return int(x)
    def prodotto():
        v = atomo()
        while t and t[-1] == '*':
            t.pop()
            v *= atomo()
        return v
    def somma():
        v = prodotto()
        while t and t[-1] in '+-':
            v = v + prodotto() if t.pop() == '+' else v - prodotto()
        return v
    return somma()
''',
    ),
    dict(
        id="intervalli", title="Intervalli", diff="medio", fn="intervalli", sig="intervalli(nums: list[int]) -> list[str]",
        text="""<p><code>nums</code> è una lista ordinata di interi distinti. Comprimila in <b>intervalli</b> di numeri consecutivi:
<code>"a->b"</code> se l'intervallo ha più di un numero, <code>"a"</code> se ne ha uno solo.</p>""",
        tests=[([0, 1, 2, 4, 5, 7],), ([0, 2, 3, 4, 6, 8, 9],), ([-3, -2, -1, 1],)],
        hidden=[([],), ([5],), (list(range(-10, 11)),), (sorted(R.sample(range(-200, 200), 120)),)],
        ref='''from itertools import groupby
def intervalli(nums):
    out = []
    for _, g in groupby(enumerate(nums), lambda p: p[1] - p[0]):
        g = [x for _, x in g]
        out.append(f'{g[0]}->{g[-1]}' if len(g) > 1 else str(g[0]))
    return out
''',
    ),
    dict(
        id="regine", title="N regine", diff="difficile", fn="regine", sig="regine(n: int) -> int",
        text="""<p>In quanti modi puoi mettere <code>n</code> regine su una scacchiera <code>n × n</code> in modo che
<b>nessuna ne minacci un'altra</b> (stessa riga, colonna o diagonale)?</p>
<p><code>1 ≤ n ≤ 9</code>.</p>""",
        tests=[(1,), (4,), (6,)],
        hidden=[(2,), (3,), (5,), (8,), (9,)],
        ref='''def regine(n, r=0, c=(), d=(), e=()):
    if r == n:
        return 1
    return sum(regine(n, r + 1, c + (x,), d + (r + x,), e + (r - x,))
               for x in range(n) if x not in c and r + x not in d and r - x not in e)
''',
    ),
    dict(
        id="ordine", title="Prima le fondamenta", diff="difficile", fn="ordine",
        sig="ordine(dipendenze: dict[str, list[str]]) -> list[str] | None",
        text="""<p><code>dipendenze[x]</code> è la lista dei compiti che devono essere fatti <b>prima</b> di <code>x</code>.
I compiti sono tutte le chiavi e tutti i nomi che compaiono nelle liste.</p>
<p>Restituisci un ordine valido per svolgerli tutti; se ce n'è più di uno, quello <b>lessicograficamente più piccolo</b>
(a ogni passo scegli il compito disponibile con il nome minore). Se le dipendenze hanno un <b>ciclo</b>, restituisci <code>None</code>.</p>""",
        tests=[({"tetto": ["muri"], "muri": ["fondamenta"], "porta": ["muri"]},), ({"b": [], "a": []},), ({"a": ["b"], "b": ["a"]},)],
        hidden=[({},), ({"x": ["x"]},), ({"c": ["a", "b"], "d": ["c"], "b": ["a"], "e": []},),
                ({"m": ["n"], "n": ["o"], "o": ["m"], "p": []},), ({"z": ["a", "a"], "y": ["b"], "b": []},),
                ({f"t{i:02}": [f"t{j:02}" for j in range(i) if R.random() < 0.15] for i in range(40)},)],
        ref='''import heapq
def ordine(dipendenze):
    nodi = set(dipendenze) | {d for v in dipendenze.values() for d in v}
    grado = {n: len(set(dipendenze.get(n, []))) for n in nodi}
    figli = {n: [] for n in nodi}
    for n, ds in dipendenze.items():
        for d in set(ds):
            figli[d].append(n)
    h = [n for n in nodi if not grado[n]]
    heapq.heapify(h)
    out = []
    while h:
        n = heapq.heappop(h)
        out.append(n)
        for f in figli[n]:
            grado[f] -= 1
            if not grado[f]:
                heapq.heappush(h, f)
    return out if len(out) == len(nodi) else None
''',
    ),
    dict(
        id="levenshtein", title="Distanza di edit", diff="medio", fn="levenshtein", sig="levenshtein(a: str, b: str) -> int",
        text="""<p>Restituisci il numero minimo di operazioni per trasformare <code>a</code> in <code>b</code>, dove un'operazione è
<b>inserire</b>, <b>cancellare</b> o <b>sostituire</b> un carattere (distanza di Levenshtein).</p>""",
        tests=[("gatto", "gatti"), ("kitten", "sitting"), ("", "abc")],
        hidden=[("", ""), ("abc", "abc"), ("intention", "execution"), ("pythonle", "wordle"),
                ("".join(R.choice("ab") for _ in range(120)), "".join(R.choice("ab") for _ in range(100)))],
        ref='''def levenshtein(a, b):
    riga = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prec, riga[0] = riga[0], i
        for j, y in enumerate(b, 1):
            prec, riga[j] = riga[j], min(riga[j] + 1, riga[j - 1] + 1, prec + (x != y))
    return riga[-1]
''',
    ),
    dict(
        id="pioggia", title="Dopo la pioggia", diff="difficile", fn="pioggia", sig="pioggia(altezze: list[int]) -> int",
        text="""<p><code>altezze</code> descrive un profilo di colonne larghe 1. Dopo un temporale, quante <b>unità d'acqua</b>
restano intrappolate tra le colonne?</p>
<p>Esempio: <code>[3, 0, 2]</code> trattiene 2 unità sopra la colonna centrale.</p>""",
        tests=[([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), ([4, 2, 0, 3, 2, 5],), ([1, 2, 3],)],
        hidden=[([],), ([5],), ([5, 0, 5],), ([3, 1, 2, 1, 3, 0, 4],), ([R.randint(0, 30) for _ in range(2000)],)],
        ref='''from itertools import accumulate
def pioggia(altezze):
    sx = accumulate(altezze, max)
    dx = [*accumulate(altezze[::-1], max)][::-1]
    return sum(min(a, b) - h for a, b, h in zip(sx, dx, altezze))
''',
    ),
    dict(
        id="appiattisci", title="Matrioske", diff="medio", fn="appiattisci", sig="appiattisci(x: list) -> list",
        text="""<p><code>x</code> è una lista che può contenere numeri, stringhe e altre liste, annidate a <b>qualsiasi profondità</b>.
Restituisci una lista piatta con tutti gli elementi non-lista, nello stesso ordine.</p>""",
        tests=[([1, [2, [3, 4]], 5],), ([[["a"]], "b", []],), ([],)],
        hidden=[([[[[[]]]]],), ([1, [2], [[3]], [[[4]]]],), (["ciao", ["mondo", [1, [2.5]]]],),
                ([[i, [i * 2, [i * 3]]] for i in range(30)],)],
        ref='''def appiattisci(x):
    return [y for e in x for y in (appiattisci(e) if isinstance(e, list) else [e])]
''',
    ),
    dict(
        id="descrivi", title="Guarda e dici", diff="medio", fn="descrivi", sig="descrivi(n: int) -> str",
        text="""<p>La sequenza "guarda e dici" parte da <code>"1"</code>; ogni termine <b>descrive</b> il precedente
leggendo i gruppi di cifre uguali: <code>"1"</code> è "un 1" → <code>"11"</code>, che è "due 1" → <code>"21"</code>,
poi <code>"1211"</code>, <code>"111221"</code>…</p>
<p>Restituisci l'<code>n</code>-esimo termine (<code>n ≥ 1</code>).</p>""",
        tests=[(1,), (4,), (6,)],
        hidden=[(2,), (10,), (20,)],
        ref='''from itertools import groupby
def descrivi(n):
    s = '1'
    for _ in range(n - 1):
        s = ''.join(f'{len([*g])}{k}' for k, g in groupby(s))
    return s
''',
    ),
    dict(
        id="fattorizza", title="Fattori primi", diff="medio", fn="fattorizza", sig="fattorizza(n: int) -> str",
        text="""<p>Scomponi <code>n ≥ 2</code> in <b>fattori primi</b> e restituisci una stringa come <code>"2^3 * 3 * 5"</code>:
fattori in ordine crescente, separati da <code>" * "</code>, con l'esponente (<code>^k</code>) solo se maggiore di 1.</p>""",
        tests=[(120,), (17,), (1024,)],
        hidden=[(2,), (360,), (999999,), (2 ** 5 * 3 ** 4 * 7,), (1000003,), (600851475143,)],
        ref='''from collections import Counter
def fattorizza(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1
            n //= d
        d += 1
    if n > 1:
        f[n] += 1
    return ' * '.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(f.items()))
''',
    ),
    dict(
        id="cammino", title="Il sentiero", diff="difficile", fn="cammino", sig="cammino(griglia: list[list[int]]) -> int",
        text="""<p>Ogni cella di <code>griglia</code> ha un costo positivo. Parti dall'angolo in alto a sinistra e arriva
in basso a destra muovendoti in <b>quattro direzioni</b> (anche verso l'alto e a sinistra).</p>
<p>Restituisci il costo minimo del percorso: la somma delle celle attraversate, comprese partenza e arrivo.
I test nascosti arrivano a griglie 40×40.</p>""",
        tests=[([[1, 3, 1], [1, 5, 1], [4, 2, 1]],), ([[5]],), ([[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]],)],
        hidden=[([[1, 2, 3]],), ([[1], [2], [3]],), ([[1, 100, 1, 1], [1, 100, 1, 100], [1, 1, 1, 100], [100, 100, 1, 1]],),
                ([[R.randint(1, 9) for _ in range(40)] for _ in range(40)],)],
        ref='''import heapq
def cammino(griglia):
    R, C = len(griglia), len(griglia[0])
    dist = {(0, 0): griglia[0][0]}
    h = [(griglia[0][0], 0, 0)]
    while h:
        d, r, c = heapq.heappop(h)
        if (r, c) == (R - 1, C - 1):
            return d
        if d > dist[r, c]:
            continue
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < R and 0 <= x < C and d + griglia[y][x] < dist.get((y, x), float('inf')):
                dist[y, x] = d + griglia[y][x]
                heapq.heappush(h, (dist[y, x], y, x))
''',
    ),
]


for c in CHALLENGES:
    C("x-" + c["id"], c["title"], 13, c["diff"], c["text"], c["ref"],
      [T(*a) for a in c["tests"]], [T(*a) for a in c["hidden"]], fn=c["fn"])

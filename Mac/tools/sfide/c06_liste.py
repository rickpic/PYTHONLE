# Capitolo 6 — Liste, tuple e tabelle (matrici)
from build import C, T, ts, rng

CH = 6


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c06-" + id, title, CH, diff, text, ref, tests, hidden)


# ---------------------------------------------------------------- famiglia: predicati × operazioni su liste
PRED = [
    ("pari", "pari", "x % 2 == 0", ""),
    ("dispari", "dispari", "x % 2 != 0", ""),
    ("positivi", "positivi (maggiori di zero)", "x > 0", ""),
    ("negativi", "negativi", "x < 0", ""),
    ("multipli3", "multipli di 3", "x % 3 == 0", ""),
    ("sopra-media", "maggiori della media della lista", "x > media", "    media = sum(lista) / len(lista) if lista else 0\n"),
    ("primi", "primi", "x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))", ""),
    ("palindromi", "palindromi (non negativi e uguali se letti al contrario, come 121)", "x >= 0 and str(x) == str(x)[::-1]", ""),
]
OPS = [
    ("filtra", "Filtra i {p}", "facile", "restituisce la lista dei numeri {p} di <code>lista</code>, nell'ordine originale",
     "    return [x for x in lista if {c}]\n"),
    ("conta", "Conta i {p}", "facile", "restituisce quanti sono i numeri {p} di <code>lista</code>",
     "    n = 0\n    for x in lista:\n        if {c}:\n            n += 1\n    return n\n"),
    ("somma", "Somma dei {p}", "facile", "restituisce la somma dei numeri {p} di <code>lista</code> (0 se non ce ne sono)",
     "    return sum(x for x in lista if {c})\n"),
    ("indice", "Primo dei {p}", "facile", "restituisce l'<b>indice</b> del primo numero {p} di <code>lista</code>, oppure <code>-1</code> se non ce ne sono",
     "    for i, x in enumerate(lista):\n        if {c}:\n            return i\n    return -1\n"),
    ("rimuovi", "Togli i {p}", "medio", "<b>modifica</b> la lista ricevuta eliminando i numeri {p} e non restituisce nulla (attenzione: non rimuovere elementi mentre scorri la lista con un for)",
     "    lista[:] = [x for x in lista if not ({c})]\n"),
    ("massimo", "Il più grande dei {p}", "facile", "restituisce il più grande numero {p} di <code>lista</code>, oppure <code>None</code> se non ce ne sono",
     "    best = None\n    for x in lista:\n        if ({c}) and (best is None or x > best):\n            best = x\n    return best\n"),
]
LISTE = [[3, 8, -2, 7, 11, 0, 121, -9, 6], [], [5], [2, 4, 6, 8, 10], [-1, -3, 13, 22, 9, 33, 17, 1], [7, 7, 7], [100, -100, 50, 3, 2, 131]]
for ps, pdesc, cond, pre in PRED:
    for os_, title, diff, desc, body in OPS:
        fn = f"{os_}_{ps.replace('-', '_')}"
        ref = f"def {fn}(lista):\n" + pre + body.format(c=cond)
        if os_ == "rimuovi":
            tests = [T(setup=f"l = {l!r}\n{fn}(l)", code="l") for l in LISTE[:3]]
            hidden = [T(setup=f"l = {l!r}\n{fn}(l)", code="l") for l in LISTE[3:]] + [T(code=f"{fn}([1, 2, 3])")]
            if ps == "sopra-media":
                ref = f"def {fn}(lista):\n    media = sum(lista) / len(lista) if lista else 0\n    lista[:] = [x for x in lista if not (x > media)]\n"
        else:
            tests, hidden = ts(*[(l,) for l in LISTE[:3]]), ts(*[(l,) for l in LISTE[3:]])
        nome = {"multipli3": "multipli di 3", "sopra-media": "sopra la media"}.get(ps, ps)
        C(f"c06-{os_}-{ps}", title.format(p=nome), CH, diff,
          f"<p>Scrivi <code>{fn}(lista)</code> che {desc.format(p=pdesc)}.</p>", ref, tests, hidden)

# ---------------------------------------------------------------- algoritmi sulle liste
E("ruota-sx", "Ruota a sinistra", "facile", "<p>Scrivi <code>ruota(lista, k)</code> che restituisce una nuova lista ruotata di <code>k</code> posizioni verso sinistra (<code>k</code> può superare la lunghezza). <code>([1,2,3,4], 1)</code> → <code>[2,3,4,1]</code>.</p>", '''
def ruota(lista, k):
    if not lista:
        return []
    k %= len(lista)
    return lista[k:] + lista[:k]
''', ts(([1, 2, 3, 4], 1), ([1, 2, 3], 5), ([], 3)), ts(([1, 2, 3, 4], 0), ([9], 7), ([1, 2, 3, 4, 5], -1)))

E("duplicati", "Senza duplicati", "facile", "<p>Scrivi <code>unici(lista)</code> che restituisce una nuova lista senza duplicati, mantenendo la <b>prima</b> occorrenza di ogni elemento nell'ordine originale.</p>", '''
def unici(lista):
    out = []
    for x in lista:
        if x not in out:
            out.append(x)
    return out
''', ts(([3, 1, 3, 2, 1],), ([],), (["a", "b", "a"],)), ts(([1, 1, 1],), ([5, 4, 3],)))

E("secondo-massimo", "Il secondo più grande", "medio", "<p>Scrivi <code>secondo(lista)</code> che restituisce il secondo valore più grande <b>distinto</b> della lista, oppure <code>None</code> se non esiste. Non ordinare la lista.</p>", '''
def secondo(lista):
    primo = sec = None
    for x in lista:
        if primo is None or x > primo:
            primo, sec = x, primo
        elif x != primo and (sec is None or x > sec):
            sec = x
    return sec
''', ts(([4, 9, 2, 9, 7],), ([5, 5],), ([],)), ts(([1, 2],), ([-1, -5, -3],), ([3, 3, 2, 2, 1],)))

E("cumulativa", "Somma cumulativa", "facile", "<p>Scrivi <code>cumulativa(lista)</code> che restituisce la lista delle somme parziali: <code>[1, 2, 3]</code> → <code>[1, 3, 6]</code>.</p>", '''
def cumulativa(lista):
    out, s = [], 0
    for x in lista:
        s += x
        out.append(s)
    return out
''', ts(([1, 2, 3],), ([],), ([5, -5, 5],)), ts(([0, 0],), ([10],)))

E("differenze", "Differenze consecutive", "facile", "<p>Scrivi <code>differenze(lista)</code> che restituisce <code>[lista[1]-lista[0], lista[2]-lista[1], …]</code>.</p>", '''
def differenze(lista):
    return [lista[i + 1] - lista[i] for i in range(len(lista) - 1)]
''', ts(([1, 4, 9, 16],), ([5],), ([],)), ts(([3, 1, 4, 1, 5],),))

E("intercala", "Intercala", "facile", "<p>Scrivi <code>intercala(a, b)</code> che restituisce <code>[a[0], b[0], a[1], b[1], …]</code>; se una lista è più lunga, i suoi elementi in più vanno in fondo.</p>", '''
def intercala(a, b):
    out = []
    for i in range(max(len(a), len(b))):
        if i < len(a):
            out.append(a[i])
        if i < len(b):
            out.append(b[i])
    return out
''', ts(([1, 2, 3], ["a", "b", "c"]), ([1], [2, 3, 4]), ([], [])), ts(([1, 2, 3, 4], ["x"]),))

E("blocchi", "A blocchi di k", "facile", "<p>Scrivi <code>blocchi(lista, k)</code> che divide la lista in sottoliste di <code>k</code> elementi (l'ultima può essere più corta).</p>", '''
def blocchi(lista, k):
    return [lista[i:i + k] for i in range(0, len(lista), k)]
''', ts(([1, 2, 3, 4, 5], 2), ([1, 2, 3], 3), ([], 4)), ts(([1, 2, 3], 5), (list(range(10)), 3)))

E("zeri-in-fondo", "Zeri in fondo", "medio", "<p>Scrivi <code>zeri_in_fondo(lista)</code> che <b>modifica</b> la lista spostando tutti gli zeri in fondo e mantenendo l'ordine degli altri elementi. Non restituisce nulla.</p>", '''
def zeri_in_fondo(lista):
    altri = [x for x in lista if x != 0]
    lista[:] = altri + [0] * (len(lista) - len(altri))
''', [T(setup="l = [0, 1, 0, 3, 12]\nzeri_in_fondo(l)", code="l"), T(setup="l = []\nzeri_in_fondo(l)", code="l"), T(setup="l = [0, 0]\nzeri_in_fondo(l)", code="l")],
  [T(setup="l = [5, 0, 0, 5, 0, -1]\nzeri_in_fondo(l)", code="l"), T(code="zeri_in_fondo([0, 1])")])

E("inverti-in-place", "Inverti sul posto", "medio", "<p>Scrivi <code>inverti(lista)</code> che inverte la lista <b>sul posto</b> scambiando gli elementi a coppie (primo con ultimo, secondo con penultimo, …), senza usare <code>reverse</code>, slicing o una nuova lista. Non restituisce nulla.</p>", '''
def inverti(lista):
    i, j = 0, len(lista) - 1
    while i < j:
        lista[i], lista[j] = lista[j], lista[i]
        i += 1
        j -= 1
''', [T(setup="l = [1, 2, 3, 4]\ninverti(l)", code="l"), T(setup="l = [1, 2, 3]\ninverti(l)", code="l"), T(setup="l = []\ninverti(l)", code="l")],
  [T(setup="l = ['a']\ninverti(l)", code="l"), T(code="inverti([1, 2])")])

E("moda", "La moda", "medio", "<p>Scrivi <code>moda(lista)</code> che restituisce l'elemento più frequente della lista non vuota; a parità, quello che compare <b>prima</b>.</p>", '''
def moda(lista):
    best = lista[0]
    for x in lista:
        if lista.count(x) > lista.count(best):
            best = x
    return best
''', ts(([1, 2, 2, 3, 3, 3],), ([4, 5, 4, 5],), ([9],)), ts((["a", "b", "b"],), ([1, 2, 3],)))

E("mediana", "La mediana", "medio", "<p>Scrivi <code>mediana(lista)</code> che restituisce la mediana della lista non vuota: il valore centrale della lista ordinata, oppure la media dei due centrali se gli elementi sono in numero pari. Non modificare la lista originale.</p>", '''
def mediana(lista):
    s = sorted(lista)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2
''', ts(([3, 1, 2],), ([4, 1, 3, 2],), ([7],)), ts(([5, 5, 1, 9, 2, 8],), ([-1, -2],)))

E("una-volta", "Elementi solitari", "facile", "<p>Scrivi <code>solitari(lista)</code> che restituisce gli elementi che compaiono <b>una sola volta</b>, nell'ordine originale.</p>", '''
def solitari(lista):
    return [x for x in lista if lista.count(x) == 1]
''', ts(([1, 2, 2, 3, 4, 4, 5],), ([1, 1],), ([],)), ts((["a", "b", "c", "a"],),))

E("inserisci-ordinato", "Inserisci in ordine", "medio", "<p>Scrivi <code>inserisci(lista, x)</code>: <code>lista</code> è ordinata in modo crescente; inserisci <code>x</code> <b>al suo posto</b> modificando la lista (dopo eventuali elementi uguali) e non restituire nulla. Non usare <code>sort</code>.</p>", '''
def inserisci(lista, x):
    i = 0
    while i < len(lista) and lista[i] <= x:
        i += 1
    lista.insert(i, x)
''', [T(setup="l = [1, 3, 5]\ninserisci(l, 4)", code="l"), T(setup="l = []\ninserisci(l, 7)", code="l"), T(setup="l = [1, 2, 2]\ninserisci(l, 2)", code="l")],
  [T(setup="l = [5, 6]\ninserisci(l, 0)", code="l"), T(setup="l = [5, 6]\ninserisci(l, 9)", code="l")])

E("frequenze-lista", "Coppie (valore, quante volte)", "medio", "<p>Scrivi <code>frequenze(lista)</code> che restituisce una lista di tuple <code>(valore, conteggio)</code>, una per ogni valore distinto, nell'ordine della prima comparsa.</p>", '''
def frequenze(lista):
    out = []
    for x in lista:
        if x not in [v for v, _ in out]:
            out.append((x, lista.count(x)))
    return out
''', ts(([1, 2, 1, 3, 1],), ([],), (["a"],)), ts(([5, 5, 4, 4, 4],),))

E("finestra", "Somme a finestra", "facile", "<p>Scrivi <code>finestre(lista, k)</code> che restituisce la lista delle somme di tutte le sottoliste contigue di lunghezza <code>k</code> (vuota se <code>k &gt; len(lista)</code>).</p>", '''
def finestre(lista, k):
    return [sum(lista[i:i + k]) for i in range(len(lista) - k + 1)]
''', ts(([1, 2, 3, 4, 5], 2), ([1, 2, 3], 3), ([1, 2], 5)), ts(([4, -1, 2, 7, 0, 3], 3), ([9], 1)))

E("coppia-somma", "Due che sommano k", "medio", "<p>Scrivi <code>coppia(lista, k)</code> che restituisce la tupla di indici <code>(i, j)</code> con <code>i &lt; j</code> e <code>lista[i] + lista[j] == k</code>, scegliendo la prima per <code>i</code> e poi per <code>j</code>; <code>None</code> se non esiste.</p>", '''
def coppia(lista, k):
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] + lista[j] == k:
                return i, j
    return None
''', ts(([2, 7, 11, 15], 9), ([3, 3], 6), ([1, 2, 3], 7)), ts(([], 0), ([5, 1, 4, 0, 5], 5), ([1, 1, 1], 2)))

E("partiziona", "Partiziona", "facile", "<p>Scrivi <code>partiziona(lista, p)</code> che restituisce la tupla <code>(minori, uguali, maggiori)</code> di tre liste con gli elementi rispettivamente minori, uguali e maggiori di <code>p</code>, nell'ordine originale.</p>", '''
def partiziona(lista, p):
    return [x for x in lista if x < p], [x for x in lista if x == p], [x for x in lista if x > p]
''', ts(([5, 1, 7, 5, 3, 9], 5), ([], 0), ([1, 2], 3)), ts(([4, 4, 4], 4),))

E("ripeti-elementi", "Ogni elemento k volte", "facile", "<p>Scrivi <code>ripeti(lista, k)</code> che restituisce una lista in cui ogni elemento compare <code>k</code> volte di fila: <code>([1, 2], 3)</code> → <code>[1, 1, 1, 2, 2, 2]</code>.</p>", '''
def ripeti(lista, k):
    return [x for x in lista for _ in range(k)]
''', ts(([1, 2], 3), (["a"], 2), ([1, 2], 0)), ts(([], 5),))

E("crescente-contigua", "Il tratto crescente più lungo", "medio", "<p>Scrivi <code>tratto(lista)</code> che restituisce la sottolista <b>contigua</b> strettamente crescente più lunga (la prima, a parità).</p>", '''
def tratto(lista):
    best, cur = [], []
    for x in lista:
        cur = cur + [x] if cur and x > cur[-1] else [x]
        if len(cur) > len(best):
            best = cur
    return best
''', ts(([1, 2, 1, 2, 3, 0],), ([5, 4, 3],), ([],)), ts(([1, 3, 5, 2, 4, 6, 8],), ([2, 2, 2],)))

E("scambia-estremi", "Scambia il primo e l'ultimo", "facile", "<p>Scrivi <code>scambia(lista)</code> che scambia il primo e l'ultimo elemento <b>modificando</b> la lista (se ha almeno 2 elementi) e la restituisce.</p>", '''
def scambia(lista):
    if len(lista) >= 2:
        lista[0], lista[-1] = lista[-1], lista[0]
    return lista
''', ts(([1, 2, 3],), ([5],), ([],)), [T(setup="l = [1, 2]\nscambia(l)", code="l")])

E("alias", "Copia o alias?", "medio", "<p>Scrivi <code>aggiungi_copia(lista, x)</code> che restituisce una <b>nuova</b> lista uguale a <code>lista</code> con <code>x</code> in fondo, <b>senza modificare</b> la lista originale.</p>", '''
def aggiungi_copia(lista, x):
    nuova = list(lista)
    nuova.append(x)
    return nuova
''', [T(code="aggiungi_copia([1, 2], 3)"), T(setup="l = [1]\nn = aggiungi_copia(l, 2)", code="(l, n)"), T(setup="l = []\nn = aggiungi_copia(l, 0)", code="l is n")],
  [T(code="aggiungi_copia([], 'a')")])

E("min-max", "Minimo e massimo", "facile", "<p>Scrivi <code>min_max(lista)</code> che restituisce la tupla <code>(minimo, massimo)</code> della lista non vuota, con un solo ciclo e senza usare <code>min</code>/<code>max</code>.</p>", '''
def min_max(lista):
    lo = hi = lista[0]
    for x in lista:
        if x < lo:
            lo = x
        if x > hi:
            hi = x
    return lo, hi
''', ts(([3, 9, -2, 7],), ([5],), ([1, 1],)), ts(([-5, -10, -1],),))

E("posizione-massimo", "Dov'è il massimo", "facile", "<p>Scrivi <code>indice_massimo(lista)</code> che restituisce l'indice del valore massimo (il primo, se ripetuto) della lista non vuota.</p>", '''
def indice_massimo(lista):
    best = 0
    for i in range(1, len(lista)):
        if lista[i] > lista[best]:
            best = i
    return best
''', ts(([3, 9, 2, 9],), ([7],), ([1, 2, 3],)), ts(([-1, -1, -2],),))

E("lista-tuple", "Da due liste a coppie", "facile", "<p>Scrivi <code>accoppia(nomi, voti)</code> che restituisce la lista di tuple <code>(nome, voto)</code>, ma solo per i voti sufficienti (≥ 18).</p>", '''
def accoppia(nomi, voti):
    return [(n, v) for n, v in zip(nomi, voti) if v >= 18]
''', ts((["Ada", "Bob", "Cy"], [30, 15, 18]), ([], []), (["X"], [17])), ts((["a", "b"], [18, 31]),))

E("separa-tuple", "Spacchetta le coppie", "facile", "<p>Scrivi <code>separa(coppie)</code> che riceve una lista di tuple <code>(a, b)</code> e restituisce la tupla di due liste <code>([tutti gli a], [tutti i b])</code>.</p>", '''
def separa(coppie):
    return [a for a, _ in coppie], [b for _, b in coppie]
''', ts(([(1, "x"), (2, "y")],), ([],), ([(0, 0)],)), ts(([(1, 2), (3, 4), (5, 6)],),))

E("tupla-statistiche", "Statistiche in una tupla", "facile", "<p>Scrivi <code>statistiche(lista)</code> che restituisce la tupla <code>(minimo, massimo, media)</code> della lista non vuota.</p>", '''
def statistiche(lista):
    return min(lista), max(lista), sum(lista) / len(lista)
''', ts(([1, 2, 3, 4],), ([5],), ([-2, 2],)), ts(([10, 0, 5],),))

E("unisci-ordinate", "Fondi due liste ordinate", "medio", "<p>Scrivi <code>fondi(a, b)</code>: <code>a</code> e <code>b</code> sono ordinate in modo crescente. Restituisci la lista ordinata con tutti i loro elementi, <b>senza</b> usare <code>sort</code>/<code>sorted</code> (scorri le due liste con due indici).</p>", '''
def fondi(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]
''', ts(([1, 4, 7], [2, 3, 9]), ([], [1, 2]), ([5], [])), ts(([1, 1, 2], [1, 3]), ([10, 20], [1, 2, 3])))

E("lista-di-liste", "Somma delle sottoliste", "facile", "<p>Scrivi <code>somme(liste)</code> che riceve una lista di liste di numeri e restituisce la lista delle loro somme.</p>", '''
def somme(liste):
    return [sum(l) for l in liste]
''', ts(([[1, 2], [3], []],), ([],), ([[5, 5, 5]],)), ts(([[-1, 1], [2, 2]],),))

E("appiattisci-2", "Appiattisci di un livello", "facile", "<p>Scrivi <code>appiattisci(liste)</code> che trasforma una lista di liste in un'unica lista con tutti gli elementi in ordine.</p>", '''
def appiattisci(liste):
    out = []
    for l in liste:
        out.extend(l)
    return out
''', ts(([[1, 2], [3], []],), ([],), ([["a"], ["b", "c"]],)), ts(([[1], [2], [3]],),))

E("istogramma", "Istogramma testuale", "medio", "<p>Scrivi <code>istogramma(valori)</code> che restituisce una stringa con una riga per ogni valore, formata da tanti <code>'#'</code> quanto il valore; righe separate da <code>'\\n'</code>.</p>", '''
def istogramma(valori):
    return '\\n'.join('#' * v for v in valori)
''', ts(([3, 1, 4],), ([],), ([0, 2],)), ts(([5],),))

E("rimuovi-tutti", "Rimuovi tutte le occorrenze", "facile", "<p>Scrivi <code>rimuovi_tutti(lista, x)</code> che <b>modifica</b> la lista togliendo ogni occorrenza di <code>x</code> e restituisce quante ne ha tolte. Suggerimento: un ciclo <code>while x in lista</code>.</p>", '''
def rimuovi_tutti(lista, x):
    n = 0
    while x in lista:
        lista.remove(x)
        n += 1
    return n
''', [T(setup="l = [1, 2, 1, 3, 1]\nn = rimuovi_tutti(l, 1)", code="(n, l)"), T(code="rimuovi_tutti([], 5)"), T(setup="l = [2, 2]\nn = rimuovi_tutti(l, 3)", code="(n, l)")],
  [T(setup="l = ['a', 'b', 'a']\nn = rimuovi_tutti(l, 'a')", code="(n, l)")])

E("equilibrio", "Punto di equilibrio", "medio", "<p>Scrivi <code>equilibrio(lista)</code> che restituisce il primo indice <code>i</code> tale che la somma degli elementi prima di <code>i</code> è uguale alla somma di quelli dopo <code>i</code> (esclusi entrambi <code>lista[i]</code>); <code>-1</code> se non esiste.</p>", '''
def equilibrio(lista):
    sx, tot = 0, sum(lista)
    for i, x in enumerate(lista):
        if sx == tot - sx - x:
            return i
        sx += x
    return -1
''', ts(([1, 7, 3, 6, 5, 6],), ([1, 2, 3],), ([5],)), ts(([],), ([2, 1, -1],), ([0, 0, 0],)))

E("conta-crescite", "Quante volte sale", "facile", "<p>Scrivi <code>salite(lista)</code> che conta quante volte un elemento è <b>strettamente maggiore</b> del precedente.</p>", '''
def salite(lista):
    return sum(1 for a, b in zip(lista, lista[1:]) if b > a)
''', ts(([1, 3, 2, 5, 5, 6],), ([],), ([9, 8, 7],)), ts(([1, 2, 3, 4],),))

E("ordinata", "È ordinata?", "facile", "<p>Scrivi <code>ordinata(lista)</code> che restituisce <code>True</code> se la lista è ordinata in modo non decrescente.</p>", '''
def ordinata(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True
''', ts(([1, 2, 2, 5],), ([3, 1],), ([],)), ts(([7],), (["a", "b", "c"],), ([1, 2, 3, 0],)))

E("prodotto-escluso", "Prodotto degli altri", "difficile", "<p>Scrivi <code>prodotti(lista)</code> che restituisce una lista in cui l'elemento <code>i</code> è il prodotto di tutti gli elementi <b>tranne</b> <code>lista[i]</code>, senza usare la divisione.</p>", '''
def prodotti(lista):
    n = len(lista)
    out = [1] * n
    p = 1
    for i in range(n):
        out[i] = p
        p *= lista[i]
    p = 1
    for i in range(n - 1, -1, -1):
        out[i] *= p
        p *= lista[i]
    return out
''', ts(([1, 2, 3, 4],), ([5],), ([2, 0, 3],)), ts(([],), ([0, 0, 1],), ([-1, 2, -3],)))

E("massima-somma", "Sottolista di somma massima", "difficile", "<p>Scrivi <code>somma_massima(lista)</code> che restituisce la somma massima di una sottolista <b>contigua non vuota</b> della lista non vuota (algoritmo di Kadane).</p>", '''
def somma_massima(lista):
    best = cur = lista[0]
    for x in lista[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best
''', ts(([-2, 1, -3, 4, -1, 2, 1, -5, 4],), ([-3, -1, -2],), ([5],)), ts(([1, 2, 3],), ([2, -10, 2, 2],)))

# ---------------------------------------------------------------- tabelle (matrici)
M1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
M2 = [[5, -1], [0, 3], [2, 2]]
M3 = [[7]]
MS = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]


def MAT(id, title, diff, text, ref, extra=(), hidden_extra=(), base=True):
    vis = ts((M1,), (M2,)) if base else []
    C("c06-mat-" + id, title, CH, diff, text, ref, vis + list(extra), ts((M3,), (MS,)) + list(hidden_extra) if base else list(hidden_extra))


E("mat-zeri", "Matrice di zeri", "facile", "<p>Scrivi <code>zeri(righe, colonne)</code> che restituisce una matrice (lista di liste) <code>righe × colonne</code> piena di 0. Attenzione: le righe devono essere liste <b>diverse</b>, non la stessa lista ripetuta.</p>", '''
def zeri(righe, colonne):
    return [[0] * colonne for _ in range(righe)]
''', ts((2, 3), (1, 1), (0, 4)), [T(setup="m = zeri(2, 2)\nm[0][0] = 5", code="m")])

E("mat-identita", "Matrice identità", "facile", "<p>Scrivi <code>identita(n)</code> che restituisce la matrice identità <code>n × n</code> (1 sulla diagonale, 0 altrove).</p>", '''
def identita(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]
''', ts(3, 1, 0), ts(4,))

E("mat-scacchiera", "Scacchiera", "facile", "<p>Scrivi <code>scacchiera(n)</code> che restituisce una matrice <code>n × n</code> in cui la cella <code>(i, j)</code> vale 1 se <code>i + j</code> è pari, 0 altrimenti.</p>", '''
def scacchiera(n):
    return [[(i + j + 1) % 2 for j in range(n)] for i in range(n)]
''', ts(3, 1, 2), ts(5,))

E("mat-tabellina", "Tavola pitagorica", "facile", "<p>Scrivi <code>pitagorica(n)</code> che restituisce la matrice <code>n × n</code> con <code>m[i][j] = (i+1)·(j+1)</code>.</p>", '''
def pitagorica(n):
    return [[(i + 1) * (j + 1) for j in range(n)] for i in range(n)]
''', ts(3, 1, 0), ts(6,))

MAT("trasposta", "Trasposta", "facile", "<p>Scrivi <code>trasposta(m)</code> che restituisce la trasposta della matrice <code>m</code> (righe e colonne scambiate), senza modificare <code>m</code>.</p>", '''
def trasposta(m):
    return [[m[i][j] for i in range(len(m))] for j in range(len(m[0]))]
''')
MAT("somma-righe", "Somma delle righe", "facile", "<p>Scrivi <code>somma_righe(m)</code> che restituisce la lista delle somme di ogni riga.</p>", '''
def somma_righe(m):
    return [sum(r) for r in m]
''')
MAT("somma-colonne", "Somma delle colonne", "facile", "<p>Scrivi <code>somma_colonne(m)</code> che restituisce la lista delle somme di ogni colonna.</p>", '''
def somma_colonne(m):
    return [sum(m[i][j] for i in range(len(m))) for j in range(len(m[0]))]
''')
MAT("max-righe", "Massimo di ogni riga", "facile", "<p>Scrivi <code>massimi(m)</code> che restituisce la lista dei valori massimi di ogni riga.</p>", '''
def massimi(m):
    return [max(r) for r in m]
''')
MAT("min-colonne", "Minimo di ogni colonna", "facile", "<p>Scrivi <code>minimi(m)</code> che restituisce la lista dei valori minimi di ogni colonna.</p>", '''
def minimi(m):
    return [min(col) for col in zip(*m)]
''')
MAT("riga-max", "La riga più pesante", "facile", "<p>Scrivi <code>riga_max(m)</code> che restituisce l'<b>indice</b> della riga con somma massima (la prima, a parità).</p>", '''
def riga_max(m):
    best = 0
    for i in range(1, len(m)):
        if sum(m[i]) > sum(m[best]):
            best = i
    return best
''')
MAT("pos-max", "Dov'è il massimo", "facile", "<p>Scrivi <code>pos_max(m)</code> che restituisce la tupla <code>(riga, colonna)</code> del valore massimo (il primo scorrendo per righe).</p>", '''
def pos_max(m):
    best = (0, 0)
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] > m[best[0]][best[1]]:
                best = (i, j)
    return best
''')
MAT("conta-maggiori", "Quanti sopra la soglia", "facile", "<p>Scrivi <code>sopra(m, k)</code> che conta gli elementi della matrice maggiori di <code>k</code>.</p>", '''
def sopra(m, k):
    return sum(1 for r in m for x in r if x > k)
''', ts((M1, 4), (M2, 0)), ts((M3, 7), (MS, 2)), base=False)
MAT("appiattisci", "Da matrice a lista", "facile", "<p>Scrivi <code>lista(m)</code> che restituisce tutti gli elementi della matrice in un'unica lista, riga per riga.</p>", '''
def lista(m):
    return [x for r in m for x in r]
''')
MAT("scala", "Moltiplica per k", "facile", "<p>Scrivi <code>scala(m, k)</code> che restituisce una <b>nuova</b> matrice con ogni elemento moltiplicato per <code>k</code>.</p>", '''
def scala(m, k):
    return [[x * k for x in r] for r in m]
''', ts((M1, 2), (M2, -1)), ts((M3, 0), (MS, 3)), base=False)
MAT("specchia", "Specchio orizzontale", "facile", "<p>Scrivi <code>specchia(m)</code> che restituisce una nuova matrice con ogni riga invertita (specchio sinistra-destra).</p>", '''
def specchia(m):
    return [r[::-1] for r in m]
''')
MAT("capovolgi", "Sottosopra", "facile", "<p>Scrivi <code>capovolgi(m)</code> che restituisce una nuova matrice con le righe in ordine inverso.</p>", '''
def capovolgi(m):
    return [r[:] for r in m[::-1]]
''')
MAT("ruota90", "Ruota di 90°", "medio", "<p>Scrivi <code>ruota(m)</code> che restituisce la matrice ruotata di 90° in senso <b>orario</b>: la prima colonna letta dal basso diventa la prima riga.</p>", '''
def ruota(m):
    return [[m[i][j] for i in range(len(m) - 1, -1, -1)] for j in range(len(m[0]))]
''')
MAT("cornice", "Somma della cornice", "medio", "<p>Scrivi <code>cornice(m)</code> che restituisce la somma degli elementi sul <b>bordo</b> della matrice (ogni elemento contato una volta).</p>", '''
def cornice(m):
    R, C = len(m), len(m[0])
    return sum(m[i][j] for i in range(R) for j in range(C) if i in (0, R - 1) or j in (0, C - 1))
''')
MAT("vicini", "Somma dei vicini", "medio", "<p>Scrivi <code>vicini(m)</code> che restituisce una nuova matrice in cui ogni cella contiene la somma dei suoi vicini in orizzontale e verticale (2, 3 o 4 vicini, ignorando quelli fuori dalla matrice).</p>", '''
def vicini(m):
    R, C = len(m), len(m[0])
    out = []
    for i in range(R):
        riga = []
        for j in range(C):
            s = 0
            for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= a < R and 0 <= b < C:
                    s += m[a][b]
            riga.append(s)
        out.append(riga)
    return out
''')
MAT("somma-mat", "Somma di matrici", "facile", "<p>Scrivi <code>somma(a, b)</code> che restituisce la somma elemento per elemento di due matrici della stessa forma.</p>", '''
def somma(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]
''', ts((M1, M1), (M2, [[1, 1], [1, 1], [1, 1]])), ts((M3, [[-7]]),), base=False)
MAT("prodotto", "Prodotto righe per colonne", "difficile", "<p>Scrivi <code>prodotto(a, b)</code> che restituisce il prodotto righe per colonne della matrice <code>a</code> (n×k) per la matrice <code>b</code> (k×m).</p>", '''
def prodotto(a, b):
    return [[sum(a[i][t] * b[t][j] for t in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
''', ts((M1, M1), (M2, [[1, 0, 2], [3, 1, 0]])), ts((M3, [[2, 3]]), ([[1, 2]], [[3], [4]])), base=False)

C("c06-mat-diagonale", "Diagonale principale", CH, "facile", "<p>Scrivi <code>diagonale(m)</code> che restituisce la lista degli elementi sulla diagonale principale della matrice quadrata.</p>", '''
def diagonale(m):
    return [m[i][i] for i in range(len(m))]
''', ts((M1,), (M3,)), ts((MS,), ([[1, 2], [3, 4]],)))
C("c06-mat-antidiagonale", "Diagonale secondaria", CH, "facile", "<p>Scrivi <code>antidiagonale(m)</code> che restituisce la lista degli elementi della diagonale secondaria (dall'alto a destra verso il basso a sinistra) della matrice quadrata.</p>", '''
def antidiagonale(m):
    n = len(m)
    return [m[i][n - 1 - i] for i in range(n)]
''', ts((M1,), (M3,)), ts((MS,), ([[1, 2], [3, 4]],)))
C("c06-mat-traccia", "Traccia", CH, "facile", "<p>Scrivi <code>traccia(m)</code> che restituisce la somma degli elementi della diagonale principale della matrice quadrata.</p>", '''
def traccia(m):
    return sum(m[i][i] for i in range(len(m)))
''', ts((M1,), (M3,)), ts((MS,),))
C("c06-mat-simmetrica", "Simmetrica?", CH, "facile", "<p>Scrivi <code>simmetrica(m)</code> che restituisce <code>True</code> se la matrice quadrata è uguale alla sua trasposta.</p>", '''
def simmetrica(m):
    n = len(m)
    return all(m[i][j] == m[j][i] for i in range(n) for j in range(n))
''', ts((M1,), (MS,)), ts((M3,), ([[1, 2], [2, 1]],), ([[1, 2], [3, 1]],)))
C("c06-mat-triangolare", "Triangolare superiore", CH, "medio", "<p>Scrivi <code>triangolare(m)</code> che restituisce <code>True</code> se tutti gli elementi <b>sotto</b> la diagonale principale della matrice quadrata sono zero.</p>", '''
def triangolare(m):
    return all(m[i][j] == 0 for i in range(len(m)) for j in range(i))
''', ts((M1,), ([[1, 2], [0, 3]],)), ts((M3,), ([[0, 0], [1, 0]],), ([[1, 2, 3], [0, 4, 5], [0, 0, 6]],)))
C("c06-mat-magico", "Quadrato magico", CH, "difficile", "<p>Scrivi <code>magico(m)</code> che restituisce <code>True</code> se la matrice quadrata è un quadrato magico: tutte le righe, tutte le colonne e le due diagonali hanno la stessa somma.</p>", '''
def magico(m):
    n = len(m)
    somme = [sum(r) for r in m] + [sum(c) for c in zip(*m)]
    somme.append(sum(m[i][i] for i in range(n)))
    somme.append(sum(m[i][n - 1 - i] for i in range(n)))
    return len(set(somme)) == 1
''', ts(([[2, 7, 6], [9, 5, 1], [4, 3, 8]],), (M1,)), ts((M3,), ([[1, 1], [1, 1]],), ([[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]],), ([[2, 7, 6], [9, 5, 1], [4, 8, 3]],)))
C("c06-mat-latino", "Quadrato latino", CH, "medio", "<p>Una matrice <code>n × n</code> è un quadrato latino se ogni riga e ogni colonna contiene tutti i numeri da 1 a <code>n</code>. Scrivi <code>latino(m)</code>.</p>", '''
def latino(m):
    n = len(m)
    giusti = set(range(1, n + 1))
    return all(set(r) == giusti for r in m) and all(set(c) == giusti for c in zip(*m))
''', ts(([[1, 2], [2, 1]],), (M1,)), ts(([[1]],), ([[1, 2, 3], [2, 3, 1], [3, 1, 2]],), ([[1, 2, 3], [2, 3, 1], [3, 2, 1]],)))
C("c06-mat-sella", "Punti di sella", CH, "difficile", "<p>Un elemento è un <b>punto di sella</b> se è il minimo della sua riga e il massimo della sua colonna. Scrivi <code>selle(m)</code> che restituisce la lista delle posizioni <code>(i, j)</code> dei punti di sella, per righe.</p>", '''
def selle(m):
    return [(i, j) for i, r in enumerate(m) for j, x in enumerate(r)
            if x == min(r) and x == max(row[j] for row in m)]
''', ts(([[3, 8, 7], [9, 11, 10], [4, 2, 5]],), (M1,)), ts((M3,), ([[1, 1], [1, 1]],), (M2,)))
C("c06-mat-da-lista", "Da lista a matrice", CH, "facile", "<p>Scrivi <code>a_matrice(lista, colonne)</code> che divide la lista in righe da <code>colonne</code> elementi (la lunghezza è un multiplo di <code>colonne</code>).</p>", '''
def a_matrice(lista, colonne):
    return [lista[i:i + colonne] for i in range(0, len(lista), colonne)]
''', ts(([1, 2, 3, 4, 5, 6], 3), ([1, 2, 3, 4, 5, 6], 2)), ts(([], 4), ([9], 1)))
C("c06-mat-sudoku-riga", "Riga di sudoku", CH, "facile", "<p>Scrivi <code>riga_valida(r)</code> che restituisce <code>True</code> se la lista di 9 interi contiene ogni numero da 1 a 9 esattamente una volta.</p>", '''
def riga_valida(r):
    return sorted(r) == list(range(1, 10))
''', ts(([5, 3, 4, 6, 7, 8, 9, 1, 2],), ([1, 1, 2, 3, 4, 5, 6, 7, 8],)), ts(([9, 8, 7, 6, 5, 4, 3, 2, 1],), ([0, 1, 2, 3, 4, 5, 6, 7, 8],)))
C("c06-mat-sparsa", "Matrice sparsa", CH, "medio", "<p>Scrivi <code>sparsa(m)</code> che restituisce un dizionario <code>{(i, j): valore}</code> con i soli elementi <b>diversi da zero</b>.</p>", '''
def sparsa(m):
    return {(i, j): x for i, r in enumerate(m) for j, x in enumerate(r) if x != 0}
''', ts(([[0, 2], [3, 0]],), ([[0]],)), ts((M1,), (M2,)))
C("c06-mat-righe-uguali", "Righe ripetute", CH, "medio", "<p>Scrivi <code>righe_ripetute(m)</code> che restituisce la lista degli indici delle righe che sono uguali a una riga <b>precedente</b>.</p>", '''
def righe_ripetute(m):
    return [i for i in range(len(m)) if m[i] in m[:i]]
''', ts(([[1, 2], [3, 4], [1, 2], [1, 2]],), (M1,)), ts(([],), ([[0], [0], [1], [0]],)))
C("c06-mat-ndim", "Cella di una tabella 3D", CH, "medio", "<p>Scrivi <code>cubo(n, v)</code> che restituisce una lista tridimensionale <code>n × n × n</code> in cui l'elemento <code>[i][j][k]</code> vale <code>i + j + k</code> se questa somma è minore di <code>v</code>, altrimenti 0.</p>", '''
def cubo(n, v):
    return [[[i + j + k if i + j + k < v else 0 for k in range(n)] for j in range(n)] for i in range(n)]
''', ts((2, 2), (1, 5)), ts((3, 4), (0, 1)))

# Capitolo 11 — Ricorsione (le soluzioni devono essere ricorsive)
from build import C, T, ts

CH = 11
REQ = "<p class='req'>⚠️ La soluzione deve essere <b>ricorsiva</b>: la funzione deve chiamare sé stessa.</p>"


def R(id, title, diff, text, ref, tests, hidden=()):
    C("c11-" + id, title, CH, diff, text + REQ, ref, tests, hidden, req=["recursion"])


R("fattoriale", "Fattoriale ricorsivo", "facile", "<p>Scrivi <code>fatt(n)</code> che calcola n! ricorsivamente (0! = 1).</p>", '''
def fatt(n):
    return 1 if n == 0 else n * fatt(n - 1)
''', ts(0, 5, 1), ts(10, 20))

R("fibonacci", "Fibonacci ricorsivo", "facile", "<p>Scrivi <code>fib(n)</code> con <code>fib(1) = fib(2) = 1</code> e <code>fib(n) = fib(n-1) + fib(n-2)</code>.</p>", '''
def fib(n):
    if n < 3:
        return 1
    return fib(n - 1) + fib(n - 2)
''', ts(1, 2, 10), ts(20, 3))

R("somma-cifre", "Somma delle cifre", "facile", "<p>Scrivi <code>somma_cifre(n)</code> ricorsiva per <code>n ≥ 0</code>: la somma delle cifre di <code>n</code> è l'ultima cifra più la somma delle cifre di <code>n // 10</code>.</p>", '''
def somma_cifre(n):
    return 0 if n == 0 else n % 10 + somma_cifre(n // 10)
''', ts(1234, 0, 9), ts(99999, 1000001))

R("potenza", "Potenza veloce", "medio", "<p>Scrivi <code>potenza(b, e)</code> per <code>e ≥ 0</code> con l'elevamento a potenza veloce: se <code>e</code> è pari, b<sup>e</sup> = (b<sup>e/2</sup>)²; se è dispari, b · b<sup>e-1</sup>.</p>", '''
def potenza(b, e):
    if e == 0:
        return 1
    if e % 2 == 0:
        h = potenza(b, e // 2)
        return h * h
    return b * potenza(b, e - 1)
''', ts((2, 10), (3, 0), (5, 3)), ts((2, 100), (-1, 7), (7, 1)))

R("palindromo", "Palindromo ricorsivo", "facile", "<p>Scrivi <code>palindromo(s)</code> ricorsiva: una stringa è palindroma se è lunga al più 1, oppure se il primo e l'ultimo carattere sono uguali e la parte in mezzo è palindroma.</p>", '''
def palindromo(s):
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and palindromo(s[1:-1])
''', ts("radar", "ciao", ""), ts("abba", "abca", "x"))

R("inverti", "Stringa al contrario", "facile", "<p>Scrivi <code>inverti(s)</code> che restituisce la stringa al contrario, ricorsivamente (senza slicing <code>[::-1]</code>).</p>", '''
def inverti(s):
    return s if len(s) <= 1 else inverti(s[1:]) + s[0]
''', ts("ciao", "", "a"), ts("Python!",))

R("conta", "Conta le occorrenze", "facile", "<p>Scrivi <code>conta(lista, x)</code> che conta ricorsivamente quante volte <code>x</code> compare nella lista.</p>", '''
def conta(lista, x):
    if not lista:
        return 0
    return (lista[0] == x) + conta(lista[1:], x)
''', ts(([1, 2, 1, 3, 1], 1), ([], 5), (["a"], "b")), ts(([0, 0, 0], 0),))

R("massimo", "Massimo ricorsivo", "facile", "<p>Scrivi <code>massimo(lista)</code> che restituisce il massimo di una lista non vuota, ricorsivamente: il massimo tra il primo elemento e il massimo del resto.</p>", '''
def massimo(lista):
    if len(lista) == 1:
        return lista[0]
    m = massimo(lista[1:])
    return lista[0] if lista[0] > m else m
''', ts(([3, 9, 2],), ([5],), ([-1, -5],)), ts(([1, 2, 3, 4, 5],),))

R("somma-lista", "Somma ricorsiva", "facile", "<p>Scrivi <code>somma(lista)</code> che somma gli elementi ricorsivamente.</p>", '''
def somma(lista):
    return 0 if not lista else lista[0] + somma(lista[1:])
''', ts(([1, 2, 3],), ([],), ([-5],)), ts(([10] * 50,),))

R("mcd", "MCD ricorsivo", "facile", "<p>Scrivi <code>mcd(a, b)</code> ricorsiva con l'algoritmo di Euclide: <code>mcd(a, 0) = a</code>, altrimenti <code>mcd(b, a % b)</code>.</p>", '''
def mcd(a, b):
    return a if b == 0 else mcd(b, a % b)
''', ts((12, 18), (7, 0), (17, 5)), ts((1071, 462), (100, 100)))

R("binario", "In binario", "facile", "<p>Scrivi <code>binario(n)</code> che restituisce la stringa binaria di <code>n ≥ 0</code> ricorsivamente: il binario di <code>n // 2</code> seguito dall'ultima cifra <code>n % 2</code> (<code>'0'</code> per <code>n = 0</code>).</p>", '''
def binario(n):
    if n < 2:
        return str(n)
    return binario(n // 2) + str(n % 2)
''', ts(5, 0, 1), ts(255, 1024))

R("triangolo", "Area del triangolo", "facile", "<p>Un triangolo di quadratini ha 1 quadratino in cima, 2 nella riga sotto, …, <code>n</code> nella base. Scrivi <code>area(n)</code> ricorsiva: l'area è <code>n</code> più l'area del triangolo alto <code>n-1</code>.</p>", '''
def area(n):
    return 0 if n <= 0 else n + area(n - 1)
''', ts(1, 4, 0), ts(10, 100))

R("appiattisci", "Appiattisci tutto", "medio", "<p>Scrivi <code>appiattisci(x)</code> che riceve una lista con liste annidate a qualunque profondità e restituisce la lista piatta degli elementi non-lista.</p>", '''
def appiattisci(x):
    out = []
    for e in x:
        if isinstance(e, list):
            out += appiattisci(e)
        else:
            out.append(e)
    return out
''', ts(([1, [2, [3, [4]]], 5],), ([],), ([[[]]],)), ts((["a", ["b"], [["c", ["d"]]]],),))

R("profondita", "Quanto è annidata", "medio", "<p>Scrivi <code>profondita(x)</code>: una lista senza sottoliste ha profondità 1, una lista che contiene liste ha profondità 1 + la profondità massima delle sottoliste. Un elemento che non è una lista ha profondità 0.</p>", '''
def profondita(x):
    if not isinstance(x, list):
        return 0
    return 1 + max((profondita(e) for e in x), default=0)
''', ts(([1, 2],), ([1, [2, [3]]],), ([],)), ts((5,), ([[], [[]]],)))

R("permutazioni", "Permutazioni", "difficile", "<p>Scrivi <code>permutazioni(s)</code> che restituisce la lista di tutte le permutazioni della stringa (caratteri distinti) in ordine: per ogni carattere <code>s[i]</code>, in ordine, le permutazioni che iniziano con lui (seguite ricorsivamente da quelle del resto).</p>", '''
def permutazioni(s):
    if len(s) <= 1:
        return [s]
    out = []
    for i, c in enumerate(s):
        for p in permutazioni(s[:i] + s[i + 1:]):
            out.append(c + p)
    return out
''', ts("abc", "a", ""), ts("abcd",))

R("sottoinsiemi", "Sottoinsiemi", "difficile", "<p>Scrivi <code>sottoinsiemi(l)</code> che restituisce tutti i sottoinsiemi (come liste) della lista: prima quelli <b>senza</b> il primo elemento (calcolati ricorsivamente sul resto) e poi gli stessi con il primo elemento davanti. <code>[1, 2]</code> → <code>[[], [2], [1], [1, 2]]</code>.</p>", '''
def sottoinsiemi(l):
    if not l:
        return [[]]
    resto = sottoinsiemi(l[1:])
    return resto + [[l[0]] + s for s in resto]
''', ts(([1, 2],), ([],), (["x"],)), ts(([1, 2, 3],),))

R("combinazioni", "Combinazioni", "difficile", "<p>Scrivi <code>combinazioni(l, k)</code> che restituisce tutte le sottoliste di <code>k</code> elementi della lista, mantenendo l'ordine originale: prima quelle che contengono il primo elemento, poi quelle che non lo contengono.</p>", '''
def combinazioni(l, k):
    if k == 0:
        return [[]]
    if len(l) < k:
        return []
    return [[l[0]] + c for c in combinazioni(l[1:], k - 1)] + combinazioni(l[1:], k)
''', ts(([1, 2, 3, 4], 2), ([1, 2], 3), ([1, 2, 3], 0)), ts((["a", "b", "c", "d", "e"], 3),))

R("binomiale", "Coefficiente binomiale", "medio", "<p>Scrivi <code>binom(n, k)</code> ricorsiva con la regola di Pascal: <code>binom(n, 0) = binom(n, n) = 1</code>, altrimenti <code>binom(n-1, k-1) + binom(n-1, k)</code>.</p>", '''
def binom(n, k):
    if k == 0 or k == n:
        return 1
    return binom(n - 1, k - 1) + binom(n - 1, k)
''', ts((5, 2), (4, 0), (6, 6)), ts((10, 3), (12, 6)))

R("hanoi", "Torre di Hanoi", "medio", "<p>Scrivi <code>hanoi(n, da, a, via)</code> che restituisce la lista delle mosse <code>(da, a)</code> per spostare <code>n</code> dischi dal piolo <code>da</code> al piolo <code>a</code> usando <code>via</code>: sposta <code>n-1</code> dischi su <code>via</code>, il disco grande su <code>a</code>, poi gli <code>n-1</code> su <code>a</code>.</p>", '''
def hanoi(n, da, a, via):
    if n == 0:
        return []
    return hanoi(n - 1, da, via, a) + [(da, a)] + hanoi(n - 1, via, a, da)
''', ts((1, "A", "C", "B"), (2, "A", "C", "B"), (0, "A", "C", "B")), ts((3, 1, 3, 2), (5, "x", "y", "z")))

R("parentesi", "Parentesi bilanciate", "difficile", "<p>Scrivi <code>bilanciate(n)</code> che restituisce tutte le stringhe di <code>n</code> coppie di parentesi tonde bilanciate, in ordine lessicografico. Suggerimento: una funzione ricorsiva che aggiunge <code>'('</code> se ne restano da aprire e <code>')'</code> se ce ne sono di aperte.</p>", '''
def bilanciate(n, aperte=0, chiuse=0, s=''):
    if chiuse == n:
        return [s]
    out = []
    if aperte < n:
        out += bilanciate(n, aperte + 1, chiuse, s + '(')
    if chiuse < aperte:
        out += bilanciate(n, aperte, chiuse + 1, s + ')')
    return out
''', ts(1, 2, 3), ts(0, 4))

R("ricerca-binaria", "Ricerca binaria ricorsiva", "medio", "<p>Scrivi <code>cerca(lista, x, lo=0, hi=None)</code> che cerca <code>x</code> nella lista ordinata con la ricerca binaria <b>ricorsiva</b> e restituisce un indice in cui si trova, oppure <code>-1</code>.</p>", '''
def cerca(lista, x, lo=0, hi=None):
    if hi is None:
        hi = len(lista) - 1
    if lo > hi:
        return -1
    m = (lo + hi) // 2
    if lista[m] == x:
        return m
    if lista[m] < x:
        return cerca(lista, x, m + 1, hi)
    return cerca(lista, x, lo, m - 1)
''', ts(([1, 3, 5, 7, 9], 7), ([1, 3, 5], 4), ([], 1)), ts((list(range(0, 100, 3)), 99), (list(range(0, 100, 3)), 98), ([5], 5)))

R("collatz", "Passi di Collatz", "facile", "<p>Scrivi <code>collatz(n)</code> ricorsiva che restituisce il numero di passi per arrivare a 1 (se pari dividi per 2, se dispari 3n+1).</p>", '''
def collatz(n):
    if n == 1:
        return 0
    return 1 + collatz(n // 2 if n % 2 == 0 else 3 * n + 1)
''', ts(1, 6, 7), ts(27, 97))

R("scala", "Modi di salire", "medio", "<p>Puoi salire una scala di 1, 2 o 3 gradini alla volta. Scrivi <code>modi(n)</code> ricorsiva che conta in quanti modi si sale una scala di <code>n</code> gradini (<code>modi(0) = 1</code>, numeri negativi: 0).</p>", '''
def modi(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return modi(n - 1) + modi(n - 2) + modi(n - 3)
''', ts(1, 3, 0), ts(4, 10))

R("ackermann", "Funzione di Ackermann", "difficile", "<p>Scrivi <code>ack(m, n)</code>: <code>ack(0, n) = n + 1</code>; <code>ack(m, 0) = ack(m-1, 1)</code>; altrimenti <code>ack(m-1, ack(m, n-1))</code>. (Cresce in fretta: i test usano numeri piccoli.)</p>", '''
def ack(m, n):
    if m == 0:
        return n + 1
    if n == 0:
        return ack(m - 1, 1)
    return ack(m - 1, ack(m, n - 1))
''', ts((0, 0), (1, 2), (2, 2)), ts((2, 3), (3, 2)))

R("partizioni", "Partizioni di un intero", "difficile", "<p>Scrivi <code>partizioni(n, k=None)</code> che conta in quanti modi <code>n</code> si scrive come somma di interi positivi non crescenti, ciascuno al massimo <code>k</code> (se <code>k</code> è <code>None</code>, al massimo <code>n</code>). <code>partizioni(4)</code> = 5 (4, 3+1, 2+2, 2+1+1, 1+1+1+1).</p>", '''
def partizioni(n, k=None):
    if k is None:
        k = n
    if n == 0:
        return 1
    if n < 0 or k == 0:
        return 0
    return partizioni(n - k, k) + partizioni(n, k - 1)
''', ts(4, 1, 5), ts(10, 15, 0))

R("riempi", "Riempi l'area", "difficile", "<p><code>griglia</code> è una lista di liste di caratteri. Scrivi <code>riempi(griglia, r, c, nuovo)</code> che, partendo dalla cella <code>(r, c)</code>, colora con <code>nuovo</code> tutte le celle collegate in orizzontale/verticale che hanno lo stesso carattere della cella di partenza (flood fill), <b>modificando</b> la griglia, e restituisce quante celle ha colorato.</p>", '''
def riempi(griglia, r, c, nuovo, vecchio=None):
    if vecchio is None:
        vecchio = griglia[r][c]
        if vecchio == nuovo:
            return 0
    if not (0 <= r < len(griglia) and 0 <= c < len(griglia[0])) or griglia[r][c] != vecchio:
        return 0
    griglia[r][c] = nuovo
    return 1 + sum(riempi(griglia, r + a, c + b, nuovo, vecchio) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
''', [T(setup="g = [list('..#'), list('.##'), list('#..')]\nn = riempi(g, 0, 0, 'o')", code="(n, [''.join(r) for r in g])"),
      T(setup="g = [list('ab'), list('ba')]\nn = riempi(g, 0, 0, 'z')", code="(n, [''.join(r) for r in g])"),
      T(setup="g = [list('aa')]\nn = riempi(g, 0, 1, 'a')", code="(n, g)")],
  [T(setup="g = [list('....'), list('.##.'), list('....')]\nn = riempi(g, 1, 1, '*')", code="(n, [''.join(r) for r in g])")])

R("somma-annidata", "Somma annidata", "medio", "<p>Scrivi <code>somma_tutto(x)</code> che somma tutti i numeri contenuti in una struttura fatta di liste e tuple annidate a qualunque profondità.</p>", '''
def somma_tutto(x):
    if isinstance(x, (list, tuple)):
        return sum(somma_tutto(e) for e in x)
    return x
''', ts(([1, (2, [3, 4]), 5],), ([],), (7,)), ts(([[[[1]]], (2.5,)],),))

R("cammini-griglia", "Cammini in una griglia", "medio", "<p>In una griglia di <code>r × c</code> celle ti muovi solo verso destra o verso il basso. Scrivi <code>cammini(r, c)</code> ricorsiva che conta i percorsi dalla cella in alto a sinistra a quella in basso a destra (una griglia 1×n o n×1 ha un solo percorso).</p>", '''
def cammini(r, c):
    if r == 1 or c == 1:
        return 1
    return cammini(r - 1, c) + cammini(r, c - 1)
''', ts((2, 2), (3, 3), (1, 5)), ts((3, 7), (6, 6)))

R("mutua", "Pari e dispari a vicenda", "medio", "<p>Scrivi due funzioni <b>mutuamente ricorsive</b> <code>pari(n)</code> e <code>dispari(n)</code> per <code>n ≥ 0</code>: <code>pari(0)</code> è <code>True</code>, <code>dispari(0)</code> è <code>False</code>, e <code>pari(n) = dispari(n-1)</code>, <code>dispari(n) = pari(n-1)</code>.</p>", '''
def dispari(n):
    return False if n == 0 else pari(n - 1)

def pari(n):
    return True if n == 0 else dispari(n - 1)
''', ts(0, 7, 10), ts(1, 100))

R("cifre-lista", "Cifre in una lista", "facile", "<p>Scrivi <code>cifre(n)</code> ricorsiva che restituisce la lista delle cifre di <code>n ≥ 0</code> nell'ordine in cui si leggono (<code>1203</code> → <code>[1, 2, 0, 3]</code>).</p>", '''
def cifre(n):
    if n < 10:
        return [n]
    return cifre(n // 10) + [n % 10]
''', ts(1203, 0, 7), ts(9876543210,))

R("conta-vocali-ric", "Vocali ricorsive", "facile", "<p>Scrivi <code>vocali(s)</code> che conta ricorsivamente le vocali minuscole <code>aeiou</code> di <code>s</code>.</p>", '''
def vocali(s):
    if not s:
        return 0
    return (s[0] in 'aeiou') + vocali(s[1:])
''', ts("programmazione", "", "xyz"), ts("aeiouAEIOU",))

R("piramide-stringhe", "Righe a scendere", "facile", "<p>Scrivi <code>scendi(n)</code> ricorsiva che restituisce una lista di stringhe: <code>n</code> asterischi, poi <code>n-1</code>, …, fino a 1 (lista vuota per <code>n = 0</code>).</p>", '''
def scendi(n):
    return [] if n == 0 else ['*' * n] + scendi(n - 1)
''', ts(3, 0, 1), ts(5,))

R("zaino", "Lo zaino", "difficile", "<p>Hai oggetti con <code>pesi</code> e <code>valori</code> (stesse lunghezze) e uno zaino di capacità <code>cap</code>. Scrivi <code>zaino(pesi, valori, cap)</code> ricorsiva che restituisce il valore massimo che puoi trasportare: per il primo oggetto prova a prenderlo (se ci sta) o a lasciarlo, e scegli il meglio.</p>", '''
def zaino(pesi, valori, cap):
    if not pesi:
        return 0
    senza = zaino(pesi[1:], valori[1:], cap)
    if pesi[0] > cap:
        return senza
    return max(senza, valori[0] + zaino(pesi[1:], valori[1:], cap - pesi[0]))
''', ts(([1, 3, 4], [15, 20, 30], 4), ([5], [10], 4), ([], [], 10)), ts(([2, 3, 4, 5], [3, 4, 5, 6], 5), ([1, 1, 1], [1, 2, 3], 2)))

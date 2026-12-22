# Capitolo 12 — Ordinamento e ricerca
from build import C, T, ts, rng

CH = 12
r = rng("c12")
L1 = [r.randint(-50, 50) for _ in range(12)]
L2 = [r.randint(0, 9) for _ in range(30)]
L3 = [r.randint(-1000, 1000) for _ in range(300)]
NO = "<p class='req'>Non usare <code>sort</code> né <code>sorted</code>: l'algoritmo lo scrivi tu.</p>"


def S(id, title, diff, text, ref):
    C("c12-" + id, title, CH, diff, text + NO, ref,
      [T(setup=f"l = {L1!r}\n{_fn(ref)}(l)", code="l"), T(setup=f"l = []\n{_fn(ref)}(l)", code="l"), T(setup=f"l = [3, 1, 2]\n{_fn(ref)}(l)", code="l")],
      [T(setup=f"l = {L2!r}\n{_fn(ref)}(l)", code="l"), T(setup=f"l = {L3!r}\n{_fn(ref)}(l)", code="l"), T(setup=f"l = [5]\n{_fn(ref)}(l)", code="l"),
       T(setup=f"l = list(range(20, 0, -1))\n{_fn(ref)}(l)", code="l")])


def _fn(ref):
    return ref.split("def ")[1].split("(")[0]


S("selezione", "Ordinamento per selezione", "medio", "<p>Scrivi <code>selection_sort(l)</code> che ordina la lista <b>sul posto</b> in modo crescente: per ogni posizione <code>i</code>, trova il minimo tra <code>l[i:]</code> e scambialo con <code>l[i]</code>.</p>", '''
def selection_sort(l):
    for i in range(len(l)):
        m = i
        for j in range(i + 1, len(l)):
            if l[j] < l[m]:
                m = j
        l[i], l[m] = l[m], l[i]
''')

S("inserimento", "Ordinamento per inserimento", "medio", "<p>Scrivi <code>insertion_sort(l)</code> che ordina la lista sul posto: per ogni elemento, fallo scorrere a sinistra finché l'elemento precedente è più grande.</p>", '''
def insertion_sort(l):
    for i in range(1, len(l)):
        x = l[i]
        j = i - 1
        while j >= 0 and l[j] > x:
            l[j + 1] = l[j]
            j -= 1
        l[j + 1] = x
''')

S("bolle", "Bubble sort", "facile", "<p>Scrivi <code>bubble_sort(l)</code> che ordina sul posto scorrendo ripetutamente la lista e scambiando le coppie vicine fuori ordine, finché in un passaggio non avviene nessuno scambio.</p>", '''
def bubble_sort(l):
    scambiato = True
    while scambiato:
        scambiato = False
        for i in range(len(l) - 1):
            if l[i] > l[i + 1]:
                l[i], l[i + 1] = l[i + 1], l[i]
                scambiato = True
''')

S("merge", "Merge sort", "difficile", "<p>Scrivi <code>merge_sort(l)</code> che ordina la lista <b>sul posto</b> con il merge sort: dividi in due metà, ordinale ricorsivamente, poi fondile (puoi usare liste di appoggio, ma alla fine il contenuto di <code>l</code> deve essere ordinato).</p>", '''
def merge_sort(l):
    if len(l) < 2:
        return
    a, b = l[:len(l) // 2], l[len(l) // 2:]
    merge_sort(a)
    merge_sort(b)
    i = j = 0
    for k in range(len(l)):
        if j >= len(b) or (i < len(a) and a[i] <= b[j]):
            l[k] = a[i]
            i += 1
        else:
            l[k] = b[j]
            j += 1
''')

S("quick", "Quicksort", "difficile", "<p>Scrivi <code>quick_sort(l)</code> che ordina sul posto: scegli come pivot l'ultimo elemento, partiziona (minori a sinistra, maggiori a destra) e ordina ricorsivamente le due parti. Puoi usare parametri aggiuntivi con valore di default.</p>", '''
def quick_sort(l, lo=0, hi=None):
    if hi is None:
        hi = len(l) - 1
    if lo >= hi:
        return
    p = l[hi]
    i = lo
    for j in range(lo, hi):
        if l[j] < p:
            l[i], l[j] = l[j], l[i]
            i += 1
    l[i], l[hi] = l[hi], l[i]
    quick_sort(l, lo, i - 1)
    quick_sort(l, i + 1, hi)
''')

S("conteggio", "Counting sort", "medio", "<p>Scrivi <code>counting_sort(l)</code> per liste di interi: conta quante volte compare ogni valore tra il minimo e il massimo e riscrivi la lista sul posto in ordine.</p>", '''
def counting_sort(l):
    if not l:
        return
    lo = min(l)
    conta = [0] * (max(l) - lo + 1)
    for x in l:
        conta[x - lo] += 1
    k = 0
    for v, n in enumerate(conta):
        for _ in range(n):
            l[k] = v + lo
            k += 1
''')

S("decrescente", "Selezione al contrario", "facile", "<p>Scrivi <code>ordina_decrescente(l)</code> che ordina la lista sul posto in modo <b>decrescente</b> con l'ordinamento per selezione (cerca il massimo invece del minimo).</p>", '''
def ordina_decrescente(l):
    for i in range(len(l)):
        m = i
        for j in range(i + 1, len(l)):
            if l[j] > l[m]:
                m = j
        l[i], l[m] = l[m], l[i]
''')


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c12-" + id, title, CH, diff, text, ref, tests, hidden)


ORD = sorted(set(L3))
E("lineare", "Ricerca lineare", "facile", "<p>Scrivi <code>ricerca(lista, x)</code> che restituisce l'indice della prima occorrenza di <code>x</code>, oppure <code>-1</code>, scorrendo la lista (senza <code>index</code>).</p>", '''
def ricerca(lista, x):
    for i in range(len(lista)):
        if lista[i] == x:
            return i
    return -1
''', ts(([4, 2, 7, 2], 2), ([1, 2], 3), ([], 0)), ts((L3, L3[-1]), (L3, 5000)))

E("binaria", "Ricerca binaria", "medio", "<p>Scrivi <code>binaria(lista, x)</code> che cerca <code>x</code> nella lista <b>ordinata</b> e restituisce il suo indice (gli elementi sono distinti) oppure <code>-1</code>, con la ricerca binaria iterativa (<code>while lo &lt;= hi</code>).</p>", '''
def binaria(lista, x):
    lo, hi = 0, len(lista) - 1
    while lo <= hi:
        m = (lo + hi) // 2
        if lista[m] == x:
            return m
        if lista[m] < x:
            lo = m + 1
        else:
            hi = m - 1
    return -1
''', ts(([1, 3, 5, 7, 9, 11], 9), ([1, 3, 5], 2), ([], 4)), ts((ORD, ORD[0]), (ORD, ORD[-1]), (ORD, ORD[len(ORD) // 3]), (ORD, 1001)))

E("binaria-passi", "Quanti confronti?", "medio", "<p>Scrivi <code>passi(lista, x)</code> che esegue la ricerca binaria su una lista ordinata e restituisce <b>quante volte</b> esamina un elemento (<code>lista[m]</code>) prima di trovarlo o di arrendersi.</p>", '''
def passi(lista, x):
    lo, hi, n = 0, len(lista) - 1, 0
    while lo <= hi:
        m = (lo + hi) // 2
        n += 1
        if lista[m] == x:
            return n
        if lista[m] < x:
            lo = m + 1
        else:
            hi = m - 1
    return n
''', ts((list(range(1, 16)), 8), (list(range(1, 16)), 1), ([], 3)), ts((list(range(1024)), 1023), (list(range(1024)), -1)))

E("primo-maggiore", "Il primo non minore", "medio", "<p>Scrivi <code>primo_ge(lista, x)</code> che, in una lista ordinata (anche con ripetizioni), restituisce l'indice del primo elemento <b>maggiore o uguale</b> a <code>x</code> (<code>len(lista)</code> se non c'è), con una ricerca binaria.</p>", '''
def primo_ge(lista, x):
    lo, hi = 0, len(lista)
    while lo < hi:
        m = (lo + hi) // 2
        if lista[m] < x:
            lo = m + 1
        else:
            hi = m
    return lo
''', ts(([1, 2, 2, 2, 5], 2), ([1, 2, 3], 10), ([], 1)), ts(([1, 1, 1], 0), ([1, 3, 5, 7], 4), (ORD, 0)))

E("occorrenze-ordinata", "Quante volte in una lista ordinata", "difficile", "<p>Scrivi <code>occorrenze(lista, x)</code> che conta quante volte <code>x</code> compare in una lista ordinata usando <b>due</b> ricerche binarie (primo indice ≥ x e primo indice &gt; x).</p>", '''
def occorrenze(lista, x):
    def primo(cond):
        lo, hi = 0, len(lista)
        while lo < hi:
            m = (lo + hi) // 2
            if cond(lista[m]):
                hi = m
            else:
                lo = m + 1
        return lo
    return primo(lambda v: v > x) - primo(lambda v: v >= x)
''', ts(([1, 2, 2, 2, 5], 2), ([1, 3], 2), ([], 0)), ts((sorted(L2), 4), (sorted(L2), 10)))

E("k-piu-grandi", "I k più grandi", "facile", "<p>Scrivi <code>top_k(lista, k)</code> che restituisce i <code>k</code> valori più grandi in ordine decrescente (puoi usare <code>sorted</code>).</p>", '''
def top_k(lista, k):
    return sorted(lista, reverse=True)[:k]
''', ts(([5, 1, 9, 3, 7], 2), ([1], 3), ([], 0)), ts((L1, 4),))

E("rango", "Il rango di ogni elemento", "medio", "<p>Scrivi <code>ranghi(lista)</code> che restituisce, per ogni elemento, la sua posizione (da 0) nella lista ordinata in modo crescente; per valori uguali, il rango della prima occorrenza ordinata. <code>[30, 10, 20]</code> → <code>[2, 0, 1]</code>.</p>", '''
def ranghi(lista):
    s = sorted(lista)
    return [s.index(x) for x in lista]
''', ts(([30, 10, 20],), ([],), ([5, 5, 1],)), ts((L1,),))

E("inversioni", "Coppie fuori ordine", "medio", "<p>Scrivi <code>inversioni(lista)</code> che conta le coppie di indici <code>i &lt; j</code> con <code>lista[i] &gt; lista[j]</code>.</p>", '''
def inversioni(lista):
    n = 0
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] > lista[j]:
                n += 1
    return n
''', ts(([2, 4, 1, 3, 5],), ([1, 2, 3],), ([],)), ts(([5, 4, 3, 2, 1],), (L1,)))

E("ordina-stabile", "Ordina per chiave a mano", "difficile", "<p>Scrivi <code>ordina_per(lista, chiave)</code> che restituisce una <b>nuova</b> lista ordinata in base a <code>chiave(x)</code> con l'ordinamento per inserimento, mantenendo l'ordine originale degli elementi con chiave uguale (stabile). Niente <code>sort</code>/<code>sorted</code>.</p>", '''
def ordina_per(lista, chiave):
    out = []
    for x in lista:
        i = len(out)
        while i > 0 and chiave(out[i - 1]) > chiave(x):
            i -= 1
        out.insert(i, x)
    return out
''', [T(code="ordina_per(['ccc', 'a', 'bb', 'd'], len)"), T(code="ordina_per([], abs)"), T(code="ordina_per([3, -1, 2, -3], abs)")],
  [T(code="ordina_per([('b', 2), ('a', 2), ('c', 1)], lambda t: t[1])")])

E("unione-ordinata", "Unione senza doppioni", "medio", "<p>Scrivi <code>unione(a, b)</code>: <code>a</code> e <code>b</code> sono ordinate e senza ripetizioni. Restituisci la loro unione ordinata senza ripetizioni, scorrendo le due liste con due indici (non usare <code>set</code> né <code>sorted</code>).</p>", '''
def unione(a, b):
    i = j = 0
    out = []
    while i < len(a) or j < len(b):
        if j >= len(b) or (i < len(a) and a[i] < b[j]):
            out.append(a[i])
            i += 1
        elif i >= len(a) or b[j] < a[i]:
            out.append(b[j])
            j += 1
        else:
            out.append(a[i])
            i += 1
            j += 1
    return out
''', ts(([1, 3, 5], [2, 3, 6]), ([], [1]), ([1, 2], [1, 2])), ts(([0, 10, 20], [5, 15, 25, 35]),))

E("mediana-ordinamento", "Elemento k-esimo", "facile", "<p>Scrivi <code>kesimo(lista, k)</code> che restituisce il <code>k</code>-esimo elemento più piccolo (k da 1) della lista, senza modificarla.</p>", '''
def kesimo(lista, k):
    return sorted(lista)[k - 1]
''', ts(([7, 2, 9, 4], 1), ([7, 2, 9, 4], 3), ([5], 1)), ts((L1, 6), (L2, 30)))

E("anagrammi-ordinamento", "Anagrammi con l'ordinamento", "facile", "<p>Scrivi <code>anagramma(a, b)</code> che restituisce <code>True</code> se le due stringhe hanno gli stessi caratteri con le stesse molteplicità, confrontandole dopo averle ordinate.</p>", '''
def anagramma(a, b):
    return sorted(a) == sorted(b)
''', ts(("roma", "amor"), ("aab", "abb"), ("", "")), ts(("listen", "silent"), ("a", "A")))

E("chiave-multipla", "Ordina gli studenti", "medio", "<p><code>studenti</code> è una lista di tuple <code>(cognome, nome, voto)</code>. Scrivi <code>ordina(studenti)</code> che restituisce una nuova lista ordinata per voto decrescente, poi cognome, poi nome.</p>", '''
def ordina(studenti):
    return sorted(studenti, key=lambda s: (-s[2], s[0], s[1]))
''', ts(([("Rossi", "Ada", 28), ("Bianchi", "Bob", 30), ("Rossi", "Al", 28)],), ([],)), ts(([("Z", "z", 18), ("A", "a", 18)],),))

E("complessita", "Due cicli o un insieme?", "difficile", "<p>Scrivi <code>coppia_somma(lista, k)</code> che restituisce <code>True</code> se esistono due elementi in posizioni diverse con somma <code>k</code>. I test nascosti hanno liste di 20 000 elementi: una soluzione O(n²) è troppo lenta, usa un insieme dei valori già visti (O(n)).</p>", '''
def coppia_somma(lista, k):
    visti = set()
    for x in lista:
        if k - x in visti:
            return True
        visti.add(x)
    return False
''', ts(([1, 4, 6, 9], 10), ([5], 10), ([5, 5], 10)), ts((list(range(0, 40000, 2)), 79994), (list(range(0, 40000, 2)), 3), (list(range(20000)), 39997)))

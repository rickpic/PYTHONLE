# PYTHONLE — trova, per ogni esercizio Python, le cose che il video di Bro Code NON spiega
# e scrive novita.js: i mini-appunti (temi) e quali servono a ogni esercizio.
# Uso:  python3 tools/novita.py      (da rifare se cambiano gli esercizi)
import ast, json, os, re

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# chiave: (titolo, spiegazione HTML). L'ordine è quello in cui compaiono nella consegna.
TEMI = {
    "split": ("split(): dividere una stringa in pezzi", """<p><code>s.split()</code> divide la stringa negli spazi e restituisce una <b>lista</b> di parole; <code>s.split(",")</code> la divide dove c'è la virgola.</p>
<pre>"ciao a tutti".split()     # ['ciao', 'a', 'tutti']
"3,7,12".split(",")        # ['3', '7', '12']
nums = [int(x) for x in "3 7 12".split()]   # [3, 7, 12]</pre>
<p>L'opposto è <code>" ".join(lista)</code>, che rimette insieme i pezzi.</p>"""),
    "strip": ("strip(): togliere spazi e a capo ai bordi", """<p><code>s.strip()</code> toglie spazi, tab e a capo all'inizio e alla fine; <code>rstrip()</code> solo a destra, <code>lstrip()</code> solo a sinistra. Tra parentesi puoi dire quali caratteri togliere.</p>
<pre>"  ciao \\n".strip()      # 'ciao'
riga.rstrip("\\n")         # toglie l'a capo letto da un file
"...ok!!".strip(".!")     # 'ok'</pre>"""),
    "strmet": ("altri metodi delle stringhe", """<p>Oltre a quelli del video:</p>
<pre>"Ciao".startswith("Ci")   # True: inizia con…
"foto.jpg".endswith(".jpg")  # True: finisce con…
"ABC".isupper()  "abc".islower()   # tutte maiuscole / minuscole?
"a1".isalnum()            # solo lettere e cifre?
"Ciao".swapcase()         # 'cIAO'
"7".zfill(3)              # '007'
"a=b".partition("=")      # ('a', '=', 'b')
"r1\\nr2".splitlines()      # ['r1', 'r2']</pre>"""),
    "sorted": ("sorted() e key=: ordinare a modo tuo", """<p><code>sorted(l)</code> restituisce una <b>nuova</b> lista ordinata (la <code>l.sort()</code> del video invece cambia la lista e restituisce <code>None</code>). <code>reverse=True</code> ordina al contrario.</p>
<p>Con <code>key=</code> dici <b>secondo cosa</b> ordinare: una funzione che riceve un elemento e restituisce il valore da confrontare. Funziona anche con <code>min</code> e <code>max</code>.</p>
<pre>sorted([3, 1, 2])                        # [1, 2, 3]
sorted(parole, key=len)                  # dalla più corta alla più lunga
sorted(studenti, key=lambda s: s[1], reverse=True)   # per voto, dal più alto
max(parole, key=len)                     # la parola più lunga</pre>"""),
    "enumerate": ("enumerate(): l'indice e l'elemento insieme", """<p>Nel <code>for</code> dà a ogni giro la coppia (posizione, elemento), così non serve <code>range(len(l))</code>.</p>
<pre>for i, x in enumerate(["a", "b", "c"]):
    print(i, x)        # 0 a   1 b   2 c
enumerate(l, 1)        # parte a contare da 1</pre>"""),
    "zip": ("zip(): scorrere due liste insieme", """<p><code>zip(a, b)</code> accoppia gli elementi nella stessa posizione e si ferma alla lista più corta.</p>
<pre>nomi = ["Anna", "Bea"]; voti = [8, 9]
for n, v in zip(nomi, voti):
    print(n, v)              # Anna 8   Bea 9
dict(zip(nomi, voti))        # {'Anna': 8, 'Bea': 9}</pre>"""),
    "sum": ("sum(): la somma di una lista", """<pre>sum([3, 4, 5])          # 12
sum(l) / len(l)         # la media</pre>"""),
    "anyall": ("any() e all(): almeno uno / tutti", """<p><code>any(...)</code> è <code>True</code> se <b>almeno un</b> elemento è vero; <code>all(...)</code> se lo sono <b>tutti</b>. Di solito si usano con una comprehension tra parentesi tonde.</p>
<pre>any(x < 0 for x in l)        # c'è almeno un negativo?
all(c.isdigit() for c in s)  # sono tutte cifre?</pre>"""),
    "mapfilter": ("map() e filter()", """<p><code>map(f, l)</code> applica <code>f</code> a ogni elemento; <code>filter(f, l)</code> tiene solo quelli per cui <code>f</code> è vera. Restituiscono un iterabile: con <code>list(...)</code> diventa una lista.</p>
<pre>list(map(int, ["1", "2"]))            # [1, 2]
list(filter(lambda x: x > 0, l))      # solo i positivi
# uguali a: [int(x) for x in ...]   [x for x in l if x > 0]</pre>"""),
    "chrord": ("ord() e chr(): lettere e numeri", """<p>Ogni carattere ha un numero (codice Unicode): <code>ord</code> dà il numero, <code>chr</code> il carattere.</p>
<pre>ord("a")      # 97
chr(98)       # 'b'
chr(ord("a") + 3)   # 'd': spostare una lettera di 3 (cifrario di Cesare)</pre>"""),
    "divmod": ("divmod(): quoziente e resto insieme", """<pre>q, r = divmod(17, 5)     # q = 3, r = 2  (come 17 // 5 e 17 % 5)</pre>"""),
    "isinstance": ("isinstance(): di che tipo è?", """<p><code>isinstance(x, Tipo)</code> è <code>True</code> se <code>x</code> è di quel tipo (o di una sua sottoclasse).</p>
<pre>isinstance(3, int)            # True
isinstance("a", (int, float)) # False: nessuno dei due
isinstance(fido, Animale)     # True anche se fido è un Cane</pre>"""),
    "raise": ("raise: segnalare tu un errore", """<p>Nel video gli errori si <b>catturano</b> con <code>try/except</code>; con <code>raise</code> li <b>generi</b> tu, quando i dati non vanno bene. La funzione si ferma lì.</p>
<pre>def preleva(saldo, x):
    if x > saldo:
        raise ValueError("saldo insufficiente")
    return saldo - x</pre>"""),
    "genexp": ("comprehension tra parentesi tonde", """<p>Come la list comprehension, ma senza costruire la lista: i valori passano uno alla volta a una funzione come <code>sum</code>, <code>max</code>, <code>any</code>.</p>
<pre>sum(x * x for x in range(5))     # 30
max(len(p) for p in parole)      # la lunghezza della parola più lunga</pre>"""),
    "dictsetcomp": ("comprehension di dizionari e insiemi", """<p>Come la list comprehension del video, ma con le graffe:</p>
<pre>{p: len(p) for p in ["ciao", "a"]}   # dizionario: {'ciao': 4, 'a': 1}
{x % 3 for x in range(10)}           # insieme: {0, 1, 2}</pre>"""),
    "setops": ("operazioni tra insiemi", """<pre>a = {1, 2, 3}; b = {2, 3, 4}
a & b     # {2, 3}       intersezione (anche a.intersection(b))
a | b     # {1, 2, 3, 4} unione        (a.union(b))
a - b     # {1}          differenza    (a.difference(b))
a ^ b     # {1, 4}       in uno solo dei due
a.isdisjoint(b)   # nessun elemento in comune?
a <= b            # a è contenuto in b?</pre>"""),
    "dictextra": ("setdefault() e fromkeys()", """<pre>d.setdefault(k, [])      # se k non c'è, la crea con []; restituisce il valore
gruppi.setdefault(lettera, []).append(parola)
dict.fromkeys(["a", "b"], 0)   # {'a': 0, 'b': 0}
d.get(k, 0)               # il valore di k, o 0 se non c'è</pre>"""),
    "listextra": ("extend(), copy() e del", """<pre>l.extend([4, 5])    # aggiunge tutti gli elementi (append ne aggiunge uno)
c = l.copy()        # una copia: cambiare c non cambia l
del l[0]            # toglie l'elemento in posizione 0
del d["chiave"]     # toglie una chiave dal dizionario</pre>"""),
    "unpack": ("l'asterisco nello spacchettamento", """<pre>primo, *resto = [1, 2, 3, 4]   # primo = 1, resto = [2, 3, 4]
a, b = b, a                    # scambia due variabili
print(*l)                      # stampa gli elementi separati da spazi</pre>"""),
    "loopelse": ("else dopo un ciclo", """<p>L'<code>else</code> di un <code>for</code> o <code>while</code> viene eseguito solo se il ciclo finisce <b>senza</b> <code>break</code>.</p>
<pre>for d in range(2, n):
    if n % d == 0:
        break
else:
    print("primo")     # nessun divisore trovato</pre>"""),
    "walrus": ("l'operatore := (tricheco)", """<p>Assegna e usa il valore nella stessa espressione.</p>
<pre>while (riga := input()) != "fine":
    print(riga)</pre>"""),
    "lambda": ("lambda: una funzione in una riga", """<p>Una <code>lambda</code> è una funzione corta, senza nome e senza <code>return</code>: restituisce da sola il valore dell'espressione dopo i due punti.</p>
<pre>doppio = lambda x: x * 2          # è come:  def doppio(x):
print(doppio(5))   # 10           #              return x * 2
somma = lambda a, b: a + b        # più parametri
pari = lambda n: n % 2 == 0       # può restituire True / False</pre>
<p>Una funzione può anche <b>restituire delle funzioni</b>: <code>return f, g</code> restituisce una coppia, e chi la chiama scrive <code>f, g = coppia()</code> e poi usa <code>f(...)</code> e <code>g(...)</code>.</p>"""),
    "nested": ("funzioni dentro funzioni", """<p>Si può definire una funzione <b>dentro</b> un'altra e restituirla: la funzione interna si ricorda le variabili di quella esterna.</p>
<pre>def moltiplica_per(k):
    def f(x):
        return x * k
    return f
triplo = moltiplica_per(3)
print(triplo(5))   # 15</pre>"""),
    "nonlocal": ("nonlocal: cambiare la variabile della funzione esterna", """<p>In una funzione interna, <code>nonlocal n</code> permette di <b>modificare</b> la <code>n</code> della funzione esterna (senza, Python ne creerebbe una nuova).</p>
<pre>def contatore():
    n = 0
    def avanti():
        nonlocal n
        n += 1
        return n
    return avanti</pre>"""),
    "yield": ("yield: un generatore", """<p>Una funzione con <code>yield</code> produce i valori <b>uno alla volta</b>, ogni volta che il <code>for</code> chiede il successivo.</p>
<pre>def quadrati(n):
    for i in range(n):
        yield i * i
print(list(quadrati(4)))   # [0, 1, 4, 9]</pre>"""),
    "ricorsione": ("ricorsione: una funzione che chiama sé stessa", """<p>Il problema si risolve usando la risposta di un problema <b>più piccolo</b> dello stesso tipo. Servono sempre due parti: il <b>caso base</b>, che si risolve subito e ferma tutto, e il <b>passo</b>, che richiama la funzione su un input più piccolo.</p>
<pre>def fattoriale(n):
    if n <= 1:                     # caso base
        return 1
    return n * fattoriale(n - 1)   # passo: 5! = 5 * 4!</pre>
<p>Con le liste: <code>somma(l) = l[0] + somma(l[1:])</code>, caso base la lista vuota.</p>"""),
    "collections": ("il modulo collections: Counter, defaultdict, deque", """<pre>from collections import Counter, defaultdict, deque
c = Counter("banana")        # {'a': 3, 'n': 2, 'b': 1}
c.most_common(1)             # [('a', 3)]: il più frequente
d = defaultdict(list)        # le chiavi nuove partono da []
d["x"].append(1)
q = deque([1, 2]); q.appendleft(0); q.popleft()   # coda veloce dai due lati</pre>"""),
    "itertools": ("il modulo itertools", """<pre>from itertools import permutations, combinations, product
list(permutations("abc", 2))    # tutte le coppie ordinate
list(combinations([1, 2, 3], 2))  # [(1, 2), (1, 3), (2, 3)]</pre>"""),
    "functools": ("il modulo functools", """<pre>from functools import reduce, lru_cache
reduce(lambda a, b: a * b, [1, 2, 3, 4])   # 24: combina tutti gli elementi
@lru_cache        # ricorda i risultati già calcolati (ricorsione più veloce)</pre>"""),
    "heapq": ("il modulo heapq: prendere sempre il più piccolo", """<pre>import heapq
h = []; heapq.heappush(h, 5); heapq.heappush(h, 2)
heapq.heappop(h)    # 2: esce sempre il più piccolo
heapq.heapify(l)    # trasforma una lista in heap</pre>"""),
    "bisect": ("il modulo bisect: cercare in una lista ordinata", """<pre>import bisect
bisect.bisect_left([1, 3, 5], 4)   # 2: dove andrebbe il 4
bisect.insort(l, 4)                # inserisce mantenendo l'ordine</pre>"""),
    "copy": ("copy.deepcopy(): copiare liste di liste", """<p><code>l.copy()</code> copia solo il primo livello: in una lista di liste, le liste interne restano condivise. <code>deepcopy</code> copia tutto.</p>
<pre>import copy
t2 = copy.deepcopy(tabella)</pre>"""),
    "dataclasses": ("@dataclass: classi senza __init__", """<pre>from dataclasses import dataclass
@dataclass
class Punto:
    x: int
    y: int          # __init__, __repr__ e __eq__ li scrive Python
p = Punto(1, 2)</pre>"""),
    "re": ("il modulo re: espressioni regolari", """<pre>import re
re.findall(r"\\d+", "a12b3")      # ['12', '3']: tutti i numeri
re.fullmatch(r"[A-Z]\\d{3}", s)   # s è fatta esattamente così?</pre>"""),
    "os": ("il modulo os: le cartelle", """<pre>import os
os.listdir(".")     # i nomi dei file nella cartella</pre>"""),
    "mathextra": ("altre funzioni di math", """<pre>import math
math.gcd(12, 18)    # 6: massimo comune divisore</pre>"""),
}

STRMET = {"startswith", "endswith", "isupper", "islower", "isalnum", "swapcase", "zfill", "partition", "rpartition", "splitlines", "isspace"}
MODULI = {"collections": "collections", "itertools": "itertools", "functools": "functools", "heapq": "heapq",
          "bisect": "bisect", "copy": "copy", "dataclasses": "dataclasses", "re": "re", "os": "os"}


def temi(src):
    try:
        t = ast.parse(src)
    except SyntaxError:
        return []
    k = set()
    funzioni = {}
    for n in ast.walk(t):
        if isinstance(n, ast.FunctionDef):
            funzioni[n.name] = n
            if any(isinstance(x, ast.FunctionDef) for x in ast.walk(n) if x is not n):
                k.add("nested")
        if isinstance(n, ast.Lambda): k.add("lambda")
        elif isinstance(n, (ast.Yield, ast.YieldFrom)): k.add("yield")
        elif isinstance(n, ast.Nonlocal): k.add("nonlocal")
        elif isinstance(n, ast.GeneratorExp): k.add("genexp")
        elif isinstance(n, (ast.DictComp, ast.SetComp)): k.add("dictsetcomp")
        elif isinstance(n, ast.BinOp) and isinstance(n.op, (ast.BitAnd, ast.BitOr, ast.BitXor)): k.add("setops")
        elif isinstance(n, ast.Raise): k.add("raise")
        elif isinstance(n, ast.NamedExpr): k.add("walrus")
        elif isinstance(n, ast.Delete): k.add("listextra")
        elif isinstance(n, ast.Starred) and isinstance(n.ctx, ast.Store): k.add("unpack")
        elif isinstance(n, (ast.For, ast.While)) and n.orelse: k.add("loopelse")
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                m = (n.module if isinstance(n, ast.ImportFrom) else a.name) or ""
                m = m.split(".")[0]
                if m in MODULI: k.add(MODULI[m])
        elif isinstance(n, ast.Call):
            f = n.func
            if any(kw.arg == "key" for kw in n.keywords): k.add("sorted")
            if isinstance(f, ast.Name):
                nome = f.id
                if nome == "sorted": k.add("sorted")
                elif nome == "enumerate": k.add("enumerate")
                elif nome == "zip": k.add("zip")
                elif nome == "sum": k.add("sum")
                elif nome in ("any", "all"): k.add("anyall")
                elif nome in ("map", "filter"): k.add("mapfilter")
                elif nome in ("chr", "ord"): k.add("chrord")
                elif nome == "divmod": k.add("divmod")
                elif nome == "isinstance": k.add("isinstance")
                elif nome in funzioni and any(x is n for x in ast.walk(funzioni[nome])): k.add("ricorsione")
            elif isinstance(f, ast.Attribute):
                a = f.attr
                if a in ("split", "rsplit"): k.add("split")
                elif a in ("strip", "rstrip", "lstrip"): k.add("strip")
                elif a in STRMET: k.add("strmet")
                elif a in ("union", "intersection", "difference", "symmetric_difference", "isdisjoint", "issubset", "issuperset"): k.add("setops")
                elif a in ("setdefault", "fromkeys"): k.add("dictextra")
                elif a in ("extend", "copy") and not (isinstance(f.value, ast.Name) and f.value.id == "copy"): k.add("listextra")
                elif a == "gcd": k.add("mathextra")
                elif a == "deepcopy": k.add("copy")
    # la ricorsione dentro i metodi delle classi (self.f(...) dentro f)
    for n in ast.walk(t):
        if isinstance(n, ast.FunctionDef):
            for x in ast.walk(n):
                if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and x.func.attr == n.name and isinstance(x.func.value, ast.Name) and x.func.value.id == "self":
                    k.add("ricorsione")
    return [t for t in TEMI if t in k]


def main():
    s = open(os.path.join(QUI, "challenges.js"), encoding="utf-8").read()
    A = json.loads(s[s.index("const CHALLENGES = ") + 19:].split(";\n")[0])
    es = {}
    for c in A:
        src = c.get("ref") or c.get("snippet")
        if not src:
            continue
        # la soluzione del ricorsivo è nel capitolo 11, ma anche senza chiamata diretta serve sapere cos'è
        k = temi(src)
        if c.get("req") and "ricorsione" not in k and "ricors" in json.dumps(c.get("req")):
            k.append("ricorsione")
        if k:
            es[c["id"]] = k
    temi_js = {k: {"t": t, "h": h} for k, (t, h) in TEMI.items()}
    out = ("// Generato da tools/novita.py — non modificare a mano\n"
           "// le cose che il video di Bro Code non spiega, e quali servono a ogni esercizio Python\n"
           f"const NOVITA = {json.dumps({'temi': temi_js, 'es': es}, ensure_ascii=False, separators=(',', ':'))};\n")
    open(os.path.join(QUI, "novita.js"), "w", encoding="utf-8").write(out)
    from collections import Counter
    cnt = Counter(x for v in es.values() for x in v)
    print(f"{len(es)} esercizi su {len(A)} usano qualcosa che il video non spiega")
    for k, n in cnt.most_common():
        print(f"  {n:4}  {TEMI[k][0]}")


if __name__ == "__main__":
    main()

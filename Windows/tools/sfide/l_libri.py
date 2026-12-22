# Esercizi scritti su ciò che ancora mancava al sito, leggendo Horstmann e Necaise ("Concetti di informatica"),
# Deitel ("Introduzione a Python"), Downey ("Pensare in Python") e il tutorial ufficiale di Python.
# Le consegne sono originali: dai libri vengono solo gli argomenti.
from build import C, T, P, O, Q, ts


def F(id, title, ch, diff, text, ref, vis, hid=()):
    C(f"l{ch:02}-" + id, title, ch, diff, f"<p>{text}</p>", ref, ts(*vis), ts(*hid))


def K(id, title, ch, diff, text, ref, vis, hid=()):
    """Classi: ogni test è una coppia (preparazione, espressione)."""
    C(f"l{ch:02}-" + id, title, ch, diff, f"<p>{text}</p>", ref, [T(setup=s, code=c) for s, c in vis], [T(setup=s, code=c) for s, c in hid])


def PR(id, title, ch, diff, text, ref, vis, hid=(), files=None):
    P(f"l{ch:02}-p-" + id, title, ch, diff, f"<p>{text}</p>", ref, vis, hid, files=files)


# ---------------------------------------------------------------- 2: stringhe e formato
F("incolonna", "Una riga di scontrino", 2, "medio", "Scrivi <code>riga(nome, prezzo)</code>: il nome allineato a sinistra su 10 caratteri e il prezzo a destra su 8, con due decimali. Usa una f-string.",
  'def riga(nome, prezzo):\n    return f"{nome:<10}{prezzo:>8.2f}"\n', [("pane", 1.5), ("caffè", 12), ("zaino", 39.9)], [("x", 0), ("quaderno", 100.456)])
F("centra", "Un titolo centrato", 2, "facile", "Scrivi <code>titolo(s, n)</code>: s centrata su n caratteri, riempiendo con il carattere <code>*</code>.",
  'def titolo(s, n):\n    return f"{s:*^{n}}"\n', [("ciao", 10), ("mare", 9), ("a", 3)], [("python", 6), ("", 4)])
F("migliaia", "Il separatore delle migliaia", 2, "facile", "Scrivi <code>grande(n)</code>: il numero come stringa con la virgola ogni tre cifre (<code>1,234,567</code>).",
  'def grande(n):\n    return f"{n:,}"\n', [(1234567,), (999,), (1000,)], [(0,), (12345,)])
F("basi", "In altre basi", 2, "medio", "Scrivi <code>basi(n)</code>: una stringa con n in binario, ottale ed esadecimale, separati da uno spazio, con le f-string e senza prefissi.",
  'def basi(n):\n    return f"{n:b} {n:o} {n:x}"\n', [(10,), (255,), (8,)], [(1,), (4096,)])
F("percentuale", "Una percentuale", 2, "facile", "Scrivi <code>perc(parte, tot)</code>: il rapporto come percentuale con un decimale (<code>12.5%</code>), con la specifica di formato <code>%</code>.",
  'def perc(parte, tot):\n    return f"{parte / tot:.1%}"\n', [(1, 8), (1, 2), (3, 4)], [(2, 3), (5, 5)])
F("titolo-parole", "Ogni parola maiuscola", 2, "facile", "Scrivi <code>intestazione(s)</code>: ogni parola con la prima lettera maiuscola e le altre minuscole.",
  "def intestazione(s):\n    return s.title()\n", [("il nome della rosa",), ("CIAO mondo",), ("a",)], [("python e c",), ("",)])
F("scambia", "Scambia maiuscole e minuscole", 2, "facile", "Scrivi <code>inverti(s)</code>: le maiuscole diventano minuscole e viceversa.",
  "def inverti(s):\n    return s.swapcase()\n", [("Ciao",), ("aBc",), ("123",)], [("PyThOn",), ("",)])
F("partition", "Prima e dopo", 2, "medio", "Scrivi <code>dominio(mail)</code>: la parte dopo la prima chiocciola, o la stringa vuota se manca. Usa <code>partition</code>.",
  'def dominio(mail):\n    return mail.partition("@")[2]\n', [("ada@mail.it",), ("senza",), ("a@b@c",)], [("@x",), ("y@",)])
F("find", "Dove si trova", 2, "facile", "Scrivi <code>posizione(s, c)</code>: l'indice della prima comparsa di c, o -1 se manca. A differenza di <code>index</code>, <code>find</code> non solleva errori.",
  "def posizione(s, c):\n    return s.find(c)\n", [("banana", "n"), ("banana", "z"), ("ciao", "c")], [("", "a"), ("aaa", "aa")])
F("pig-latin", "Il latino dei maiali", 2, "difficile", "Scrivi <code>pig(parola)</code>: se inizia con una vocale aggiungi <code>way</code>; altrimenti sposta in fondo la prima lettera e aggiungi <code>ay</code>. Lavora con parole minuscole.",
  'def pig(parola):\n    if parola[0] in "aeiou":\n        return parola + "way"\n    return parola[1:] + parola[0] + "ay"\n', [("casa",), ("albero",), ("python",)], [("uva",), ("z",)])
F("frase-rovescia", "La frase al contrario", 2, "medio", "Scrivi <code>rovescia(frase)</code>: le stesse parole in ordine inverso, separate da uno spazio.",
  'def rovescia(frase):\n    return " ".join(frase.split()[::-1])\n', [("il gatto dorme",), ("una",), ("a b c d",)], [("  due   spazi ",)])
F("assegno", "Proteggere un assegno", 2, "medio", "Scrivi <code>assegno(x)</code>: l'importo con due decimali, a destra su 10 caratteri, riempito a sinistra di asterischi.",
  'def assegno(x):\n    return f"{x:*>10.2f}"\n', [(5.5,), (1234.5,), (0,)], [(99999.999,)])
F("riduci-spazi", "Spazi ripetuti", 2, "medio", "Scrivi <code>pulisci(s)</code> con il modulo <code>re</code>: sostituisce ogni sequenza di spazi con un solo spazio e toglie quelli ai lati.",
  'import re\n\n\ndef pulisci(s):\n    return re.sub(r" +", " ", s).strip()\n', [("a  b   c",), ("  ciao ",), ("ok",)], [("   ",)])
F("re-cap", "Un CAP valido", 2, "medio", "Scrivi <code>e_cap(s)</code> con <code>re.fullmatch</code>: <code>True</code> se s è fatta esattamente di cinque cifre.",
  'import re\n\n\ndef e_cap(s):\n    return re.fullmatch(r"\\d{5}", s) is not None\n', [("00185",), ("1234",), ("abcde",)], [("123456",), ("12 34",)])
F("re-numeri", "Tutti i numeri nel testo", 2, "difficile", "Scrivi <code>numeri(s)</code> con <code>re.findall</code>: la lista degli interi presenti nel testo, come <code>int</code>.",
  'import re\n\n\ndef numeri(s):\n    return [int(x) for x in re.findall(r"\\d+", s)]\n', [("ho 3 gatti e 12 pesci",), ("niente",), ("7",)], [("a1b22c333",)])
F("re-data", "Da anno-mese-giorno a giorno/mese/anno", 2, "difficile", "Scrivi <code>data_it(s)</code> con <code>re.sub</code> e i gruppi: trasforma ogni data <code>2025-03-09</code> nel testo in <code>09/03/2025</code>.",
  'import re\n\n\ndef data_it(s):\n    return re.sub(r"(\\d{4})-(\\d{2})-(\\d{2})", r"\\3/\\2/\\1", s)\n', [("oggi è 2025-03-09",), ("nessuna",), ("2000-01-01 e 2001-12-31",)], [("",)])

# ---------------------------------------------------------------- 3: decisioni
F("match-giorni", "match: i giorni del mese", 3, "medio", "Scrivi <code>giorni(mese)</code> con <code>match</code>: 2 dà 28; 4, 6, 9, 11 danno 30; gli altri mesi da 1 a 12 danno 31; il resto dà 0.",
  "def giorni(mese):\n    match mese:\n        case 2:\n            return 28\n        case 4 | 6 | 9 | 11:\n            return 30\n        case m if 1 <= m <= 12:\n            return 31\n        case _:\n            return 0\n", [(2,), (4,), (1,)], [(12,), (13,), (11,), (0,)])
F("catena", "Confronti in catena", 3, "facile", "Scrivi <code>in_mezzo(a, b, c)</code>: <code>True</code> se b sta fra a e c, estremi esclusi, con un confronto in catena.",
  "def in_mezzo(a, b, c):\n    return a < b < c\n", [(1, 2, 3), (1, 1, 3), (3, 2, 1)], [(0, 5, 5), (-1, 0, 1)])
F("triangolo-fermat", "Il teorema di Fermat", 3, "medio", "Scrivi <code>smentisce(a, b, c, n)</code>: <code>True</code> se n è maggiore di 2 e a<sup>n</sup> + b<sup>n</sup> è uguale a c<sup>n</sup>.",
  "def smentisce(a, b, c, n):\n    return n > 2 and a ** n + b ** n == c ** n\n", [(3, 4, 5, 2), (1, 2, 3, 3), (1, 1, 2, 5)], [(2, 2, 2, 3), (3, 4, 5, 3)])

# ---------------------------------------------------------------- 4: cicli
F("newton", "La radice con Newton", 4, "difficile", "Scrivi <code>radice(a)</code> con il metodo di Newton: parti da x = a e ripeti x = (x + a / x) / 2 finché due valori differiscono meno di 1e-9. Restituisci x arrotondato a 6 decimali.",
  "def radice(a):\n    x = a\n    y = (x + a / x) / 2\n    while abs(x - y) >= 1e-9:\n        x = y\n        y = (x + a / x) / 2\n    return round(y, 6)\n", [(9,), (2,), (100,)], [(0.25,), (1,)])
F("leibniz", "Approssimare π", 4, "medio", "Scrivi <code>pi_greco(n)</code>: la somma dei primi n termini di 4 − 4/3 + 4/5 − 4/7 + …, arrotondata a 4 decimali.",
  "def pi_greco(n):\n    s = 0\n    for i in range(n):\n        s += (-1) ** i * 4 / (2 * i + 1)\n    return round(s, 4)\n", [(1,), (2,), (10,)], [(100,), (1000,)])
F("eulero", "Approssimare e", 4, "medio", "Scrivi <code>e_num(n)</code>: la somma 1/0! + 1/1! + … + 1/n!, arrotondata a 6 decimali, senza ricalcolare ogni fattoriale.",
  "def e_num(n):\n    s, f = 1, 1\n    for i in range(1, n + 1):\n        f *= i\n        s += 1 / f\n    return round(s, 6)\n", [(0,), (1,), (5,)], [(10,), (2,)])
F("terne", "Terne pitagoriche", 4, "medio", "Scrivi <code>terne(n)</code>: la lista delle terne (a, b, c) con a &lt; b &lt; c ≤ n e a² + b² = c², in ordine.",
  "def terne(n):\n    r = []\n    for a in range(1, n + 1):\n        for b in range(a + 1, n + 1):\n            for c in range(b + 1, n + 1):\n                if a * a + b * b == c * c:\n                    r.append((a, b, c))\n    return r\n", [(5,), (13,), (4,)], [(20,)])
F("da-binario", "Da binario a decimale", 4, "medio", "Scrivi <code>da_binario(s)</code> senza usare <code>int(s, 2)</code>: il valore della stringa di 0 e 1.",
  "def da_binario(s):\n    v = 0\n    for c in s:\n        v = v * 2 + (c == '1')\n    return v\n", [("101",), ("0",), ("1111",)], [("100000",), ("1",)])
F("for-else", "Il ciclo con else", 4, "medio", "Scrivi <code>primo_divisore(n)</code> con la clausola <code>else</code> del <code>for</code>: il più piccolo divisore maggiore di 1 e minore di n, oppure <code>None</code> se non c'è.",
  "def primo_divisore(n):\n    for d in range(2, n):\n        if n % d == 0:\n            break\n    else:\n        return None\n    return d\n", [(15,), (17,), (4,)], [(2,), (91,)])
F("enumerate", "Le posizioni", 4, "facile", "Scrivi <code>posizioni(s, c)</code> con <code>enumerate</code>: la lista degli indici in cui compare il carattere c.",
  "def posizioni(s, c):\n    return [i for i, x in enumerate(s) if x == c]\n", [("banana", "a"), ("ciao", "z"), ("aa", "a")], [("", "a"), ("xyx", "x")])
F("zip", "Due liste insieme", 4, "facile", "Scrivi <code>prodotto_scalare(a, b)</code> con <code>zip</code>: la somma dei prodotti degli elementi corrispondenti.",
  "def prodotto_scalare(a, b):\n    return sum(x * y for x, y in zip(a, b))\n", [([1, 2], [3, 4]), ([], []), ([2], [5])], [([1, 2, 3], [4, 5, 6])])
F("isogramma", "Lettere tutte diverse", 4, "medio", "Scrivi <code>isogramma(s)</code>: <code>True</code> se nessuna lettera si ripete.",
  "def isogramma(s):\n    return len(set(s)) == len(s)\n", [("cane",), ("mamma",), ("",)], [("aa",), ("python",)])
F("in-ordine", "Lettere in ordine", 4, "medio", "Scrivi <code>alfabetica(s)</code>: <code>True</code> se le lettere della parola sono in ordine alfabetico, come in <code>abbey</code>.",
  "def alfabetica(s):\n    for i in range(len(s) - 1):\n        if s[i] > s[i + 1]:\n            return False\n    return True\n", [("abbey",), ("ciao",), ("a",)], [("",), ("almost",)])
F("evita", "Parole senza certe lettere", 4, "facile", "Scrivi <code>evita(parola, vietate)</code>: <code>True</code> se la parola non contiene nessuna delle lettere vietate.",
  "def evita(parola, vietate):\n    return not any(c in vietate for c in parola)\n", [("sole", "xyz"), ("sole", "e"), ("", "a")], [("mare", "rt"), ("mare", "")])
F("usa-solo", "Solo queste lettere", 4, "facile", "Scrivi <code>usa_solo(parola, lettere)</code>: <code>True</code> se la parola è fatta soltanto di quelle lettere.",
  "def usa_solo(parola, lettere):\n    return all(c in lettere for c in parola)\n", [("anna", "an"), ("anna", "a"), ("", "x")], [("casa", "acs"), ("casa", "ac")])

# ---------------------------------------------------------------- 5: funzioni
F("args", "Quanti argomenti vuoi", 5, "facile", "Scrivi <code>media(*valori)</code>: la media di tutti gli argomenti, o 0 se non ce ne sono.",
  "def media(*valori):\n    if not valori:\n        return 0\n    return sum(valori) / len(valori)\n", [(1, 2, 3), (), (5,)], [(2, 4), (1, 1, 1, 5)])
K("kwargs", "Argomenti con il nome", 5, "medio", "Scrivi <code>scheda(nome, **altri)</code>: una stringa con il nome e poi ogni altra coppia <code>chiave=valore</code>, in ordine alfabetico di chiave, separati da virgola e spazio.",
  'def scheda(nome, **altri):\n    parti = [nome] + [f"{k}={altri[k]}" for k in sorted(altri)]\n    return ", ".join(parti)\n', [("", 'scheda("Ada")'), ("", 'scheda("Ada", eta=36, citta="Londra")'), ("", 'scheda("Bo", z=1, a=2)')], [("", 'scheda("X", b=True)')])
K("solo-nome", "Parametri solo per nome", 5, "medio", "Scrivi <code>potenza(base, *, esponente=2)</code>: l'esponente si può passare solo per nome.",
  "def potenza(base, *, esponente=2):\n    return base ** esponente\n", [("", "potenza(3)"), ("", "potenza(2, esponente=5)"), ("", "potenza(base=4, esponente=0)")], [("", "potenza(10)")])
K("default-mutabile", "La trappola del default", 5, "difficile", "Scrivi <code>aggiungi(x, lista=None)</code>: aggiunge x alla lista e la restituisce; senza lista ne crea una nuova a ogni chiamata. Con <code>lista=[]</code> tutte le chiamate condividerebbero la stessa.",
  "def aggiungi(x, lista=None):\n    if lista is None:\n        lista = []\n    lista.append(x)\n    return lista\n", [("", "aggiungi(1)"), ("aggiungi(1)", "aggiungi(2)"), ("l = [5]", "aggiungi(6, l)")], [("l = [1]\naggiungi(2, l)", "l")])
K("closure", "Una funzione che crea funzioni", 5, "medio", "Scrivi <code>moltiplicatore(k)</code>: restituisce una funzione che moltiplica il suo argomento per k.",
  "def moltiplicatore(k):\n    def f(x):\n        return x * k\n    return f\n", [("", "moltiplicatore(2)(5)"), ("t = moltiplicatore(3)", "t(4)"), ("", "moltiplicatore(0)(9)")], [("a = moltiplicatore(2)\nb = moltiplicatore(10)", "a(1) + b(1)")])
K("nonlocal", "Un contatore con nonlocal", 5, "difficile", "Scrivi <code>contatore()</code>: restituisce una funzione che a ogni chiamata dà 1, 2, 3… Serve <code>nonlocal</code>.",
  "def contatore():\n    n = 0\n\n    def f():\n        nonlocal n\n        n += 1\n        return n\n    return f\n", [("c = contatore()", "c()"), ("c = contatore()\nc()", "c()"), ("a = contatore()\nb = contatore()\na()", "b()")], [("c = contatore()\nc()\nc()", "c()")])
K("yield", "Una funzione generatrice", 5, "medio", "Scrivi il generatore <code>pari_fino(n)</code> con <code>yield</code>: produce i numeri pari da 0 a n compreso.",
  "def pari_fino(n):\n    for i in range(0, n + 1, 2):\n        yield i\n", [("", "list(pari_fino(6))"), ("", "list(pari_fino(0))"), ("", "sum(pari_fino(10))")], [("g = pari_fino(4)\nnext(g)", "next(g)")])
K("yield-fib", "Fibonacci senza fine", 5, "difficile", "Scrivi il generatore <code>fib()</code> con <code>itertools.count()</code>: produce 1, 1, 2, 3, 5… senza fermarsi mai. Chi lo usa decide quanti valori prendere.",
  "import itertools\n\n\ndef fib():\n    a, b = 1, 1\n    for _ in itertools.count():\n        yield a\n        a, b = b, a + b\n", [("g = fib()", "next(g)"), ("g = fib()\nnext(g)\nnext(g)", "next(g)"), ("import itertools", "list(itertools.islice(fib(), 7))")], [("import itertools", "sum(itertools.islice(fib(), 10))")])
K("decoratore", "Un decoratore", 5, "boss", "Scrivi il decoratore <code>conta</code>: la funzione decorata tiene nell'attributo <code>chiamate</code> quante volte è stata chiamata.",
  "def conta(f):\n    def g(*a, **k):\n        g.chiamate += 1\n        return f(*a, **k)\n    g.chiamate = 0\n    return g\n", [("@conta\ndef d(x):\n    return x * 2", "d(4)"), ("@conta\ndef d(x):\n    return x\nd(1)\nd(2)", "d.chiamate"), ("@conta\ndef d():\n    return 0", "d.chiamate")])
K("lambda", "Ordinare con lambda", 5, "facile", "Scrivi <code>per_lunghezza(parole)</code>: una nuova lista ordinata dalla parola più corta alla più lunga, con <code>sorted</code> e una <code>lambda</code>.",
  "def per_lunghezza(parole):\n    return sorted(parole, key=lambda p: len(p))\n", [("", 'per_lunghezza(["ciao", "a", "mare"])'), ("", "per_lunghezza([])"), ("", 'per_lunghezza(["bb", "a", "cc"])')], [("", 'per_lunghezza(["zaino", "re"])')])
K("map-filter", "map, filter e reduce", 5, "medio", "Scrivi <code>somma_quadrati_pari(l)</code> usando insieme <code>filter</code>, <code>map</code> e <code>functools.reduce</code>.",
  "from functools import reduce\n\n\ndef somma_quadrati_pari(l):\n    pari = filter(lambda x: x % 2 == 0, l)\n    quadrati = map(lambda x: x * x, pari)\n    return reduce(lambda a, b: a + b, quadrati, 0)\n", [("", "somma_quadrati_pari([1, 2, 3, 4])"), ("", "somma_quadrati_pari([])"), ("", "somma_quadrati_pari([5])")], [("", "somma_quadrati_pari([2, 2, 6])")])

# ---------------------------------------------------------------- 6: liste e tuple
F("somma-cumulata", "La somma cumulata", 6, "facile", "Scrivi <code>cumulata(l)</code>: una nuova lista in cui l'elemento i è la somma dei primi i + 1 elementi.",
  "def cumulata(l):\n    r, s = [], 0\n    for x in l:\n        s += x\n        r.append(s)\n    return r\n", [([1, 2, 3],), ([],), ([5],)], [([1, -1, 1],)])
F("inserisci", "Inserire al posto giusto", 6, "medio", "Scrivi <code>inserisci(l, x)</code>: restituisce una nuova lista, ordinata come l, con x al suo posto. Prova <code>bisect.insort</code>.",
  "import bisect\n\n\ndef inserisci(l, x):\n    r = list(l)\n    bisect.insort(r, x)\n    return r\n", [([1, 3, 5], 4), ([], 1), ([2], 1)], [([1, 1], 1), ([1, 2], 9)])
F("trasposta", "La matrice trasposta", 6, "medio", "Scrivi <code>trasposta(m)</code>: righe e colonne scambiate, come lista di liste. C'è una soluzione con <code>zip(*m)</code>.",
  "def trasposta(m):\n    return [list(r) for r in zip(*m)]\n", [([[1, 2], [3, 4]],), ([[1, 2, 3]],), ([[5]],)], [([[1], [2]],)])
F("crivello", "Il crivello di Eratostene", 6, "difficile", "Scrivi <code>primi(n)</code>: la lista dei primi fino a n, cancellando i multipli in una lista di valori booleani.",
  "def primi(n):\n    s = [True] * (n + 1)\n    r = []\n    for i in range(2, n + 1):\n        if s[i]:\n            r.append(i)\n            for j in range(i * i, n + 1, i):\n                s[j] = False\n    return r\n", [(10,), (2,), (1,)], [(30,)])
F("pila", "Parentesi con una pila", 6, "difficile", "Scrivi <code>bilanciate(s)</code>: <code>True</code> se le parentesi <code>()[]{}</code> sono bilanciate, usando una lista come pila con <code>append</code> e <code>pop</code>.",
  'def bilanciate(s):\n    coppie = {")": "(", "]": "[", "}": "{"}\n    p = []\n    for c in s:\n        if c in "([{":\n            p.append(c)\n        elif c in coppie:\n            if not p or p.pop() != coppie[c]:\n                return False\n    return not p\n', [("()[]",), ("(]",), ("((",)], [("{[()]}",), ("",), (")(",)])
F("coda", "Una coda con deque", 6, "medio", "Scrivi <code>giuseppe(n, k)</code> con <code>collections.deque</code>: n persone in cerchio, si elimina ogni k-esima; restituisci il numero (da 1) dell'ultima rimasta. <code>popleft</code> è più veloce di <code>pop(0)</code>.",
  "from collections import deque\n\n\ndef giuseppe(n, k):\n    q = deque(range(1, n + 1))\n    while len(q) > 1:\n        q.rotate(-(k - 1))\n        q.popleft()\n    return q[0]\n", [(5, 2), (1, 3), (7, 3)], [(6, 1), (10, 2)])
K("sul-posto", "Sul posto", 6, "medio", "Scrivi <code>togli_estremi(l)</code>: <b>modifica</b> la lista togliendo il primo e l'ultimo elemento, e non restituisce nulla. È la differenza fra una funzione che modifica e una che crea una lista nuova.",
  "def togli_estremi(l):\n    del l[0]\n    del l[-1]\n", [("a = [1, 2, 3, 4]\ntogli_estremi(a)", "a"), ("a = [1, 2]\ntogli_estremi(a)", "a"), ("a = [5, 6, 7]\nb = a\ntogli_estremi(a)", "b")])
F("copia-profonda", "Una copia che non condivide nulla", 6, "difficile", "Scrivi <code>azzera_copia(m)</code>: restituisce una copia della matrice con il primo elemento della prima riga a 0, senza toccare m. <code>list(m)</code> non basta: copia solo il primo livello. Usa <code>copy.deepcopy</code>.",
  "import copy\n\n\ndef azzera_copia(m):\n    c = copy.deepcopy(m)\n    c[0][0] = 0\n    return c\n", [([[1, 2], [3]],), ([[9]],), ([[5, 5]],)])
F("minmax", "Tuple come risultato", 6, "facile", "Scrivi <code>estremi(l)</code>: la tupla (minimo, massimo).",
  "def estremi(l):\n    return min(l), max(l)\n", [([3, 1, 2],), ([5],), ([-1, 1],)], [([7, 7],)])
F("ordine-tuple", "Ordinare con le tuple", 6, "medio", "Scrivi <code>classifica(l)</code>: l è una lista di coppie (nome, punti). Restituisci i nomi dai punti più alti ai più bassi; a parità, in ordine alfabetico.",
  "def classifica(l):\n    return [n for n, p in sorted(l, key=lambda c: (-c[1], c[0]))]\n", [([("a", 1), ("b", 2)],), ([("z", 5), ("c", 5)],), ([],)], [([("x", 0), ("y", 9), ("k", 0)],)])
F("nidificata", "Liste nidificate", 6, "medio", "Scrivi <code>somma_annidata(m)</code>: la somma di tutti i numeri di una lista di liste, con una sola espressione.",
  "def somma_annidata(m):\n    return sum(x for r in m for x in r)\n", [([[1, 2], [3]],), ([],), ([[], [4]],)], [([[1], [1], [1]],)])

# ---------------------------------------------------------------- 7: file ed eccezioni
FI = {"voti.csv": "nome,voto\nAda,9\nBo,6\nCy,8\n", "conf.json": '{"nome": "Ada", "voti": [7, 9], "attiva": true}\n'}
F("csv", "Il modulo csv", 7, "medio", "Scrivi <code>media_csv(nome)</code> con <code>csv.DictReader</code>: la media della colonna <code>voto</code> del file.",
  "import csv\n\n\ndef media_csv(nome):\n    with open(nome, newline='') as f:\n        v = [int(r['voto']) for r in csv.DictReader(f)]\n    return sum(v) / len(v)\n", [T("voti.csv", files=FI), T("altri.csv", files={"altri.csv": "voto\n10\n2\n"}), T("b.csv", files={"b.csv": "voto,x\n7,1\n"})])
F("json", "Il modulo json", 7, "medio", "Scrivi <code>campo(nome, chiave)</code> con <code>json.load</code>: il valore della chiave nel file, o <code>None</code> se manca.",
  "import json\n\n\ndef campo(nome, chiave):\n    with open(nome) as f:\n        return json.load(f).get(chiave)\n", [T("conf.json", "nome", files=FI), T("conf.json", "voti", files=FI), T("conf.json", "boh", files=FI)])
F("json-testo", "Da oggetto a testo e ritorno", 7, "facile", "Scrivi <code>doppio_giro(d)</code>: trasforma il dizionario in testo con <code>json.dumps</code>, poi di nuovo in dizionario con <code>json.loads</code>, e restituisci il risultato.",
  "import json\n\n\ndef doppio_giro(d):\n    return json.loads(json.dumps(d))\n", [({"a": 1},), ({},), ({"l": [1, 2]},)])
K("pickle", "Salvare un oggetto con pickle", 7, "medio", "Scrivi <code>salva_e_rileggi(oggetto, nome)</code>: scrive l'oggetto nel file con <code>pickle.dump</code> (modo <code>\"wb\"</code>), lo rilegge con <code>pickle.load</code> e lo restituisce.",
  'import pickle\n\n\ndef salva_e_rileggi(oggetto, nome):\n    with open(nome, "wb") as f:\n        pickle.dump(oggetto, f)\n    with open(nome, "rb") as f:\n        return pickle.load(f)\n', [("", 'salva_e_rileggi([1, 2], "x.bin")'), ("", 'salva_e_rileggi({"a": (1, 2)}, "y.bin")'), ("", 'salva_e_rileggi("ciao", "z.bin")')])
F("try-else", "try, except, else, finally", 7, "medio", "Scrivi <code>traccia(s)</code>: prova <code>int(s)</code>; restituisci una stringa con le parti eseguite: <code>E</code> se c'è un <code>ValueError</code>, <code>O</code> nell'<code>else</code>, e sempre <code>F</code> nel <code>finally</code>.",
  'def traccia(s):\n    r = ""\n    try:\n        int(s)\n    except ValueError:\n        r += "E"\n    else:\n        r += "O"\n    finally:\n        r += "F"\n    return r\n', [("12",), ("x",), ("",)], [("-3",)])
K("eccezione-propria", "Un'eccezione tua", 7, "medio", "Definisci <code>class VotoErrato(Exception)</code> e scrivi <code>controlla(v)</code>: se v non è fra 1 e 10 solleva <code>VotoErrato</code> con il valore come messaggio, altrimenti restituisce v.",
  "class VotoErrato(Exception):\n    pass\n\n\ndef controlla(v):\n    if not 1 <= v <= 10:\n        raise VotoErrato(str(v))\n    return v\n", [("", "controlla(5)"), ("r = ''\ntry:\n    controlla(11)\nexcept VotoErrato as e:\n    r = str(e)", "r"), ("", "issubclass(VotoErrato, Exception)")], [("r = ''\ntry:\n    controlla(0)\nexcept Exception as e:\n    r = type(e).__name__", "r")])
PR("somma-file", "Sommare saltando le righe sbagliate", 7, "medio", "Il file <code>dati.txt</code> ha un valore per riga, ma alcune non sono numeri. Stampa la somma di quelli validi e, su un'altra riga, quanti ne hai scartati.",
   'somma, scarti = 0, 0\nwith open("dati.txt") as f:\n    for riga in f:\n        try:\n            somma += int(riga)\n        except ValueError:\n            scarti += 1\nprint(somma)\nprint(scarti)\n',
   [{"stdin": [], "files": {"dati.txt": "1\nx\n3\n"}}, {"stdin": [], "files": {"dati.txt": "ciao\n"}}, {"stdin": [], "files": {"dati.txt": "10\n20\n\n"}}])

# ---------------------------------------------------------------- 8: insiemi e dizionari
F("inverti", "Invertire un dizionario", 8, "medio", "Scrivi <code>inverti(d)</code>: a ogni valore associa la lista delle chiavi che lo avevano, nell'ordine in cui compaiono.",
  "def inverti(d):\n    r = {}\n    for k, v in d.items():\n        r.setdefault(v, []).append(k)\n    return r\n", [({"a": 1, "b": 2, "c": 1},), ({},), ({"x": 0},)], [({"p": 5, "q": 5},)])
F("cerca-chiave", "La ricerca inversa", 8, "facile", "Scrivi <code>chiave_di(d, v)</code>: la prima chiave con quel valore, o <code>None</code>. A differenza della ricerca per chiave, deve scorrere tutto il dizionario.",
  "def chiave_di(d, v):\n    for k in d:\n        if d[k] == v:\n            return k\n    return None\n", [({"a": 1, "b": 2}, 2), ({"a": 1}, 9), ({}, 1)], [({"x": 3, "y": 3}, 3)])
F("counter", "Le parole più usate", 8, "medio", "Scrivi <code>top(testo, n)</code> con <code>collections.Counter</code>: la lista delle n parole più frequenti; <code>most_common</code> a parità mantiene l'ordine di comparsa.",
  "from collections import Counter\n\n\ndef top(testo, n):\n    return [p for p, c in Counter(testo.split()).most_common(n)]\n", [("a b a c a b", 2), ("x", 1), ("", 3)], [("sole mare sole", 1)])
F("defaultdict", "Raggruppare", 8, "medio", "Scrivi <code>per_iniziale(parole)</code> con <code>collections.defaultdict</code>: un dizionario normale che a ogni iniziale associa le parole, nell'ordine dato.",
  "from collections import defaultdict\n\n\ndef per_iniziale(parole):\n    d = defaultdict(list)\n    for p in parole:\n        d[p[0]].append(p)\n    return dict(d)\n", [(["ape", "bue", "ago"],), ([],), (["x"],)])
F("sottrazione", "Sottrarre dizionari", 8, "facile", "Scrivi <code>solo_in_a(a, b)</code> con una comprensione: il dizionario con le chiavi di a che non stanno in b.",
  "def solo_in_a(a, b):\n    return {k: v for k, v in a.items() if k not in b}\n", [({"x": 1, "y": 2}, {"y": 0}), ({}, {"a": 1}), ({"a": 1}, {})])
F("set-comp", "Una comprensione di insieme", 8, "facile", "Scrivi <code>lunghezze(parole)</code>: la lista ordinata delle lunghezze diverse, partendo da una comprensione di insieme.",
  "def lunghezze(parole):\n    return sorted({len(p) for p in parole})\n", [(["a", "bb", "cc"],), ([],), (["xyz"],)])
F("simmetrica", "Differenza simmetrica", 8, "facile", "Scrivi <code>solo_una(a, b)</code>: la lista ordinata degli elementi che stanno in una sola delle due liste, con l'operatore <code>^</code> degli insiemi.",
  "def solo_una(a, b):\n    return sorted(set(a) ^ set(b))\n", [([1, 2], [2, 3]), ([], [1]), ([5], [5])])
F("anagrammi", "Gruppi di anagrammi", 8, "difficile", "Scrivi <code>anagrammi(parole)</code>: la lista dei gruppi con almeno due parole anagrammi fra loro, nell'ordine di comparsa. La chiave è la parola con le lettere ordinate.",
  'def anagrammi(parole):\n    g = {}\n    for p in parole:\n        g.setdefault("".join(sorted(p)), []).append(p)\n    return [v for v in g.values() if len(v) > 1]\n', [(["roma", "amor", "sole", "mora"],), (["a"],), ([],)], [(["ab", "ba", "cd", "dc"],)])
F("memo", "Fibonacci con la memoria", 8, "medio", "Scrivi <code>fib(n, memo=None)</code>: ricorsiva, salva in un dizionario i valori già calcolati. Senza memoria <code>fib(60)</code> non finirebbe mai.",
  "def fib(n, memo=None):\n    if memo is None:\n        memo = {}\n    if n <= 2:\n        return 1\n    if n not in memo:\n        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)\n    return memo[n]\n", [(1,), (10,), (60,)], [(2,), (80,)])
F("merge", "Unire con update", 8, "facile", "Scrivi <code>unisci(a, b)</code>: un nuovo dizionario con le coppie di a e di b; a parità di chiave vince b. a non deve cambiare.",
  "def unisci(a, b):\n    r = dict(a)\n    r.update(b)\n    return r\n", [({"x": 1}, {"y": 2}), ({"x": 1}, {"x": 9}), ({}, {})])

# ---------------------------------------------------------------- 9: classi
K("property", "Una proprietà in sola lettura", 9, "medio", "Scrivi la classe <code>Conto</code> con il costruttore <code>(saldo)</code>, il metodo <code>versa(x)</code> e la proprietà <code>saldo</code> (con <code>@property</code>), che si legge come un attributo ma non si può assegnare.",
  "class Conto:\n    def __init__(self, saldo):\n        self._saldo = saldo\n\n    @property\n    def saldo(self):\n        return self._saldo\n\n    def versa(self, x):\n        self._saldo += x\n", [("c = Conto(5)", "c.saldo"), ("c = Conto(5)\nc.versa(3)", "c.saldo"), ("r = ''\nc = Conto(1)\ntry:\n    c.saldo = 9\nexcept AttributeError:\n    r = 'bloccato'", "r")])
K("setter", "Un setter che controlla", 9, "medio", "Scrivi la classe <code>Ora</code> con la proprietà <code>ore</code>: il setter solleva <code>ValueError</code> se il valore non è fra 0 e 23.",
  "class Ora:\n    def __init__(self, ore=0):\n        self.ore = ore\n\n    @property\n    def ore(self):\n        return self._ore\n\n    @ore.setter\n    def ore(self, v):\n        if not 0 <= v <= 23:\n            raise ValueError('ore')\n        self._ore = v\n", [("o = Ora(5)", "o.ore"), ("o = Ora()\no.ore = 23", "o.ore"), ("r = 0\ntry:\n    Ora(24)\nexcept ValueError:\n    r = 1", "r")])
K("tempo", "Funzioni pure sugli orari", 9, "difficile", "Scrivi la classe <code>Tempo</code> con <code>(h, m)</code>, il metodo <code>piu(minuti)</code> che restituisce un <b>nuovo</b> Tempo senza cambiare l'originale (le ore girano dopo le 23) e <code>__str__</code> nella forma <code>08:05</code>.",
  'class Tempo:\n    def __init__(self, h, m):\n        self.h, self.m = h, m\n\n    def piu(self, minuti):\n        t = (self.h * 60 + self.m + minuti) % 1440\n        return Tempo(t // 60, t % 60)\n\n    def __str__(self):\n        return f"{self.h:02}:{self.m:02}"\n', [("", "str(Tempo(8, 5))"), ("", "str(Tempo(8, 5).piu(60))"), ("", "str(Tempo(23, 59).piu(2))")], [("t = Tempo(1, 1)\nt.piu(5)", "str(t)")])
K("frazione", "Operatori su una classe", 9, "difficile", "Scrivi la classe <code>Frazione</code> con <code>(n, d)</code>, ridotta ai minimi termini nel costruttore (<code>math.gcd</code>), con <code>__add__</code>, <code>__eq__</code>, <code>__lt__</code> e <code>__str__</code> nella forma <code>1/2</code>.",
  'import math\n\n\nclass Frazione:\n    def __init__(self, n, d):\n        k = math.gcd(n, d)\n        self.n, self.d = n // k, d // k\n\n    def __add__(self, o):\n        return Frazione(self.n * o.d + o.n * self.d, self.d * o.d)\n\n    def __eq__(self, o):\n        return self.n == o.n and self.d == o.d\n\n    def __lt__(self, o):\n        return self.n * o.d < o.n * self.d\n\n    def __str__(self):\n        return f"{self.n}/{self.d}"\n', [("", "str(Frazione(2, 4))"), ("", "str(Frazione(1, 2) + Frazione(1, 3))"), ("", "Frazione(1, 2) == Frazione(2, 4)")], [("", "Frazione(1, 3) < Frazione(1, 2)"), ("", "str(max(Frazione(1, 3), Frazione(3, 4)))")])
K("carta", "Le carte, attributi di classe", 9, "medio", "Scrivi la classe <code>Carta</code> con <code>(valore, seme)</code>. L'attributo di <b>classe</b> <code>SEMI = [\"fiori\", \"quadri\", \"cuori\", \"picche\"]</code> dà l'ordine dei semi; <code>__lt__</code> confronta prima il seme, poi il valore; <code>__str__</code> dà <code>7 di cuori</code>.",
  'class Carta:\n    SEMI = ["fiori", "quadri", "cuori", "picche"]\n\n    def __init__(self, valore, seme):\n        self.valore, self.seme = valore, seme\n\n    def __lt__(self, o):\n        return (self.SEMI.index(self.seme), self.valore) < (self.SEMI.index(o.seme), o.valore)\n\n    def __str__(self):\n        return f"{self.valore} di {self.seme}"\n', [("", 'str(Carta(7, "cuori"))'), ("", 'Carta(2, "fiori") < Carta(1, "cuori")'), ("", 'Carta(9, "picche") < Carta(3, "picche")')], [("", 'str(min(Carta(5, "quadri"), Carta(9, "fiori")))')])
K("mazzo", "Un mazzo che si comporta come una lista", 9, "difficile", "Scrivi la classe <code>Mazzo</code> con <code>(carte)</code> e i metodi speciali <code>__len__</code>, <code>__getitem__</code> e <code>__contains__</code>, più <code>pesca()</code> che toglie e restituisce l'ultima carta.",
  "class Mazzo:\n    def __init__(self, carte):\n        self.carte = list(carte)\n\n    def __len__(self):\n        return len(self.carte)\n\n    def __getitem__(self, i):\n        return self.carte[i]\n\n    def __contains__(self, x):\n        return x in self.carte\n\n    def pesca(self):\n        return self.carte.pop()\n", [("m = Mazzo([1, 2, 3])", "len(m)"), ("m = Mazzo([1, 2, 3])", "m[0]"), ("m = Mazzo([1, 2])\nm.pesca()", "2 in m")], [("m = Mazzo([7, 8])", "m[-1]")])
K("iteratore", "Un iteratore", 9, "difficile", "Scrivi la classe <code>Rovescia</code> con <code>(n)</code>, che si può usare in un <code>for</code>: <code>__iter__</code> restituisce l'oggetto, <code>__next__</code> dà n, n-1… fino a 1, poi solleva <code>StopIteration</code>.",
  "class Rovescia:\n    def __init__(self, n):\n        self.n = n\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.n == 0:\n            raise StopIteration\n        self.n -= 1\n        return self.n + 1\n", [("", "list(Rovescia(3))"), ("", "list(Rovescia(0))"), ("", "sum(Rovescia(4))")], [("r = Rovescia(2)\nnext(r)", "next(r)")])
K("classmethod", "Un costruttore alternativo", 9, "medio", "Scrivi la classe <code>Punto</code> con <code>(x, y)</code>, il <code>@classmethod</code> <code>da_testo(s)</code> che legge <code>\"3,4\"</code> e lo <code>@staticmethod</code> <code>origine()</code> che restituisce la tupla (0, 0).",
  'class Punto:\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n\n    @classmethod\n    def da_testo(cls, s):\n        a, b = s.split(",")\n        return cls(int(a), int(b))\n\n    @staticmethod\n    def origine():\n        return (0, 0)\n', [("", 'Punto.da_testo("3,4").x'), ("", 'Punto.da_testo("3,4").y'), ("", "Punto.origine()")])
K("dataclass", "Una dataclass", 9, "medio", "Scrivi con <code>@dataclass</code> la classe <code>Libro</code> con <code>titolo</code>, <code>pagine</code> e <code>letto</code> (predefinito <code>False</code>). <code>__init__</code>, <code>__repr__</code> e <code>__eq__</code> li scrive Python.",
  "from dataclasses import dataclass\n\n\n@dataclass\nclass Libro:\n    titolo: str\n    pagine: int\n    letto: bool = False\n", [("", 'Libro("A", 10).pagine'), ("", 'Libro("A", 10) == Libro("A", 10)'), ("", 'repr(Libro("B", 2, True))')], [("", 'Libro("A", 1).letto')])
K("namedtuple", "Una tupla con i nomi", 9, "facile", "Crea con <code>collections.namedtuple</code> il tipo <code>Punto</code> con i campi x e y, e scrivi <code>distanza(p)</code>: la distanza dall'origine.",
  'from collections import namedtuple\n\nPunto = namedtuple("Punto", "x y")\n\n\ndef distanza(p):\n    return (p.x ** 2 + p.y ** 2) ** 0.5\n', [("", "distanza(Punto(3, 4))"), ("", "Punto(1, 2).y"), ("", "tuple(Punto(5, 6))")])
K("attributo-classe", "Attributi di classe e di istanza", 9, "medio", "Scrivi la classe <code>Socio</code>: l'attributo di classe <code>totale</code> conta quanti soci sono stati creati, l'attributo di istanza <code>numero</code> è il numero del socio, da 1.",
  "class Socio:\n    totale = 0\n\n    def __init__(self):\n        Socio.totale += 1\n        self.numero = Socio.totale\n", [("Socio.totale = 0\nSocio()", "Socio.totale"), ("Socio.totale = 0\nSocio()\nb = Socio()", "b.numero"), ("Socio.totale = 0\na = Socio()\nSocio()", "a.numero")])
K("copia-oggetto", "Oggetti e copie", 9, "difficile", "Scrivi <code>sposta(r, dx)</code>: <code>r</code> è un oggetto con l'attributo <code>angolo</code>, a sua volta con gli attributi x e y. Restituisci una copia di r con x aumentato di dx, senza toccare l'originale. <code>copy.copy</code> non basta: condividerebbe <code>angolo</code>.",
  "import copy\n\n\ndef sposta(r, dx):\n    n = copy.deepcopy(r)\n    n.angolo.x += dx\n    return n\n", [("import types\nr = types.SimpleNamespace(angolo=types.SimpleNamespace(x=1, y=2))", "sposta(r, 5).angolo.x"), ("import types\nr = types.SimpleNamespace(angolo=types.SimpleNamespace(x=1, y=2))\nsposta(r, 5)", "r.angolo.x")])

# ---------------------------------------------------------------- 10: ereditarietà
BASE_DIP = 'class Dipendente:\n    def __init__(self, nome, vendite):\n        self.nome, self.vendite = nome, vendite\n\n    def paga(self):\n        return self.vendite * 0.1\n\n    def __str__(self):\n        return f"{self.nome}: {self.paga():.2f}"\n\n\n'
K("provvigione", "Dipendenti e polimorfismo", 10, "medio", "Scrivi <code>Dipendente</code> con <code>(nome, vendite)</code>, <code>paga()</code> pari al 10% delle vendite e <code>__str__</code> <code>Ada: 12.00</code>. La sottoclasse <code>Stipendiato</code> ha <code>(nome, vendite, base)</code> e paga anche la base, riusando <code>super().paga()</code>.",
  BASE_DIP + "class Stipendiato(Dipendente):\n    def __init__(self, nome, vendite, base):\n        super().__init__(nome, vendite)\n        self.base = base\n\n    def paga(self):\n        return self.base + super().paga()\n", [("", 'Dipendente("A", 100).paga()'), ("", 'Stipendiato("B", 100, 50).paga()'), ("", 'str(Stipendiato("Ada", 20, 10))')], [("", 'sum(d.paga() for d in [Dipendente("x", 10), Stipendiato("y", 0, 5)])')])
K("quadrato", "Quadrato è un rettangolo", 10, "facile", "Scrivi <code>Rettangolo</code> con <code>(b, h)</code> e <code>area()</code>, e la sottoclasse <code>Quadrato</code> con <code>(l)</code>, che chiama il costruttore del padre.",
  "class Rettangolo:\n    def __init__(self, b, h):\n        self.b, self.h = b, h\n\n    def area(self):\n        return self.b * self.h\n\n\nclass Quadrato(Rettangolo):\n    def __init__(self, l):\n        super().__init__(l, l)\n", [("", "Quadrato(3).area()"), ("", "Rettangolo(2, 5).area()"), ("", "isinstance(Quadrato(1), Rettangolo)")])
K("astratta", "Una classe astratta", 10, "medio", "Scrivi con <code>abc</code> la classe astratta <code>Forma</code> con il metodo astratto <code>area()</code> e il metodo concreto <code>doppia()</code>, e la sottoclasse <code>Cerchio</code> con <code>(r)</code> (usa 3 come π). <code>Forma()</code> deve dare errore.",
  "from abc import ABC, abstractmethod\n\n\nclass Forma(ABC):\n    @abstractmethod\n    def area(self):\n        pass\n\n    def doppia(self):\n        return self.area() * 2\n\n\nclass Cerchio(Forma):\n    def __init__(self, r):\n        self.r = r\n\n    def area(self):\n        return 3 * self.r ** 2\n", [("", "Cerchio(2).area()"), ("", "Cerchio(1).doppia()"), ("r = 0\ntry:\n    Forma()\nexcept TypeError:\n    r = 1", "r")])
K("duck", "Duck typing", 10, "facile", "Scrivi <code>coro(animali)</code>: chiama il metodo <code>verso()</code> di ogni oggetto e unisce i risultati con uno spazio. Non serve che abbiano una classe in comune.",
  'def coro(animali):\n    return " ".join(a.verso() for a in animali)\n', [("class C:\n    def verso(self):\n        return 'bau'", "coro([C()])"), ("class C:\n    def verso(self):\n        return 'bau'\nclass G:\n    def verso(self):\n        return 'miao'", "coro([C(), G()])"), ("", "coro([])")])
K("mano", "Mano eredita da Mazzo", 10, "medio", "Scrivi <code>Pila</code> con <code>(voci=None)</code>, <code>metti(x)</code>, <code>togli()</code> e <code>__len__</code>, e la sottoclasse <code>PilaLimitata</code> con <code>(massimo)</code>, in cui <code>metti</code> ignora gli elementi oltre il limite. Attenzione: niente lista come valore predefinito.",
  "class Pila:\n    def __init__(self, voci=None):\n        self.voci = voci if voci is not None else []\n\n    def metti(self, x):\n        self.voci.append(x)\n\n    def togli(self):\n        return self.voci.pop()\n\n    def __len__(self):\n        return len(self.voci)\n\n\nclass PilaLimitata(Pila):\n    def __init__(self, massimo):\n        super().__init__()\n        self.massimo = massimo\n\n    def metti(self, x):\n        if len(self) < self.massimo:\n            super().metti(x)\n", [("p = PilaLimitata(1)\np.metti(1)\np.metti(2)", "len(p)"), ("p = Pila()\np.metti(4)", "p.togli()"), ("a = Pila()\nb = Pila()\na.metti(1)", "len(b)")])

# ---------------------------------------------------------------- 11: ricorsione
F("ackermann", "La funzione di Ackermann", 11, "medio", "Scrivi <code>ack(m, n)</code>: n + 1 se m è 0; ack(m − 1, 1) se n è 0; altrimenti ack(m − 1, ack(m, n − 1)).",
  "def ack(m, n):\n    if m == 0:\n        return n + 1\n    if n == 0:\n        return ack(m - 1, 1)\n    return ack(m - 1, ack(m, n - 1))\n", [(0, 3), (1, 2), (2, 2)], [(2, 3), (3, 2)])
F("e-potenza", "È una potenza?", 11, "medio", "Scrivi <code>e_potenza(a, b)</code> in modo ricorsivo: a è una potenza di b se è divisibile per b e a / b è a sua volta una potenza di b. 1 è sempre una potenza.",
  "def e_potenza(a, b):\n    if a == 1:\n        return True\n    if a % b != 0:\n        return False\n    return e_potenza(a // b, b)\n", [(8, 2), (9, 2), (1, 5)], [(81, 3), (82, 3)])
F("potenza-veloce", "La potenza veloce", 11, "difficile", "Scrivi <code>pot(b, e)</code> in modo ricorsivo, dimezzando l'esponente quando è pari: così bastano circa log₂(e) passi.",
  "def pot(b, e):\n    if e == 0:\n        return 1\n    m = pot(b, e // 2)\n    return m * m if e % 2 == 0 else m * m * b\n", [(2, 10), (3, 0), (5, 3)], [(2, 100), (7, 1)])
F("hanoi", "La torre di Hanoi", 11, "difficile", "Scrivi <code>hanoi(n, da, a, via)</code>: la lista delle mosse, ognuna una coppia (da, a).",
  "def hanoi(n, da, a, via):\n    if n == 0:\n        return []\n    return hanoi(n - 1, da, via, a) + [(da, a)] + hanoi(n - 1, via, a, da)\n", [(1, "A", "C", "B"), (2, "A", "C", "B"), (0, "A", "C", "B")], [(3, "X", "Y", "Z")])
F("regine", "Le regine", 11, "boss", "Scrivi <code>regine(n)</code>: in quanti modi si possono mettere n regine su una scacchiera n × n senza che si attacchino. Procedi con il backtracking, riga per riga.",
  "def regine(n, righe=()):\n    r = len(righe)\n    if r == n:\n        return 1\n    tot = 0\n    for c in range(n):\n        if all(c != x and abs(c - x) != r - i for i, x in enumerate(righe)):\n            tot += regine(n, righe + (c,))\n    return tot\n", [(1,), (4,), (5,)], [(6,), (3,)])
F("permuta", "Le permutazioni", 11, "difficile", "Scrivi <code>permutazioni(s)</code>: la lista ordinata di tutte le permutazioni di una stringa con lettere diverse.",
  'def permutazioni(s):\n    if len(s) <= 1:\n        return [s]\n    r = []\n    for i in range(len(s)):\n        for p in permutazioni(s[:i] + s[i + 1:]):\n            r.append(s[i] + p)\n    return sorted(r)\n', [("ab",), ("a",), ("abc",)], [("",)])
F("cerca-bin", "La ricerca binaria ricorsiva", 11, "medio", "Scrivi <code>cerca(l, x, a=0, b=None)</code>: la posizione di x nella lista ordinata, o -1.",
  "def cerca(l, x, a=0, b=None):\n    if b is None:\n        b = len(l) - 1\n    if a > b:\n        return -1\n    m = (a + b) // 2\n    if l[m] == x:\n        return m\n    if l[m] < x:\n        return cerca(l, x, m + 1, b)\n    return cerca(l, x, a, m - 1)\n", [([1, 3, 5], 3), ([1, 3, 5], 4), ([], 1)], [([2, 4, 6, 8], 8)])

# ---------------------------------------------------------------- 12: ordinamento e ricerca
K("selezione", "Ordinamento per selezione", 12, "medio", "Scrivi <code>selezione(l)</code>: ordina la lista <b>sul posto</b>, cercando a ogni passo il minimo della parte che resta.",
  "def selezione(l):\n    for i in range(len(l)):\n        m = i\n        for j in range(i + 1, len(l)):\n            if l[j] < l[m]:\n                m = j\n        l[i], l[m] = l[m], l[i]\n", [("a = [3, 1, 2]\nselezione(a)", "a"), ("a = []\nselezione(a)", "a"), ("a = [5, 5, 1]\nselezione(a)", "a")])
K("inserimento", "Ordinamento per inserimento", 12, "medio", "Scrivi <code>inserimento(l)</code>: ordina sul posto, inserendo ogni elemento nella parte già ordinata alla sua sinistra.",
  "def inserimento(l):\n    for i in range(1, len(l)):\n        x = l[i]\n        j = i - 1\n        while j >= 0 and l[j] > x:\n            l[j + 1] = l[j]\n            j -= 1\n        l[j + 1] = x\n", [("a = [3, 1, 2]\ninserimento(a)", "a"), ("a = [1]\ninserimento(a)", "a"), ("a = [9, 8, 7, 6]\ninserimento(a)", "a")])
F("fusione", "Fondere due liste ordinate", 12, "medio", "Scrivi <code>fondi(a, b)</code>: due liste ordinate diventano una sola ordinata, senza usare <code>sort</code>. È il passo centrale del merge sort.",
  "def fondi(a, b):\n    r, i, j = [], 0, 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            r.append(a[i])\n            i += 1\n        else:\n            r.append(b[j])\n            j += 1\n    return r + a[i:] + b[j:]\n", [([1, 3], [2, 4]), ([], [1]), ([5], [])], [([1, 1], [1])])
F("merge-sort", "Merge sort", 12, "difficile", "Scrivi <code>merge_sort(l)</code>: una nuova lista ordinata, dividendo a metà e fondendo, in O(n log n).",
  "def merge_sort(l):\n    if len(l) <= 1:\n        return l[:]\n    m = len(l) // 2\n    a, b = merge_sort(l[:m]), merge_sort(l[m:])\n    r, i, j = [], 0, 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            r.append(a[i])\n            i += 1\n        else:\n            r.append(b[j])\n            j += 1\n    return r + a[i:] + b[j:]\n", [([3, 1, 2],), ([],), ([2, 2, 1],)], [([9, 8, 7, 6, 5],)])
F("quicksort", "Quicksort", 12, "difficile", "Scrivi <code>quick(l)</code>: scegli il primo elemento come perno, dividi gli altri in minori e non minori e ordina le due parti in modo ricorsivo.",
  "def quick(l):\n    if len(l) <= 1:\n        return l[:]\n    p = l[0]\n    return quick([x for x in l[1:] if x < p]) + [p] + quick([x for x in l[1:] if x >= p])\n", [([3, 1, 2],), ([],), ([1, 1],)], [([5, 4, 3, 9],)])
F("bucket", "Ordinare per conteggio", 12, "medio", "Scrivi <code>conteggio(l, m)</code>: ordina numeri fra 0 e m contando quante volte compare ognuno. Non confronta gli elementi: costa O(n + m).",
  "def conteggio(l, m):\n    c = [0] * (m + 1)\n    for x in l:\n        c[x] += 1\n    r = []\n    for v, k in enumerate(c):\n        r += [v] * k\n    return r\n", [([2, 0, 1], 2), ([], 3), ([1, 1], 1)], [([5, 3, 5], 5)])
F("bisect", "Quanti sotto la soglia", 12, "medio", "Scrivi <code>sotto(l, x)</code> con <code>bisect.bisect_left</code>: quanti elementi della lista ordinata sono minori di x, in O(log n).",
  "import bisect\n\n\ndef sotto(l, x):\n    return bisect.bisect_left(l, x)\n", [([1, 3, 5], 4), ([], 1), ([2, 2], 2)], [([1, 2], 9)])

# ---------------------------------------------------------------- 13: sfide extra
F("markov", "L'analisi di Markov", 13, "boss", "Scrivi <code>markov(testo)</code>: un dizionario che a ogni parola associa la lista delle parole che la seguono, nell'ordine in cui compaiono. L'ultima parola non ha seguiti se non compare prima.",
  "def markov(testo):\n    p = testo.split()\n    d = {}\n    for a, b in zip(p, p[1:]):\n        d.setdefault(a, []).append(b)\n    return d\n", [("a b a c",), ("uno",), ("",)], [("x y x y",)])
F("in-parole", "Un numero in parole", 13, "boss", "Scrivi <code>in_parole(n)</code> per n da 0 a 99, in italiano, come <code>ventuno</code> e <code>ventotto</code>: davanti a <i>uno</i> e <i>otto</i> la decina perde l'ultima vocale; 3 in fondo è <code>tré</code>.",
  'def in_parole(n):\n    u = "zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove".split()\n    d = "x x venti trenta quaranta cinquanta sessanta settanta ottanta novanta".split()\n    if n < 20:\n        return u[n]\n    a, b = divmod(n, 10)\n    if b == 0:\n        return d[a]\n    if b in (1, 8):\n        return d[a][:-1] + u[b]\n    return d[a] + ("tré" if b == 3 else u[b])\n', [(5,), (21,), (28,)], [(40,), (99,), (13,), (33,), (0,)])
F("poker", "Valutare una mano", 13, "boss", "Scrivi <code>mano(valori)</code>: valori è una lista di 5 numeri. Restituisci <code>poker</code>, <code>full</code>, <code>tris</code>, <code>doppia</code>, <code>coppia</code> o <code>niente</code>.",
  'from collections import Counter\n\n\ndef mano(valori):\n    c = sorted(Counter(valori).values(), reverse=True)\n    if c[0] == 4:\n        return "poker"\n    if c[:2] == [3, 2]:\n        return "full"\n    if c[0] == 3:\n        return "tris"\n    if c[:2] == [2, 2]:\n        return "doppia"\n    if c[0] == 2:\n        return "coppia"\n    return "niente"\n', [([2, 2, 2, 2, 9],), ([3, 3, 3, 5, 5],), ([1, 2, 3, 4, 5],)], [([7, 7, 1, 2, 3],), ([7, 7, 1, 1, 3],), ([4, 4, 4, 1, 2],)])
F("craps", "Il gioco di craps", 13, "boss", "Scrivi <code>craps(lanci)</code>: lanci è la lista delle somme di due dadi. Al primo lancio 7 o 11 vincono, 2, 3 o 12 perdono; altrimenti quel numero è il punto: si vince se esce di nuovo prima di un 7. Restituisci <code>vinto</code> o <code>perso</code>.",
  'def craps(lanci):\n    p = lanci[0]\n    if p in (7, 11):\n        return "vinto"\n    if p in (2, 3, 12):\n        return "perso"\n    for x in lanci[1:]:\n        if x == p:\n            return "vinto"\n        if x == 7:\n            return "perso"\n    return "perso"\n', [([7],), ([2],), ([5, 6, 5],)], [([5, 7],), ([11],), ([4, 9, 8, 4],)])
F("rotazione", "Parole che ruotano", 13, "difficile", "Scrivi <code>ruota(parola, k)</code>: sposta ogni lettera minuscola di k posizioni nell'alfabeto, tornando alla a dopo la z, con <code>ord</code> e <code>chr</code>.",
  "def ruota(parola, k):\n    return ''.join(chr((ord(c) - 97 + k) % 26 + 97) for c in parola)\n", [("ciao", 1), ("zebra", 2), ("abc", 25)], [("", 3), ("python", 13)])

# ---------------------------------------------------------------- che cosa stampa: le trappole dei libri
OO = [
    (6, "medio", "Alias", "a = [1, 2]\nb = a\nb.append(3)\nprint(a)\nprint(a is b)", "b è un altro nome della stessa lista: un alias. Le modifiche si vedono da entrambi i nomi."),
    (6, "medio", "Copia superficiale", "a = [[1], [2]]\nb = list(a)\nb[0].append(9)\nb.append([3])\nprint(a)\nprint(b)", "list(a) crea una lista nuova, ma le liste interne restano condivise."),
    (6, "medio", "Moltiplicare una lista di liste", "m = [[0]] * 3\nm[0][0] = 1\nprint(m)", "[[0]] * 3 ripete tre riferimenti alla stessa lista interna."),
    (5, "difficile", "Il default mutabile", "def f(x, l=[]):\n    l.append(x)\n    return l\nprint(f(1))\nprint(f(2))", "Il valore predefinito si crea una sola volta, quando viene definita la funzione."),
    (5, "difficile", "Closure in un ciclo", "fs = [lambda: i for i in range(3)]\nprint([f() for f in fs])", "Le lambda leggono i quando vengono chiamate, e a quel punto vale 2."),
    (5, "medio", "Generatori pigri", "def g():\n    print('via')\n    yield 1\n    print('ancora')\n    yield 2\nx = g()\nprint('prima')\nprint(next(x))\nprint(next(x))", "Il corpo di un generatore non parte finché non si chiede il primo valore."),
    (5, "medio", "Un generatore si consuma", "g = (x * 2 for x in range(3))\nprint(sum(g))\nprint(sum(g))", "Dopo averlo percorso, un generatore è vuoto."),
    (5, "medio", "global", "n = 1\ndef f():\n    global n\n    n += 1\ndef g():\n    n = 100\n    return n\nf()\ng()\nprint(n)", "Senza global, un'assegnazione crea una variabile locale."),
    (5, "medio", "Argomenti e spacchettamento", "def f(a, b=2, *c, **d):\n    print(a, b, c, d)\nf(1)\nf(1, 3, 4, 5)\nf(*[1, 2], x=3)", "*c raccoglie gli argomenti di posizione in più, **d quelli con il nome."),
    (4, "medio", "else dopo un ciclo", "for i in range(3):\n    if i == 5:\n        break\nelse:\n    print('finito')\nfor i in range(3):\n    if i == 1:\n        break\nelse:\n    print('mai')\nprint(i)", "L'else del ciclo si esegue solo se il ciclo non è uscito con break."),
    (4, "facile", "zip si ferma", "print(list(zip('abc', [1, 2])))\nprint(dict(zip('xy', [1, 2])))", "zip si ferma alla sequenza più corta."),
    (4, "facile", "enumerate", "for i, c in enumerate('ab', 1):\n    print(i, c)", "Il secondo argomento di enumerate è il numero di partenza."),
    (2, "medio", "Arrotondare", "print(round(2.5), round(3.5), round(-0.5))\nprint(round(2.675, 2))\nprint(0.1 + 0.2 == 0.3)", "round arrotonda i casi a metà verso il pari; e 2.675 in binario è un po' meno di 2.675."),
    (2, "medio", "Divisione e negativi", "print(7 // 2, -7 // 2)\nprint(7 % 3, -7 % 3)\nprint(2 ** 3 ** 2)", "// arrotonda verso il basso; il resto prende il segno del divisore; ** si calcola da destra."),
    (2, "medio", "Specifiche di formato", "x = 3.14159\nprint(f'{x:.2f}|{x:8.3f}|{x:<8.1f}|')\nprint(f'{42:05d}|{42:x}|{42:b}')", "Dopo i due punti: allineamento, larghezza, decimali, tipo."),
    (2, "facile", "f-string di controllo", "a = 5\nprint(f'{a=}')\nprint(f'{a * 2 = }')", "Con = la f-string stampa anche l'espressione: comodo per controllare i valori."),
    (2, "facile", "Slicing con il passo", "s = 'programma'\nprint(s[::2])\nprint(s[::-1])\nprint(s[1:6:2])", "Inizio, fine (esclusa), passo. Un passo negativo va all'indietro."),
    (2, "medio", "Metodi che restituiscono", "s = 'ciao'\ns.upper()\nprint(s)\nprint(s.upper().center(8, '-'))\nprint('a,b'.partition(','))", "Le stringhe non cambiano: i metodi ne creano una nuova."),
    (3, "medio", "and e or restituiscono un operando", "print(0 or 'x')\nprint(3 and 'y')\nprint('' or [] or 0)\nprint(not [])", "or dà il primo valore vero, and il primo falso; se non ci sono, l'ultimo."),
    (3, "medio", "is e ==", "a = [1]\nb = [1]\nprint(a == b)\nprint(a is b)\nprint(None is None)", "== confronta i valori, is controlla se sono lo stesso oggetto."),
    (6, "facile", "Confrontare sequenze", "print((1, 2) < (1, 3))\nprint([1, 9] < [2])\nprint('Z' < 'a')\nprint('abc' < 'abd')", "Il confronto procede elemento per elemento; il primo diverso decide."),
    (6, "medio", "Assegnazione di tupla", "a, b = 1, 2\na, b = b, a + b\nprint(a, b)\nx, *y = [1, 2, 3]\nprint(x, y)", "A destra si calcola tutto prima di assegnare."),
    (6, "medio", "sort e sorted", "a = [3, 1]\nb = a.sort()\nprint(a, b)\nc = sorted(a, reverse=True)\nprint(a, c)", "sort modifica la lista e restituisce None; sorted crea una lista nuova."),
    (7, "medio", "finally vince", "def f():\n    try:\n        return 'try'\n    finally:\n        print('finally')\nprint(f())", "finally si esegue anche quando il try esce con return."),
    (7, "medio", "Quale except", "for v in ['1', 'x', None]:\n    try:\n        print(int(v))\n    except ValueError:\n        print('valore')\n    except TypeError:\n        print('tipo')", "int('x') è un valore sbagliato, int(None) un tipo sbagliato."),
    (8, "facile", "get e setdefault", "d = {'a': 1}\nprint(d.get('b'), d.get('b', 0))\nprint(d.setdefault('c', 5))\nprint(d)", "get non cambia il dizionario, setdefault sì."),
    (8, "facile", "L'ordine dei dizionari", "d = {'b': 1, 'a': 2}\nd['c'] = 3\nd['b'] = 9\nprint(list(d))\nprint(sorted(d))", "I dizionari mantengono l'ordine di inserimento; riassegnare non sposta la chiave."),
    (8, "medio", "Operatori fra insiemi", "a = {1, 2, 3}\nb = {2, 3, 4}\nprint(sorted(a & b), sorted(a | b))\nprint(sorted(a - b), sorted(a ^ b))\nprint({1} <= a)", "& intersezione, | unione, - differenza, ^ differenza simmetrica, <= sottoinsieme."),
    (9, "medio", "Attributi di classe e di istanza", "class A:\n    n = 1\nx, y = A(), A()\nx.n = 5\nprint(x.n, y.n, A.n)\nA.n = 9\nprint(x.n, y.n)", "Assegnare da un'istanza crea un attributo di quell'istanza e nasconde quello di classe."),
    (9, "medio", "__str__ e __repr__", "class P:\n    def __repr__(self):\n        return 'R'\n    def __str__(self):\n        return 'S'\nprint(P())\nprint([P()])\nprint(f'{P()}')", "print usa __str__, le liste mostrano gli elementi con __repr__."),
    (10, "medio", "Quale metodo", "class A:\n    def f(self):\n        return 'A' + self.g()\n    def g(self):\n        return 'a'\nclass B(A):\n    def g(self):\n        return 'b'\nprint(B().f())\nprint(A().f())", "self è l'oggetto vero: anche dentro un metodo ereditato si usa il g della sottoclasse."),
    (10, "difficile", "super e l'ordine dei costruttori", "class A:\n    def __init__(self):\n        print('A')\nclass B(A):\n    def __init__(self):\n        print('B1')\n        super().__init__()\n        print('B2')\nB()", "super().__init__() chiama il costruttore del padre nel punto in cui viene scritto."),
    (11, "medio", "Il diagramma di stack", "def f(n):\n    if n == 0:\n        print('fine')\n        return\n    print('giù', n)\n    f(n - 1)\n    print('su', n)\nf(2)", "Quello che sta dopo la chiamata ricorsiva si esegue tornando indietro."),
]
for i, (ch, diff, tit, sn, sp) in enumerate(OO):
    O(f"lo{ch}-{i}", tit, ch, diff, sn, sp)

# ---------------------------------------------------------------- quiz: nozioni e debug
QQ = [
    (2, "facile", "Quale specifica di formato stampa 3.14159 con due decimali?", ["f'{x:.2f}'", "f'{x:2f}'", "f'{x:.2}'", "f'{x,2}'"], "f'{x:.2f}'", ".2 sono i decimali, f il tipo."),
    (2, "medio", "Perché 0.1 + 0.2 non è esattamente 0.3?", ["I decimali in binario sono spesso approssimati", "È un errore di Python", "Python arrotonda sempre per eccesso", "Mancano le parentesi"], "I decimali in binario sono spesso approssimati", "Per i confronti si usa math.isclose; per i soldi il modulo decimal."),
    (2, "medio", "Che cosa fa re.fullmatch rispetto a re.search?", ["Controlla che tutta la stringa corrisponda", "Trova tutte le corrispondenze", "Sostituisce il testo", "Ignora le maiuscole"], "Controlla che tutta la stringa corrisponda", "search cerca in un punto qualsiasi."),
    (2, "medio", "Che cosa significa \\d nelle espressioni regolari?", ["Una cifra", "Una lettera", "Un carattere qualsiasi", "La fine della riga"], "Una cifra", "\\w è una lettera, cifra o _; \\s è uno spazio."),
    (3, "medio", "Quale tipo di errore è scrivere una formula sbagliata, se il programma gira?", ["Di semantica", "Di sintassi", "Di runtime", "Di compilazione"], "Di semantica", "Di sintassi: non parte. Di runtime: si ferma. Di semantica: gira e dà il risultato sbagliato."),
    (3, "facile", "Quale istruzione non fa nulla, ma riempie un blocco?", ["pass", "break", "continue", "None"], "pass", "Serve dove la sintassi vuole un'istruzione."),
    (4, "medio", "Quando si esegue l'else di un for?", ["Se il ciclo finisce senza break", "Se il ciclo non parte", "Sempre", "Se c'è un'eccezione"], "Se il ciclo finisce senza break", "Serve per le ricerche: «non l'ho trovato»."),
    (5, "medio", "Che cos'è una funzione pura?", ["Non modifica nulla e dipende solo dagli argomenti", "Non ha parametri", "Ha una sola riga", "Non restituisce nulla"], "Non modifica nulla e dipende solo dagli argomenti", "Il contrario è un modificatore. Le funzioni pure sono più facili da controllare."),
    (5, "medio", "Che cosa fa yield?", ["Sospende la funzione e produce un valore", "Termina la funzione", "Stampa un valore", "Crea un thread"], "Sospende la funzione e produce un valore", "Alla chiamata di next riparte da lì."),
    (5, "medio", "Perché non si scrive def f(l=[])?", ["Il default viene creato una volta sola e condiviso", "È un errore di sintassi", "Rallenta il programma", "Le liste non sono ammesse"], "Il default viene creato una volta sola e condiviso", "Si usa None e si crea la lista dentro."),
    (5, "facile", "Che cosa raccoglie **k in def f(**k)?", ["Gli argomenti con il nome, in un dizionario", "Gli argomenti di posizione, in una tupla", "Solo due argomenti", "I valori predefiniti"], "Gli argomenti con il nome, in un dizionario", "*a raccoglie quelli di posizione in una tupla."),
    (5, "facile", "A che cosa serve una docstring?", ["A documentare, ed è leggibile con help()", "A far girare più veloce la funzione", "A nascondere il codice", "A controllare i tipi"], "A documentare, ed è leggibile con help()", "È la stringa che apre la funzione."),
    (6, "medio", "Perché collections.deque invece di una lista per una coda?", ["popleft è O(1), pop(0) è O(n)", "Occupa meno memoria sempre", "Le liste non hanno pop", "Ordina da sola"], "popleft è O(1), pop(0) è O(n)", "pop(0) deve spostare tutti gli altri elementi."),
    (6, "medio", "Che cosa copia copy.copy di una lista di liste?", ["Solo il primo livello", "Tutto, in profondità", "Niente", "Solo le liste interne"], "Solo il primo livello", "Per copiare tutto: copy.deepcopy."),
    (7, "facile", "Quale modo apre un file binario in scrittura?", ['"wb"', '"w"', '"rb"', '"bw+x"'], '"wb"', "pickle e i file binari vogliono il modo con b."),
    (7, "medio", "Quando si esegue il blocco else di un try?", ["Se nel try non c'è stata alcuna eccezione", "Se c'è stata un'eccezione", "Sempre", "Dopo finally"], "Se nel try non c'è stata alcuna eccezione", "Ci va il codice che dipende dal try, ma che non vuoi proteggere."),
    (7, "medio", "Che differenza c'è fra json e pickle?", ["json è testo interoperabile, pickle è binario e solo per Python", "Nessuna", "pickle è testo", "json salva qualsiasi oggetto"], "json è testo interoperabile, pickle è binario e solo per Python", "Non aprire mai con pickle dati di cui non ti fidi: può eseguire codice."),
    (7, "difficile", "Quale riga va chiusa sicuramente con with?", ["Quella che apre un file", "Quella che crea una lista", "Quella che definisce una funzione", "Quella che importa un modulo"], "Quella che apre un file", "with chiude il file anche se c'è un'eccezione."),
    (8, "facile", "Che cosa può essere chiave di un dizionario?", ["Un oggetto immutabile, come una tupla", "Una lista", "Un dizionario", "Un insieme"], "Un oggetto immutabile, come una tupla", "Le chiavi devono essere hashabili."),
    (8, "medio", "Quanto costa in media cercare una chiave in un dizionario?", ["O(1)", "O(n)", "O(log n)", "O(n²)"], "O(1)", "I dizionari usano una tabella hash."),
    (8, "medio", "Che cos'è la memoizzazione?", ["Salvare i risultati già calcolati", "Ordinare un dizionario", "Svuotare la memoria", "Copiare una funzione"], "Salvare i risultati già calcolati", "Trasforma Fibonacci ricorsivo da esponenziale a lineare."),
    (9, "medio", "Che cosa fa @property?", ["Fa leggere un metodo come se fosse un attributo", "Rende privata la classe", "Crea una copia", "Rende statico il metodo"], "Fa leggere un metodo come se fosse un attributo", "Con @x.setter si controlla anche l'assegnazione."),
    (9, "medio", "Che differenza c'è fra @classmethod e @staticmethod?", ["Il primo riceve la classe, il secondo niente", "Nessuna", "Il secondo riceve l'istanza", "Il primo non ha parametri"], "Il primo riceve la classe, il secondo niente", "I classmethod si usano come costruttori alternativi."),
    (9, "medio", "Quale metodo speciale permette di scrivere a + b?", ["__add__", "__plus__", "__sum__", "__sommare__"], "__add__", "È l'overload degli operatori."),
    (9, "facile", "Che cosa scrive per te @dataclass?", ["__init__, __repr__ ed __eq__", "Solo __str__", "I metodi get e set", "Nulla"], "__init__, __repr__ ed __eq__", "Basta elencare i campi con il tipo."),
    (10, "medio", "Che cos'è il duck typing?", ["Conta che l'oggetto abbia il metodo, non la sua classe", "Una forma di ereditarietà multipla", "Un controllo dei tipi", "Una classe astratta"], "Conta che l'oggetto abbia il metodo, non la sua classe", "«Se cammina come un'anatra…»"),
    (10, "medio", "Quando conviene la composizione invece dell'ereditarietà?", ["Se A ha un B, ma A non è un B", "Sempre", "Mai", "Solo con le classi astratte"], "Se A ha un B, ma A non è un B", "Un'auto ha un motore: non è un motore."),
    (11, "facile", "Che cosa succede senza caso base?", ["RecursionError", "La funzione restituisce 0", "SyntaxError", "Ritorna None"], "RecursionError", "Python limita la profondità delle chiamate."),
    (12, "medio", "Quanto costa la ricerca binaria?", ["O(log n)", "O(n)", "O(1)", "O(n log n)"], "O(log n)", "A ogni passo si dimezza ciò che resta."),
    (12, "medio", "Qual è il costo del merge sort nel caso peggiore?", ["O(n log n)", "O(n²)", "O(n)", "O(log n)"], "O(n log n)", "Quicksort può arrivare a O(n²); selezione e inserimento sono O(n²)."),
    (12, "difficile", "Cosa vuol dire che sorted è stabile?", ["Gli elementi con chiave uguale restano nell'ordine di prima", "Non può fallire", "Non usa memoria", "Ordina solo numeri"], "Gli elementi con chiave uguale restano nell'ordine di prima", "Permette di ordinare in più passate."),
    (6, "medio", "Quale operazione su una lista è O(n)?", ["x in l", "l[i]", "l.append(x)", "len(l)"], "x in l", "Deve scorrere gli elementi; su un insieme è O(1)."),
    (3, "medio", "Come si cerca un bug meglio che a tentativi?", ["Si riduce il caso e si controllano i valori con print o assert", "Si riscrive tutto", "Si aggiungono commenti", "Si cambia nome alle variabili"], "Si riduce il caso e si controllano i valori con print o assert", "Parti dal caso più piccolo che sbaglia."),
    (5, "medio", "Che cosa fa assert x > 0?", ["Solleva AssertionError se la condizione è falsa", "Stampa x", "Converte x", "Chiede un input"], "Solleva AssertionError se la condizione è falsa", "Serve per controllare ciò che dovrebbe essere sempre vero."),
]
for i, (ch, diff, q, opts, ans, exp) in enumerate(QQ):
    Q(f"lq{ch}-{i}", "Domanda", ch, diff, q, opts, ans, exp)

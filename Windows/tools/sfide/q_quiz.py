# Quiz a risposta multipla. La risposta giusta è calcolata eseguendo lo snippet (output_of),
# i distrattori sono le risposte di snippet "sbagliati di poco" o errori tipici.
from build import Q, output_of, rng

COSA = "Che cosa stampa il seguente frammento di codice?"
N = {}


def nid(prefix):
    N[prefix] = N.get(prefix, 0) + 1
    return f"q-{prefix}-{N[prefix]:02}"


def vis(s):
    return s if s != "" else "(niente: stampa una riga vuota)"


def stampa(prefix, title, ch, diff, snippet, distr_snippets=(), distr=(), explain="", question=COSA):
    """Quiz «cosa stampa»: opzioni = output vero + output degli snippet alternativi + distrattori fissi."""
    giusta = vis(output_of(snippet))
    opts = [giusta]
    for d in list(distr_snippets):
        o = vis(output_of(d))
        if o not in opts:
            opts.append(o)
    for d in distr:
        if str(d) not in opts:
            opts.append(str(d))
    if len(opts) < 3:
        for extra in ("Errore: TypeError", "Errore: IndexError", "None"):
            if extra not in opts:
                opts.append(extra)
            if len(opts) >= 3:
                break
    Q(nid(prefix), title, ch, diff, question, opts[:4], giusta, explain, snippet=snippet)


# ================================================================ capitolo 2: stringhe e numeri
r = rng("quiz-slice")
PAROLE = ["Colosseo", "Anfiteatro", "programma", "Sapienza", "fondamenti", "PYTHONLE", "informatica", "esercizio", "laboratorio", "ricorsione"]
FORME = [
    lambda a, b, k: (f"[{a}:{b}]", [f"[{a}:{b + 1}]", f"[{a + 1}:{b}]", f"[{a - 1}:{b - 1}]"]),
    lambda a, b, k: (f"[{a}:]", [f"[{a + 1}:]", f"[:{a}]", f"[{a - 1}:]"]),
    lambda a, b, k: (f"[:{b}]", [f"[:{b + 1}]", f"[{b}:]", f"[:{b - 1}]"]),
    lambda a, b, k: (f"[::{k}]", [f"[1::{k}]", f"[::{k + 1}]", f"[::-{k}]"]),
    lambda a, b, k: ("[::-1]", ["[::1]", "[-1:]", "[:-1]"]),
    lambda a, b, k: (f"[-{a}:]", [f"[:-{a}]", f"[-{a + 1}:]", f"[{a}:]"]),
    lambda a, b, k: (f"[{a}:{b}:{k}]", [f"[{a}:{b}]", f"[{a + 1}:{b}:{k}]", f"[{a}:{b + 1}:{k}]"]),
    lambda a, b, k: (f"[{b}:{a}:-1]", [f"[{a}:{b}]", f"[{a}:{b}][::-1]", f"[{b}:{a}]"]),
    lambda a, b, k: (f"[-{a}]", [f"[{a}]", f"[-{a + 1}]", f"[{a - 1}]"]),
]
for i in range(36):
    w = PAROLE[i % len(PAROLE)]
    a, b, k = r.randint(1, 3), r.randint(4, len(w) - 1), r.randint(2, 3)
    expr, alt = FORME[i % len(FORME)](a, b, k)
    stampa("slice", "Slicing", 2, "facile" if i % 3 else "medio", f"s = {w!r}\nprint(s{expr})", [f"s = {w!r}\nprint(s{x})" for x in alt],
           explain=f"Lo slicing <code>s[inizio:fine:passo]</code> prende i caratteri da <code>inizio</code> (incluso) a <code>fine</code> (escluso). Qui <code>s{expr}</code> dà il risultato indicato.")

METODI = [
    ("s.replace(s[-1], s[3:4:2])", ["s.replace(s[-1], s[3])[:-1]", "s.replace(s[3], s[-1])", "s"], "<code>replace</code> sostituisce <b>tutte</b> le occorrenze del primo argomento con il secondo."),
    ("s.find('o')", ["s.index('o') + 1", "s.count('o')", "s.rfind('o')"], "<code>find</code> restituisce l'indice della prima occorrenza (da 0), oppure -1."),
    ("s.find('z')", ["s.count('o')", "len(s)", "0"], "<code>find</code> restituisce -1 se la sottostringa non c'è (<code>index</code> invece solleverebbe un errore)."),
    ("s.count('o')", ["s.find('o')", "s.count('O')", "len(s.split('o'))"], "<code>count</code> conta le occorrenze non sovrapposte."),
    ("s.upper()[2]", ["s[2]", "s.upper()[3]", "s.lower()[2]"], "<code>upper()</code> restituisce una nuova stringa tutta maiuscola; poi si prende l'indice 2."),
    ("s.split('o')", ["s.split()", "s.split('o', 1)", "list(s)"], "<code>split(sep)</code> divide la stringa in una lista; i separatori spariscono e possono restare stringhe vuote."),
    ("'-'.join(s[:3])", ["'-'.join([s[:3]])", "s[:3] + '-'", "'-'.join(s[:4])"], "<code>join</code> unisce gli elementi di un iterabile (qui i caratteri) mettendo il separatore <b>in mezzo</b>."),
    ("s.capitalize()", ["s.title()", "s.upper()", "s"], "<code>capitalize</code> rende maiuscola solo la prima lettera e minuscole tutte le altre."),
    ("s.startswith(s[1:3])", ["s.endswith(s[-2:])", "s[1:3] in s", "s.startswith(s[0])"], "<code>startswith</code> controlla solo l'inizio della stringa."),
    ("len(s.strip('o'))", ["len(s)", "len(s.replace('o', ''))", "len(s.strip())"], "<code>strip(c)</code> toglie i caratteri <code>c</code> solo all'<b>inizio e alla fine</b>, non in mezzo."),
]
SM = ["Colosseo", "ottobre", "monopolio", "romanzo", "oroscopo"]
for i in range(30):
    expr, alt, spieg = METODI[i % len(METODI)]
    w = SM[(i * 3) % len(SM)]
    stampa("metodi", "Metodi delle stringhe", 2, "facile" if i % 2 else "medio", f"s = {w!r}\nprint({expr})", [f"s = {w!r}\nprint({x})" for x in alt], explain=spieg)

ARIT = [
    ("{a} // {b}", ["{a} / {b}", "{a} % {b}", "-({a} // -{b})"], "<code>//</code> è la divisione intera: arrotonda verso meno infinito."),
    ("-{a} // {b}", ["-({a} // {b})", "{a} // {b}", "-{a} / {b}"], "Con un numeratore negativo, <code>//</code> arrotonda verso meno infinito, non verso lo zero."),
    ("{a} % {b}", ["{a} // {b}", "{b} % {a}", "-{a} % {b}"], "<code>%</code> è il resto della divisione intera."),
    ("-{a} % {b}", ["{a} % {b}", "-({a} % {b})", "{a} % -{b}"], "In Python il resto ha il segno del divisore: <code>-a % b</code> è sempre tra 0 e b-1."),
    ("{a} / {b}", ["{a} // {b}", "round({a} / {b})", "{b} / {a}"], "<code>/</code> restituisce sempre un float."),
    ("2 + {a} * {b} ** 2", ["(2 + {a}) * {b} ** 2", "2 + ({a} * {b}) ** 2", "2 + {a} * {b} * 2"], "Precedenze: prima <code>**</code>, poi <code>*</code>, poi <code>+</code>."),
    ("int({a}.9)", ["round({a}.9)", "{a} + 1", "float({a})"], "<code>int</code> su un float tronca la parte decimale (non arrotonda)."),
    ("round({a}.5)", ["int({a}.5)", "{a} + 1", "{a}.5"], "<code>round</code> arrotonda alla pari quando è esattamente a metà (arrotondamento bancario)."),
    ("'{a}' * {b}", ["{a} * {b}", "'{a}{b}'", "str({a} * {b})"], "Una stringa moltiplicata per un intero viene ripetuta."),
    ("'{a}' + '{b}'", ["{a} + {b}", "'{a}' * {b}", "int('{a}') + {b}"], "<code>+</code> tra stringhe le concatena."),
    ("'{a}' + {b}", ["{a} + {b}", "'{a}' + '{b}'", "str({a}) * 2"], "Non si può sommare una stringa e un intero: <code>TypeError</code>."),
    ("{a} ** -1", ["{a} * -1", "-{a}", "1 // {a}"], "Un esponente negativo dà il reciproco, sempre come float."),
    ("True + True + {a}", ["'True' * 2", "{a}", "True"], "<code>True</code> vale 1 nelle operazioni aritmetiche."),
    ("0.1 + 0.2 == 0.3", ["0.1 + 0.2 > 0.3 and False", "round(0.1 + 0.2, 1) == 0.3", "1 == 1.0"], "I float non sono esatti: 0.1 + 0.2 vale 0.30000000000000004."),
]
for i in range(28):
    a, b = r.randint(7, 23), r.randint(2, 6)
    expr, alt, spieg = ARIT[i % len(ARIT)]
    stampa("aritmetica", "Operatori numerici", 2, "facile" if i % 3 else "medio", f"print({expr.format(a=a, b=b)})",
           [f"print({x.format(a=a, b=b)})" for x in alt], explain=spieg)

# ================================================================ capitolo 3: decisioni
BOOL = [
    ("print({x} or {y})", ["print({y} or {x})", "print(bool({x} or {y}))", "print({x} and {y})"], "<code>or</code> restituisce il primo operando 'vero', oppure l'ultimo: non per forza un booleano."),
    ("print({x} and {y})", ["print({y} and {x})", "print(bool({x} and {y}))", "print({x} or {y})"], "<code>and</code> restituisce il primo operando 'falso', oppure l'ultimo."),
    ("print(not {x} == {y})", ["print(not ({x} == {y}) == False)", "print({x} == {y})", "print(not {x})"], "<code>not</code> ha precedenza più bassa di <code>==</code>: si legge <code>not ({x} == {y})</code>."),
    ("x = {n}\nprint(1 < x < 10)", ["x = {n}\nprint((1 < x) < 10 and x > 10)", "x = {n}\nprint(x > 10)", "print(None)"], "I confronti concatenati valgono come <code>1 &lt; x and x &lt; 10</code>."),
]
VALS = [("0", "'ciao'"), ("''", "5"), ("[]", "None"), ("3", "0"), ("'a'", "'b'"), ("None", "[]"), ("0.0", "-1")]
for i in range(16):
    x, y = VALS[i % len(VALS)]
    tpl, alt, spieg = BOOL[i % len(BOOL)]
    n = r.choice([0, 5, 10, 12])
    stampa("booleani", "Operatori booleani", 3, "medio", tpl.format(x=x, y=y, n=n), [t.format(x=x, y=y, n=n) for t in alt], explain=spieg)

for i in range(14):
    d = r.randint(-30, 30)
    a, b = sorted(r.sample(range(-20, 21), 2))
    snippet = f"d = {d}\nif d > {b}:\n    print('A')\nelif d > {a}:\n    print('B')\nelif d == {d}:\n    print('C')\nelse:\n    print('D')"
    stampa("ifelif", "Quale ramo?", 3, "facile", snippet, distr=["A", "B", "C", "D", "A\nB"],
           explain="In una catena <code>if/elif/else</code> viene eseguito <b>solo il primo</b> ramo la cui condizione è vera.")

for i in range(10):
    d = r.randint(-5, 5)
    snippet = f"d = {d}\nif d >= 0:\n    print('non negativo')\nif d == 0:\n    print('zero')\nelse:\n    print('diverso da zero')"
    stampa("ifif", "if separati", 3, "medio", snippet, distr=["non negativo", "zero", "diverso da zero", "non negativo\nzero", "non negativo\ndiverso da zero"],
           explain="Due <code>if</code> separati vengono valutati entrambi; l'<code>else</code> appartiene solo al secondo.")

# ================================================================ capitolo 4: cicli
for i in range(16):
    a, b, c = r.randint(-3, 5), r.randint(6, 15), r.choice([1, 2, 3, -1])
    if c < 0:
        a, b = b, a
    stampa("range", "range", 4, "facile", f"print(list(range({a}, {b}, {c})))",
           [f"print(list(range({a}, {b + (1 if c > 0 else -1)}, {c})))", f"print(list(range({a + (1 if c > 0 else -1)}, {b}, {c})))", f"print(list(range({a}, {b})))"],
           explain="<code>range(inizio, fine, passo)</code> parte da <code>inizio</code> e si ferma <b>prima</b> di raggiungere <code>fine</code>.")

for i in range(14):
    n, k = r.randint(3, 9), r.randint(2, 4)
    snippet = f"conta = 0\nfor i in range({n}):\n    for j in range(i, {n}):\n        if (i + j) % {k} == 0:\n            conta += 1\nprint(conta)"
    stampa("cicli", "Cicli annidati", 4, "medio", snippet,
           [snippet.replace(f"range(i, {n})", f"range({n})"), snippet.replace(f"range(i, {n})", f"range(i + 1, {n})"), snippet.replace("conta += 1", "conta += i")],
           explain="Il ciclo interno parte da <code>i</code>: conviene enumerare a mano le coppie (i, j) o contare per ogni valore di i.")

for i in range(14):
    n, s, b = r.randint(5, 12), r.randint(2, 4), r.randint(3, 9)
    snippet = f"for x in range({n}):\n    if x % {s} == 0:\n        continue\n    if x > {b}:\n        break\n    print(x, end=' ')"
    stampa("break", "break e continue", 4, "medio", snippet,
           [snippet.replace("continue", "pass"), snippet.replace("break", "continue"), snippet.replace(f"x > {b}", f"x >= {b}")],
           explain="<code>continue</code> salta al prossimo giro; <code>break</code> esce dal ciclo.")

for i in range(10):
    n = r.randint(10, 60)
    snippet = f"n = {n}\npassi = 0\nwhile n > 1:\n    n = n // 2\n    passi += 1\nprint(passi, n)"
    stampa("while", "Ciclo while", 4, "facile", snippet, [snippet.replace("n > 1", "n > 0"), snippet.replace("n // 2", "n - 2"), snippet.replace("print(passi, n)", "print(passi + 1, n)")],
           explain="Conviene simulare a mano i valori di <code>n</code> e <code>passi</code> a ogni giro.")

for i in range(6):
    t = r.randint(2, 9)
    snippet = f"for x in [1, 3, 5, 7]:\n    if x == {t}:\n        print('trovato')\n        break\nelse:\n    print('non trovato')"
    stampa("forelse", "for … else", 4, "difficile", snippet, distr=["trovato", "non trovato", "trovato\nnon trovato"],
           explain="L'<code>else</code> di un <code>for</code> viene eseguito solo se il ciclo finisce <b>senza</b> <code>break</code>.")

# ================================================================ capitolo 5: funzioni
FUN = [
    ("def aggiungi(x, l=[]):\n    l.append(x)\n    return l\n\naggiungi(1)\nprint(aggiungi({a}))", ["print([{a}])", "print([1])", "print([1, 1])"],
     "Il valore di default <code>[]</code> viene creato <b>una volta sola</b>, quando si definisce la funzione: le chiamate successive condividono la stessa lista."),
    ("def f(x):\n    x = x + {a}\n\ny = 1\nf(y)\nprint(y)", ["print(1 + {a})", "print(None)", "print({a})"],
     "Assegnare un parametro dentro la funzione non cambia la variabile del chiamante."),
    ("def f(l):\n    l.append({a})\n\nm = [1]\nf(m)\nprint(m)", ["print([1])", "print([{a}])", "print(None)"],
     "Una lista passata a una funzione è lo <b>stesso oggetto</b>: <code>append</code> modifica anche quella del chiamante."),
    ("def f(n):\n    if n > {a}:\n        return 'grande'\n\nprint(f({a}))", ["print('grande')", "print('')", "print(False)"],
     "Se l'esecuzione arriva alla fine della funzione senza <code>return</code>, la funzione restituisce <code>None</code>."),
    ("x = {a}\ndef f():\n    x = 0\n    return x\n\nf()\nprint(x)", ["print(0)", "print(None)", "print(x + 1 if False else 'Errore: UnboundLocalError')"],
     "<code>x = 0</code> dentro la funzione crea una variabile <b>locale</b>: quella globale non cambia."),
    ("x = {a}\ndef f():\n    print(x)\n    x = 1\n\nf()", ["print({a})", "print(1)", "print(None)"],
     "Siccome <code>x</code> è assegnata dentro <code>f</code>, è locale in tutta la funzione: leggerla prima dell'assegnamento dà <code>UnboundLocalError</code>."),
    ("def f(a, b={a}, *c):\n    return a + b + len(c)\n\nprint(f(1), f(1, 2, 3, 4))", ["print(1 + {a}, 1 + 2)", "print(1, 10)", "print(1 + {a}, 10)"],
     "<code>*c</code> raccoglie in una tupla gli argomenti posizionali in più."),
    ("f = lambda x, y={a}: x * y\nprint(f(2), f(2, 3))", ["print(2, 6)", "print(2 * {a}, 2 * {a})", "print({a}, 3)"],
     "Anche le lambda accettano parametri con valore di default."),
    ("def esterna():\n    k = {a}\n    def interna(x):\n        return x + k\n    return interna\n\ng = esterna()\nprint(g(1))", ["print(1)", "print({a})", "print(None)"],
     "La funzione interna 'ricorda' le variabili della funzione in cui è stata creata (chiusura)."),
    ("def f(x):\n    return x * 2\n\nl = list(map(f, [1, {a}]))\nprint(l)", ["print([1, {a}])", "print([2, {a}])", "print(map)"],
     "<code>map(f, l)</code> applica <code>f</code> a ogni elemento; <code>list</code> raccoglie i risultati."),
]
for i in range(30):
    tpl, alt, spieg = FUN[i % len(FUN)]
    a = r.randint(2, 9)
    stampa("funzioni", "Funzioni", 5, "medio" if i % 3 else "difficile", tpl.format(a=a), [x.format(a=a) for x in alt], explain=spieg)

# ================================================================ capitolo 6: liste e tuple
LIS = [
    ("a = [1, 2, {a}]\nb = a\nb.append(4)\nprint(a)", ["print([1, 2, {a}])", "print([1, 2, {a}, 4, 4])", "print([4])"], "<code>b = a</code> non copia la lista: <code>a</code> e <code>b</code> sono due nomi per lo stesso oggetto."),
    ("a = [1, 2, {a}]\nb = a[:]\nb.append(4)\nprint(a)", ["print([1, 2, {a}, 4])", "print([4])", "print([])"], "<code>a[:]</code> crea una copia: modificare <code>b</code> non cambia <code>a</code>."),
    ("l = [{a}, 1, 2]\nx = l.sort()\nprint(x)", ["print([1, 2, {a}])", "print([{a}, 1, 2])", "print(sorted(l))"], "<code>sort()</code> ordina la lista sul posto e restituisce <code>None</code>."),
    ("l = [1, 2]\nl.append([3, {a}])\nprint(len(l))", ["print(4)", "print(2)", "print(5)"], "<code>append</code> aggiunge un singolo elemento (anche se è una lista); <code>extend</code> aggiungerebbe gli elementi uno per uno."),
    ("l = [1, 2]\nl.extend([3, {a}])\nprint(len(l))", ["print(3)", "print(2)", "print(1)"], "<code>extend</code> aggiunge in fondo tutti gli elementi dell'iterabile."),
    ("m = [[0] * 2] * 2\nm[0][0] = {a}\nprint(m)", ["print([[{a}, 0], [0, 0]])", "print([[{a}, {a}], [0, 0]])", "print([[0, 0], [0, 0]])"], "<code>[riga] * 2</code> ripete <b>la stessa</b> lista interna: modificarne una le cambia tutte e due."),
    ("l = [{a}, 7, {a}, 9]\nl.remove({a})\nprint(l)", ["print([7, 9])", "print([7, {a}, 9, {a}])", "print([{a}, 7, 9])"], "<code>remove(x)</code> toglie solo la <b>prima</b> occorrenza di <code>x</code>."),
    ("l = [5, 6, 7]\nx = l.pop()\nprint(x, l)", ["print(5, [6, 7])", "print(7, [5, 6, 7])", "print(None, [5, 6])"], "<code>pop()</code> senza argomenti toglie e restituisce l'<b>ultimo</b> elemento."),
    ("l = [1, 2, 3]\nl.insert({a}, 'x')\nprint(l)", ["print([1, 'x', 2, 3])", "print([1, 2, 3, 'x'])", "print(['x', 1, 2, 3])"], "<code>insert(i, x)</code> inserisce <code>x</code> prima della posizione <code>i</code>; se <code>i</code> supera la lunghezza, lo mette in fondo."),
    ("t = (1, 2, {a})\nt[0] = 5\nprint(t)", ["print((5, 2, {a}))", "print((1, 2, {a}))", "print([5, 2, {a}])"], "Le tuple sono <b>immutabili</b>: assegnare un elemento solleva <code>TypeError</code>."),
    ("t = ({a})\nprint(type(t).__name__)", ["print('tuple')", "print('list')", "print('str')"], "Le parentesi da sole non creano una tupla: per una tupla di un elemento serve la virgola, <code>({a},)</code>."),
    ("a, *b, c = [1, 2, 3, {a}]\nprint(b)", ["print([2, 3, {a}])", "print(2)", "print([1, 2])"], "Con <code>*b</code> nello spacchettamento, <code>b</code> raccoglie in una lista gli elementi 'di mezzo'."),
    ("l = [3, 1, {a}]\nprint(sorted(l), l)", ["print(sorted(l), sorted(l))", "print(l, l)", "print(None, l)"], "<code>sorted</code> restituisce una <b>nuova</b> lista ordinata e lascia intatta l'originale."),
    ("l = list(range({a}))\nprint(l[-1], l[{a} // 2:])", ["print(l[0], l[{a} // 2:])", "print({a}, l[{a} // 2:])", "print(l[-1], l[:{a} // 2])"], "<code>range(n)</code> va da 0 a n-1."),
    ("l = [10, 20, 30]\nfor i, x in enumerate(l, {a}):\n    pass\nprint(i, x)", ["print(2, 30)", "print({a}, 10)", "print(3, 30)"], "Il secondo argomento di <code>enumerate</code> è il valore da cui parte il contatore."),
    ("print(list(zip([1, 2, 3], 'ab' + 'c' * {a})))", ["print([(1, 'a'), (2, 'b'), (3, 'c'), (None, 'c')])", "print([1, 'a', 2, 'b', 3, 'c'])", "print([(1, 2, 3), ('a', 'b', 'c')])"], "<code>zip</code> si ferma al più corto degli iterabili."),
    ("l = [1, 2, 3, 4, 5, 6]\nprint(l[{a} % 3::2])", ["print(l[::2])", "print(l[1::2])", "print(l[{a} % 3:2])"], "Lo slicing funziona sulle liste esattamente come sulle stringhe."),
    ("l = [[1, 2], [3, {a}]]\nprint(len(l), l[1][-1])", ["print(4, {a})", "print(2, 3)", "print(2, [3, {a}])"], "<code>len</code> conta solo gli elementi del primo livello."),
    ("l = [1, 2, 3]\nprint(l * 2, l + [{a}])", ["print([2, 4, 6], [1, 2, 3, {a}])", "print([1, 2, 3, 1, 2, 3], [1 + {a}, 2 + {a}, 3 + {a}])", "print([2, 4, 6], [{a}])"], "<code>*</code> ripete la lista, <code>+</code> concatena: nessuna operazione elemento per elemento."),
    ("l = [1, 2, 3, 4]\nfor x in l:\n    if x % 2 == 0:\n        l.remove(x)\nprint(l, {a})", ["print([1, 3], {a})", "print([1, 2, 3, 4], {a})", "print([2, 4], {a})"], "Togliere elementi dalla lista mentre la si scorre con <code>for</code> può far saltare elementi: è da evitare."),
]
for i in range(44):
    tpl, alt, spieg = LIS[i % len(LIS)]
    a = r.randint(3, 8)
    stampa("liste", "Liste e tuple", 6, "facile" if i % 3 == 0 else "medio", tpl.format(a=a), [x.format(a=a) for x in alt], explain=spieg)

# ================================================================ capitolo 7: eccezioni
ERR = [("int('{w}')", "ValueError"), ("{a} / 0", "ZeroDivisionError"), ("[1, 2, 3][{a}]", "IndexError"), ("{{'x': 1}}['{w}']", "KeyError"),
       ("'{w}' + {a}", "TypeError"), ("{w}_{a} + 1", "NameError"), ("None.{w}", "AttributeError"), ("open('non_esiste_{a}.txt')", "FileNotFoundError"),
       ("len({a})", "TypeError"), ("[].pop()", "IndexError"), ("'abc'.index('{w}')", "ValueError"), ("int(None)", "TypeError")]
TUTTE = ["ValueError", "TypeError", "IndexError", "KeyError", "NameError", "ZeroDivisionError", "AttributeError", "FileNotFoundError"]
for i in range(24):
    expr, exc = ERR[i % len(ERR)]
    a, w = r.randint(3, 9), r.choice(["abc", "xyz", "ciao", "z"])
    e = expr.format(a=a, w=w)
    assert output_of(e) == "Errore: " + exc, (e, output_of(e))
    altre = [x for x in TUTTE if x != exc]
    r.shuffle(altre)
    Q(nid("eccezioni"), "Quale eccezione?", 7, "facile", "Quale eccezione solleva questa istruzione?", [exc] + altre[:3], exc,
      f"<code>{e}</code> solleva <code>{exc}</code>.", snippet=e)

FLOW = [
    "try:\n    x = int('{v}')\n    print('A')\nexcept ValueError:\n    print('B')\nelse:\n    print('C')\nfinally:\n    print('D')",
    "def f():\n    try:\n        return {v!r}\n    finally:\n        print('fine')\n\nprint(f())",
    "try:\n    l = [1, 2]\n    print(l[{n}])\nexcept IndexError:\n    print('indice')\nexcept Exception:\n    print('altro')",
    "try:\n    d = {{'a': 1}}\n    print(d[{v!r}])\nexcept KeyError as e:\n    print('manca', e)",
    "for x in ['1', '{v}', '3']:\n    try:\n        print(int(x) * 2, end=' ')\n    except ValueError:\n        print('?', end=' ')",
]
for i in range(15):
    v = r.choice(["7", "sette", "a", "42"])
    n = r.choice([0, 1, 2, 5])
    tpl = FLOW[i % len(FLOW)]
    snippet = tpl.format(v=v, n=n)
    alt = [snippet.replace("finally", "except Exception") if "finally" in snippet else snippet.replace("except", "except NameError and", 0),
           snippet.replace("print('A')", "print('A')\n    print('C')") if "'A'" in snippet else snippet.replace("end=' '", "end=''")]
    stampa("try", "try / except / finally", 7, "medio", snippet, alt, distr=["A\nC\nD", "B\nD", "A\nD", "fine"],
           explain="Il blocco <code>else</code> gira solo se non ci sono eccezioni; <code>finally</code> gira <b>sempre</b>, anche dopo un <code>return</code>.")

TEORIA_FILE = [
    ("Che cosa succede aprendo con <code>open('dati.txt', 'w')</code> un file che esiste già?", "Il contenuto viene cancellato e si riparte da un file vuoto",
     ["Si scrive in fondo al contenuto esistente", "Viene sollevato FileExistsError", "Il file viene aperto in sola lettura"], "La modalità <code>'w'</code> tronca il file; per aggiungere in fondo si usa <code>'a'</code>."),
    ("Che cosa succede aprendo con <code>open('nuovo.txt', 'r')</code> un file che non esiste?", "Viene sollevato FileNotFoundError",
     ["Viene creato un file vuoto", "open restituisce None", "Si legge una stringa vuota"], "In lettura il file deve esistere."),
    ("Che cosa contiene ogni elemento della lista restituita da <code>f.readlines()</code>?", "Una riga del file, compreso il carattere di a capo finale (tranne forse l'ultima)",
     ["Una riga del file senza a capo", "Una parola del file", "Un carattere del file"], "<code>readlines</code> mantiene i <code>'\\n'</code>; per toglierli si usa <code>rstrip('\\n')</code> o <code>read().splitlines()</code>."),
    ("Perché si usa <code>with open(...) as f:</code>?", "Perché il file viene chiuso automaticamente alla fine del blocco, anche in caso di eccezione",
     ["Perché è l'unico modo di leggere un file", "Perché rende la lettura più veloce", "Perché permette di aprire due file insieme"], "Il context manager chiude il file in ogni caso."),
    ("Che cosa restituisce <code>f.read()</code> chiamato una seconda volta sullo stesso file aperto?", "Una stringa vuota, perché la lettura è già arrivata alla fine",
     ["Di nuovo tutto il contenuto", "None", "Solleva EOFError"], "Il file ha una posizione corrente: dopo aver letto tutto, <code>read()</code> restituisce <code>''</code>."),
    ("Quale istruzione aggiunge una riga in fondo a un file senza cancellarne il contenuto?", "open('f.txt', 'a').write('riga\\n')",
     ["open('f.txt', 'w').write('riga\\n')", "open('f.txt', 'r').write('riga\\n')", "open('f.txt').append('riga\\n')"], "La modalità <code>'a'</code> (append) scrive in fondo."),
    ("Quale blocco viene eseguito <b>sempre</b>, sia che si verifichi un'eccezione sia che non si verifichi?", "finally", ["else", "except", "with"],
     "<code>finally</code> serve per le operazioni di pulizia."),
    ("Quale istruzione rilancia l'eccezione che si sta gestendo dentro un <code>except</code>?", "raise", ["return", "throw", "except again"],
     "Un <code>raise</code> senza argomenti dentro un <code>except</code> rilancia l'eccezione corrente."),
]
for q, giusta, sb, spieg in TEORIA_FILE:
    Q(nid("file-teoria"), "File ed eccezioni", 7, "facile", q, [giusta] + sb, giusta, spieg)

# ================================================================ capitolo 8: insiemi e dizionari
DIC = [
    ("d = {{'a': 1, 'b': 2}}\nprint(d.get('c', {a}), d.get('a', {a}))", ["print(None, 1)", "print({a}, {a})", "print('c', 1)"], "<code>get(k, default)</code> restituisce il default solo se la chiave manca."),
    ("d = {{'a': 1}}\nprint(d['b'])", ["print(None)", "print(0)", "print('b')"], "Accedere con <code>[]</code> a una chiave che non esiste solleva <code>KeyError</code>."),
    ("d = {{'x': 1, 'y': 2, 'x': {a}}}\nprint(len(d), d['x'])", ["print(3, 1)", "print(2, 1)", "print(3, {a})"], "Le chiavi sono uniche: la seconda <code>'x'</code> sovrascrive la prima."),
    ("d = {{1: 'uno', 2: 'due', 0.5: 'mezzo'}}\nprint(d.get(1/2, 'niente'))", ["print('niente')", "print(None)", "print('uno')"], "<code>1/2</code> vale <code>0.5</code>, che è una chiave del dizionario."),
    ("d = {{'a': 1, 'b': 2}}\nprint('a' in d, 1 in d)", ["print(True, True)", "print(False, True)", "print(True, None)"], "L'operatore <code>in</code> su un dizionario controlla le <b>chiavi</b>, non i valori."),
    ("d = {{}}\nfor c in 'banana'[:{a}]:\n    d[c] = d.get(c, 0) + 1\nprint(d)", ["print({{'b': 1, 'a': 3, 'n': 2}})", "print({{'b': 1}})", "print({{'a': 1, 'n': 1, 'b': 1}})"], "Il dizionario mantiene l'ordine di inserimento delle chiavi."),
    ("s = set('mississippi'[:{a}])\nprint(len(s))", ["print({a})", "print(4)", "print(1)"], "Un insieme contiene ogni elemento una sola volta."),
    ("a = {{1, 2, 3}}\nb = {{3, 4, {a}}}\nprint(sorted(a | b), sorted(a & b))", ["print(sorted(a & b), sorted(a | b))", "print(sorted(a - b), sorted(b - a))", "print([1, 2, 3, 3, 4, {a}], [3])"], "<code>|</code> è l'unione, <code>&amp;</code> l'intersezione."),
    ("a = {{1, 2, 3, {a}}}\nb = {{3, 4, 5}}\nprint(sorted(a - b), sorted(a ^ b))", ["print(sorted(b - a), sorted(a ^ b))", "print(sorted(a - b), sorted(a & b))", "print(sorted(a ^ b), sorted(a - b))"], "<code>-</code> è la differenza, <code>^</code> la differenza simmetrica."),
    ("s = {{0, 1, 2}}\nprint(s[{a} % 3])", ["print({a} % 3)", "print(0)", "print(None)"], "Gli insiemi non sono indicizzabili: <code>s[i]</code> solleva <code>TypeError</code>."),
    ("l = ['colosseo', 'nero', 'appia', 'nero']\ns = set(l)\nprint(l == s, len(s) == {a})", ["print(True, len(s) == {a})", "print(False, True)", "print('uguali')"], "Una lista e un insieme non sono mai uguali con <code>==</code> (sono tipi diversi), ma confrontarli non dà errore."),
    ("d = {{'a': 1, 'b': 2}}\nx = d.pop('a')\ny = d.pop('z', {a})\nprint(x, y, d)", ["print(1, None, d)", "print('a', {a}, d)", "print(1, {a}, {{'a': 1, 'b': 2}})"], "<code>pop(k, default)</code> rimuove la chiave e restituisce il valore, oppure il default se manca."),
    ("d = {{k: k * k for k in range({a})}}\nprint(d[{a} - 1], len(d))", ["print(({a} - 1) ** 2, {a} - 1)", "print({a} * {a}, {a})", "print({a} - 1, {a})"], "La <i>dict comprehension</i> crea una chiave per ogni valore di <code>range</code>."),
    ("d = {{'a': [1]}}\ne = d.copy()\ne['a'].append({a})\nprint(d)", ["print({{'a': [1]}})", "print({{'a': [{a}]}})", "print({{}})"], "<code>copy()</code> è una copia <b>superficiale</b>: la lista interna è condivisa."),
]
for i in range(42):
    tpl, alt, spieg = DIC[i % len(DIC)]
    a = r.randint(3, 8)
    stampa("dizionari", "Insiemi e dizionari", 8, "facile" if i % 3 == 0 else "medio", tpl.format(a=a), [x.format(a=a) for x in alt], explain=spieg)

TEORIA_DIC = [
    ("Come si accede ai valori memorizzati in un dizionario?", "Con la chiave associata al valore", ["Con l'indice di posizione, come nelle liste", "Con la chiave oppure con la posizione, se si conosce l'ordine di inserimento"], "I dizionari si interrogano per chiave."),
    ("Quale di questi oggetti <b>non</b> può essere una chiave di un dizionario?", "[1, 2]", ["(1, 2)", "'12'", "12"], "Le chiavi devono essere immutabili (hashable): le liste non lo sono."),
    ("Dato <code>test_set = set([0, 1, 2])</code>, quale istruzione è corretta?", "test_set.add(10)", ["test_set[0] == 0", "test_set.append(10)", "test_set.insert(0, 10)"], "Gli insiemi non hanno indici né <code>append</code>: si usa <code>add</code>."),
    ("Qual è il costo medio di <code>x in s</code> se <code>s</code> è un insieme di n elementi?", "O(1)", ["O(n)", "O(log n)", "O(n²)"], "Insiemi e dizionari usano tabelle hash: la ricerca costa in media tempo costante."),
    ("Qual è il costo di <code>x in l</code> se <code>l</code> è una lista di n elementi?", "O(n)", ["O(1)", "O(log n)", "O(n log n)"], "Su una lista <code>in</code> scorre gli elementi uno a uno."),
]
for q, giusta, sb, spieg in TEORIA_DIC:
    Q(nid("dict-teoria"), "Insiemi e dizionari", 8, "facile", q, [giusta] + sb, giusta, spieg)

# ================================================================ capitoli 9-10: classi ed ereditarietà
CLS = [
    ("class C:\n    n = 0\n    def __init__(self):\n        C.n += 1\n\nfor _ in range({a}):\n    C()\nprint(C.n)", ["print(0)", "print(1)", "print({a} - 1)"], "<code>n</code> è un attributo <b>di classe</b>, condiviso da tutte le istanze."),
    ("class C:\n    def __init__(self, v):\n        self.v = v\n\na = C({a})\nb = C({a})\nprint(a == b, a.v == b.v)", ["print(True, True)", "print(False, False)", "print(True, False)"], "Senza <code>__eq__</code>, <code>==</code> confronta l'identità: due oggetti distinti non sono uguali."),
    ("class C:\n    def __init__(self, v):\n        self.v = v\n    def __str__(self):\n        return 'C' + str(self.v)\n\nprint(C({a}))", ["print('C')", "print({a})", "print('<C object>')"], "<code>print</code> usa <code>__str__</code> per convertire l'oggetto in stringa."),
    ("class A:\n    def f(self):\n        return 'A'\n\nclass B(A):\n    def f(self):\n        return 'B' + super().f()\n\nprint(B().f(), A().f())", ["print('B', 'A')", "print('BA', 'BA')", "print('AB', 'A')"], "<code>super().f()</code> chiama il metodo della superclasse."),
    ("class A:\n    def __init__(self):\n        self.x = {a}\n\nclass B(A):\n    def __init__(self):\n        self.y = 1\n\nb = B()\nprint(b.x)", ["print({a})", "print(1)", "print(None)"], "Il costruttore di <code>B</code> non chiama <code>super().__init__()</code>: l'attributo <code>x</code> non viene creato (AttributeError)."),
    ("class A:\n    def chi(self):\n        return 'A'\n    def saluta(self):\n        return 'sono ' + self.chi()\n\nclass B(A):\n    def chi(self):\n        return 'B'\n\nprint(B().saluta())", ["print('sono A')", "print('B')", "print('sono AB')"], "Polimorfismo: <code>self.chi()</code> chiama la versione della classe dell'oggetto, cioè <code>B</code>."),
    ("class P:\n    def __init__(self, x):\n        self.x = x\n\np = P({a})\nq = p\nq.x = 0\nprint(p.x)", ["print({a})", "print(None)", "print(q)"], "<code>q = p</code> non copia l'oggetto: entrambi i nomi indicano la stessa istanza."),
    ("class C:\n    def f():\n        return {a}\n\nprint(C().f())", ["print({a})", "print(None)", "print('C')"], "Un metodo deve avere il parametro <code>self</code>: chiamato su un'istanza riceve un argomento in più (TypeError)."),
    ("class A:\n    pass\n\nclass B(A):\n    pass\n\nb = B()\nprint(isinstance(b, A), isinstance(A(), B))", ["print(True, True)", "print(False, False)", "print(False, True)"], "Un'istanza della sottoclasse è anche un'istanza della superclasse, non viceversa."),
    ("class C:\n    def __init__(self, n):\n        self.n = n\n    def __lt__(self, o):\n        return self.n > o.n\n\nl = sorted([C(1), C({a}), C(2)])\nprint([c.n for c in l])", ["print([1, 2, {a}])", "print([1, {a}, 2])", "print([2, 1, {a}])"], "<code>sorted</code> usa <code>__lt__</code>: qui 'minore' significa 'n più grande', quindi l'ordine è decrescente."),
]
for i in range(30):
    tpl, alt, spieg = CLS[i % len(CLS)]
    a = r.randint(3, 9)
    stampa("classi", "Oggetti e classi", 9 if i % 10 not in (3, 4, 5, 8) else 10, "medio", tpl.format(a=a), [x.format(a=a) for x in alt], explain=spieg)

TEORIA_CLASSI = [
    ("Che cosa rappresenta <code>self</code> in un metodo?", "L'oggetto su cui il metodo è stato chiamato", ["La classe", "Il metodo stesso", "Una variabile globale"], "<code>obj.metodo()</code> equivale a <code>Classe.metodo(obj)</code>."),
    ("Quale metodo viene chiamato quando si crea un oggetto con <code>C()</code>?", "__init__", ["__new_object__", "__str__", "__call__"], "Il costruttore inizializza gli attributi dell'istanza."),
    ("Per poter scrivere <code>a &lt; b</code> tra due oggetti della tua classe, quale metodo devi definire?", "__lt__(self, other)", ["__lt__(self)", "__less__(self, other)", "__cmp__()"], "<code>a &lt; b</code> diventa <code>a.__lt__(b)</code>."),
    ("Che cosa significa che una sottoclasse <b>ridefinisce</b> (override) un metodo?", "Fornisce una nuova versione del metodo con lo stesso nome, usata al posto di quella della superclasse", ["Cancella il metodo dalla superclasse", "Chiama automaticamente entrambe le versioni", "Rende il metodo privato"], "Con <code>super()</code> si può comunque richiamare la versione della superclasse."),
    ("Che cosa stampa <code>print(obj)</code> se la classe di <code>obj</code> non definisce né <code>__str__</code> né <code>__repr__</code>?", "Una descrizione come &lt;__main__.C object at 0x…&gt;", ["Errore: TypeError", "Il nome della classe e i suoi attributi", "None"], "Viene usata la rappresentazione predefinita di <code>object</code>."),
]
for q, giusta, sb, spieg in TEORIA_CLASSI:
    Q(nid("classi-teoria"), "Oggetti e classi", 9, "facile", q, [giusta] + sb, giusta, spieg)

# ================================================================ capitolo 11: ricorsione
RIC = [
    "def f(n):\n    if n <= 1:\n        return 1\n    return n + f(n - {k})\n\nprint(f({a}))",
    "def f(n):\n    if n == 0:\n        return 0\n    return f(n // {k}) + 1\n\nprint(f({a}))",
    "def f(s):\n    if len(s) <= 1:\n        return s\n    return f(s[{k}:]) + s[0]\n\nprint(f('ricorsione'[:{a}]))",
    "def f(n):\n    if n < {k}:\n        return n\n    return f(n - 1) + f(n - 2)\n\nprint(f({a}))",
    "def f(n):\n    print(n, end=' ')\n    if n > 0:\n        f(n - {k})\n\nf({a})",
    "def f(n):\n    if n > 0:\n        f(n - {k})\n    print(n, end=' ')\n\nf({a})",
    "def Q(n):\n    if not ((n > 0) or (n < 0)):\n        return n + {k}\n    return n ** 2\n\nprint(Q(0), Q(-{a}))",
]
for i in range(21):
    tpl = RIC[i % len(RIC)]
    a, k = r.randint(4, 8), r.choice([1, 2])
    if "- 2)" in tpl:
        k = 2
    snippet = tpl.format(a=a, k=k)
    alt = [tpl.format(a=a + 1, k=k), tpl.format(a=a - 1, k=k), tpl.format(a=a, k=k + 1)]
    stampa("ricorsione", "Ricorsione", 11, "medio" if i % 3 else "difficile", snippet, alt,
           explain="Conviene srotolare le chiamate a mano partendo dai casi più piccoli. Se la stampa avviene <b>dopo</b> la chiamata ricorsiva, l'ordine si inverte.")

TEORIA_RIC = [
    ("Quale affermazione è <b>FALSA</b> sulle funzioni ricorsive?", "Una funzione ricorsiva termina sicuramente", ["Una funzione ricorsiva può esaurire la memoria disponibile", "Una funzione ricorsiva può non terminare", "Una funzione ricorsiva deve avere almeno un caso base"], "Senza un caso base raggiungibile la ricorsione non termina (in Python: RecursionError)."),
    ("Che cos'è una funzione ricorsiva?", "Una funzione che richiama sé stessa, direttamente o tramite altre funzioni", ["Una funzione che richiama sé stessa una sola volta", "Una funzione che contiene un ciclo", "Una funzione definita dentro un'altra funzione"], "Anche la ricorsione mutua (f chiama g, g chiama f) è ricorsione."),
    ("I numeri di Fibonacci sono fib(1) = fib(2) = 1 e fib(n) = fib(n-1) + fib(n-2). Che cosa c'è di sbagliato in <code>def fib(n): return 1 if n &lt; 3 else fib(n-2) + fib(n-1)</code>?", "Nulla, il codice è corretto", ["La condizione dovrebbe essere n &lt;= 3", "Per n negativo entra in un ciclo infinito", "L'ordine dei due addendi è sbagliato"], "Per n ≥ 1 il codice è corretto; per n negativi restituisce semplicemente 1."),
    ("Perché <code>fib(35)</code> con la ricorsione doppia ingenua è molto lento?", "Perché ricalcola moltissime volte gli stessi valori: il numero di chiamate cresce esponenzialmente", ["Perché Python non supporta la ricorsione", "Perché la somma di interi grandi è lenta", "Perché ogni chiamata legge la memoria del disco"], "Memorizzare i risultati (memoization) o usare un ciclo lo rende lineare."),
    ("Che cosa succede in Python se una funzione si richiama troppe volte senza tornare?", "Viene sollevato RecursionError (profondità massima superata)", ["Il programma si blocca per sempre senza errori", "Python passa automaticamente a un ciclo", "Viene restituito None"], "Il limite predefinito è circa 1000 chiamate annidate."),
]
for q, giusta, sb, spieg in TEORIA_RIC:
    Q(nid("ric-teoria"), "Ricorsione", 11, "facile", q, [giusta] + sb, giusta, spieg)

# ================================================================ capitolo 12: complessità e ricerca
OPZ = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)", "O(n³)"]
CPL = [
    ("for i in range(n):\n    for j in range(n):\n        tot += m[i][j]", "O(n²)", "Due cicli annidati da n iterazioni: n · n."),
    ("i = n\nwhile i > 1:\n    i = i // 2", "O(log n)", "A ogni giro i si dimezza: servono circa log₂ n giri."),
    ("for x in lista:\n    if x in altra_lista:\n        c += 1", "O(n²)", "<code>in</code> su una lista costa O(n) e viene ripetuto n volte."),
    ("for x in lista:\n    if x in insieme:\n        c += 1", "O(n)", "<code>in</code> su un insieme costa O(1) in media."),
    ("lista.sort()\nfor x in lista:\n    print(x)", "O(n log n)", "L'ordinamento costa O(n log n), il ciclo successivo solo O(n)."),
    ("for i in range(n):\n    for j in range(i):\n        c += 1", "O(n²)", "0 + 1 + … + (n-1) = n(n-1)/2 iterazioni: ancora quadratico."),
    ("for i in range(n):\n    j = 1\n    while j < n:\n        j *= 2", "O(n log n)", "Il ciclo esterno fa n giri, quello interno log n."),
    ("x = lista[n // 2]", "O(1)", "L'accesso per indice a una lista costa tempo costante."),
    ("for i in range(n):\n    for j in range(n):\n        for k in range(n):\n            c += 1", "O(n³)", "Tre cicli annidati da n iterazioni."),
    ("for i in range(1000):\n    c += lista[0]", "O(1)", "Il numero di iterazioni (1000) non dipende da n."),
    ("lo, hi = 0, n - 1\nwhile lo <= hi:\n    m = (lo + hi) // 2\n    if l[m] < x:\n        lo = m + 1\n    else:\n        hi = m - 1", "O(log n)", "È la ricerca binaria: l'intervallo si dimezza a ogni passo."),
    ("for i in range(n):\n    lista.insert(0, i)", "O(n²)", "<code>insert(0, x)</code> deve spostare tutti gli elementi: O(n) per n volte."),
]
for i in range(24):
    code, giusta, spieg = CPL[i % len(CPL)]
    altre = [o for o in OPZ if o != giusta]
    rr = rng(f"cpl{i}")
    rr.shuffle(altre)
    Q(nid("complessita"), "Complessità", 12, "medio", "Qual è la complessità in tempo del seguente frammento, in funzione di n (la dimensione dei dati)?",
      [giusta] + altre[:3], giusta, spieg, snippet=code)

for i in range(10):
    n = r.choice([10, 100, 1000, 1024, 10 ** 6, 31, 64, 500, 2 ** 20, 7])
    giusta = n.bit_length()
    Q(nid("binaria"), "Ricerca binaria", 12, "medio",
      f"Nel caso peggiore, quanti elementi esamina al massimo la ricerca binaria su una lista ordinata di {n} elementi?",
      [str(giusta), str(n), str(n // 2), str(max(1, giusta - 1) if giusta - 1 != giusta else giusta + 1), str(giusta + 2)], str(giusta),
      f"Ogni confronto dimezza l'intervallo: servono al massimo ⌊log₂ {n}⌋ + 1 = {giusta} confronti.")

TEORIA_ORD = [
    ("Quale algoritmo di ordinamento ha complessità O(n log n) <b>anche nel caso peggiore</b>?", "Merge sort", ["Ordinamento per selezione", "Ordinamento per inserimento", "Quicksort con pivot sull'ultimo elemento"], "Merge sort divide sempre a metà; quicksort nel caso peggiore è O(n²)."),
    ("Su una lista <b>già ordinata</b>, quale algoritmo fa circa n confronti?", "Ordinamento per inserimento", ["Ordinamento per selezione", "Merge sort", "Nessuno: servono sempre n² confronti"], "Con l'inserimento ogni elemento si confronta solo con il precedente."),
    ("Che cosa richiede la ricerca binaria?", "Che la lista sia ordinata", ["Che la lista non abbia duplicati", "Che la lista abbia lunghezza pari", "Che gli elementi siano numeri"], "Senza ordinamento non si può scartare metà della lista a ogni passo."),
    ("Data una matrice n × n, due funzioni sommano gli elementi una per righe e una per colonne. Che cosa puoi dire dei loro tempi?", "Hanno complessità comparabile per tutte le dimensioni: entrambe O(n²)", ["Quella per colonne è sensibilmente più lenta al crescere di n", "Quella per righe è O(n), quella per colonne O(n²)", "Non si può dire nulla senza eseguirle"], "Entrambe visitano n² elementi una volta."),
    ("Che cosa significa che un ordinamento è <b>stabile</b>?", "Gli elementi con chiave uguale mantengono il loro ordine relativo originale", ["Non usa memoria aggiuntiva", "Ha sempre la stessa complessità", "Non modifica la lista originale"], "<code>sorted</code> e <code>list.sort</code> di Python sono stabili."),
]
for q, giusta, sb, spieg in TEORIA_ORD:
    Q(nid("ord-teoria"), "Ordinamento e ricerca", 12, "facile", q, [giusta] + sb, giusta, spieg)

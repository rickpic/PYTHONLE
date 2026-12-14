# Esercizi "che cosa stampa": si legge il codice e si scrive l'output esatto (niente risposte da scegliere).
# Ogni modello genera più varianti con valori diversi; l'output giusto si ottiene eseguendo davvero il codice.
from build import O, rng

PAROLE = ["Colosseo", "programma", "Sapienza", "informatica", "python", "laboratorio", "stringa", "ricorsione", "variabile", "dizionario"]
MODELLI = []


def modello(ch, diff, titolo, spiega, n=15):
    def deco(f):
        MODELLI.append((ch, diff, titolo, spiega, n, f))
        return f
    return deco


# ---------------------------------------------------------------- capitolo 2
@modello(2, "facile", "Divisione intera e resto", "<code>//</code> è la divisione intera (arrotonda verso il basso, anche con i negativi) e <code>%</code> il resto, che ha lo stesso segno del divisore.")
def _(r):
    a, b = r.randint(-30, 60), r.choice([2, 3, 4, 5, 7, -3])
    return f"a = {a}\nb = {b}\nprint(a // b, a % b)\nprint(a / b)"


@modello(2, "facile", "Formattare i numeri", "Nelle f-string <code>:.2f</code> arrotonda a due decimali, <code>:5d</code> allinea un intero a destra in 5 caratteri, <code>:,</code> separa le migliaia.")
def _(r):
    x = round(r.uniform(0, 2000), r.randint(2, 5))
    d = r.randint(0, 3)
    n = r.randint(1, 99999)
    return f"x = {x}\nn = {n}\nprint(f\"{{x:.{d}f}}\")\nprint(f\"[{{n:7d}}]\")\nprint(f\"{{n * 1000:,}}\")"


@modello(2, "facile", "Fette di stringa", "<code>s[i:j]</code> va da i incluso a j escluso; gli indici negativi contano dalla fine; <code>s[::k]</code> prende un carattere ogni k.")
def _(r):
    s = r.choice(PAROLE)
    i, j = sorted(r.sample(range(-len(s), len(s)), 2))
    k = r.choice([2, 3, -1, -2])
    return f's = "{s}"\nprint(s[{i}:{j}])\nprint(s[::{k}])\nprint(s[-1] + s[0])'


@modello(2, "facile", "Metodi delle stringhe", "I metodi delle stringhe restituiscono una stringa nuova: <code>s</code> resta uguale. <code>find</code> restituisce -1 se non trova, <code>count</code> conta le occorrenze senza sovrapposizioni.")
def _(r):
    s = r.choice(PAROLE)
    c = r.choice("aeiorst")
    return f's = "{s}"\nt = s.upper()\nprint(s, t)\nprint(s.find("{c}"), s.count("{c}"))\nprint(s.replace("{c}", "*"))'


@modello(2, "facile", "Stringhe e numeri", "<code>+</code> tra stringhe concatena, <code>*</code> ripete; per sommare bisogna convertire con int().")
def _(r):
    a, b, n = r.randint(1, 9), r.randint(10, 99), r.randint(2, 4)
    return f'a = "{a}"\nb = "{b}"\nprint(a + b)\nprint(int(a) + int(b))\nprint(a * {n})\nprint(len(a + b) * {n})'


@modello(2, "medio", "Assegnamenti in sequenza", "Ogni assegnamento usa i valori di quel momento; in <code>a, b = b, a + b</code> il lato destro viene calcolato tutto prima di assegnare.")
def _(r):
    a, b = r.randint(0, 5), r.randint(1, 6)
    return f"a = {a}\nb = {b}\na = a + b\nb = a - b\na, b = b, a + b\nprint(a, b)\nb += a * 2\nprint(a, b)"


# ---------------------------------------------------------------- capitolo 3
@modello(3, "facile", "Quale ramo", "Con if/elif/else viene eseguito solo il primo ramo la cui condizione è vera; gli if separati invece si controllano tutti.")
def _(r):
    x = r.randint(-10, 30)
    a, b = sorted(r.sample(range(-5, 25), 2))
    return f'x = {x}\nif x > {b}:\n    print("grande")\nelif x > {a}:\n    print("medio")\nelse:\n    print("piccolo")\nif x % 2 == 0:\n    print("pari")\nif x > {a}:\n    print("sopra {a}")'


@modello(3, "medio", "Espressioni booleane", "<code>and</code> è vero solo se lo sono entrambi, <code>or</code> se almeno uno; <code>not</code> ha la precedenza più alta. I confronti si possono concatenare: <code>a &lt; b &lt; c</code>.")
def _(r):
    a, b, c = r.randint(0, 9), r.randint(0, 9), r.randint(0, 9)
    return f"a, b, c = {a}, {b}, {c}\nprint(a < b and b < c)\nprint(a < b or not b < c)\nprint(a <= b <= c)\nprint(a == b or c > a and c > b)"


@modello(3, "medio", "If annidati", "Un if dentro un altro viene controllato solo se la condizione esterna è vera.")
def _(r):
    x, y = r.randint(-5, 5), r.randint(-5, 5)
    return f'x = {x}\ny = {y}\nif x >= 0:\n    if y >= 0:\n        print("A")\n    else:\n        print("B")\nelse:\n    if y > x:\n        print("C")\n    print("D")\nprint("fine")'


# ---------------------------------------------------------------- capitolo 4
@modello(4, "facile", "Somma con range", "<code>range(a, b, k)</code> parte da a, si ferma prima di b e avanza di k.")
def _(r):
    a, b, k = r.randint(0, 5), r.randint(6, 20), r.choice([1, 2, 3, 4])
    return f"s = 0\nfor i in range({a}, {b}, {k}):\n    s += i\nprint(s)\nprint(i)"


@modello(4, "facile", "Ciclo while", "Il ciclo while ricontrolla la condizione prima di ogni giro: quando diventa falsa esce, e la variabile conserva l'ultimo valore.")
def _(r):
    n, k = r.randint(5, 40), r.choice([2, 3, 5])
    return f"n = {n}\nconta = 0\nwhile n > {k}:\n    n = n // {k}\n    conta += 1\nprint(n, conta)"


@modello(4, "medio", "Cicli annidati", "Il ciclo interno ricomincia da capo a ogni giro di quello esterno; <code>end=\"\"</code> evita di andare a capo.")
def _(r):
    n, m = r.randint(2, 4), r.randint(2, 4)
    return f'for i in range(1, {n} + 1):\n    for j in range({m}):\n        print(i * j, end=" ")\n    print()'


@modello(4, "medio", "break e continue", "<code>continue</code> salta al giro successivo, <code>break</code> esce subito dal ciclo; l'else di un for viene eseguito solo se il ciclo non è uscito con break.")
def _(r):
    stop, salta = r.randint(4, 12), r.choice([2, 3])
    return f'for i in range(1, 10):\n    if i % {salta} == 0:\n        continue\n    if i > {stop}:\n        break\n    print(i, end=" ")\nelse:\n    print("finito", end=" ")\nprint("|", i)'


@modello(4, "facile", "Costruire una stringa", "Si scorre la stringa carattere per carattere e si aggiunge al risultato solo quello che soddisfa la condizione.")
def _(r):
    s = r.choice(PAROLE)
    cond = r.choice(['c in "aeiou"', 'c not in "aeiou"', 'c.isupper()', 'c > "m"'])
    return f's = "{s}"\nout = ""\nfor c in s:\n    if {cond}:\n        out = out + c\n    else:\n        out = "-" + out\nprint(out)'


@modello(4, "medio", "Le cifre di un numero", "<code>n % 10</code> è l'ultima cifra e <code>n // 10</code> la toglie: così un while scorre le cifre da destra.")
def _(r):
    n = r.randint(100, 99999)
    return f"n = {n}\ntot = 0\nrov = 0\nwhile n > 0:\n    tot += n % 10\n    rov = rov * 10 + n % 10\n    n //= 10\nprint(tot, rov)"


# ---------------------------------------------------------------- capitolo 5
@modello(5, "facile", "Parametri e valori di default", "Un parametro con un valore di default si può omettere; gli argomenti con nome si possono passare in qualsiasi ordine.")
def _(r):
    a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(2, 5)
    return f"def f(x, y={c}):\n    return x * y - 1\n\nprint(f({a}))\nprint(f({a}, {b}))\nprint(f(y={a}, x={b}))"


@modello(5, "medio", "Variabili locali e globali", "Una variabile assegnata dentro una funzione è locale: quella con lo stesso nome fuori non cambia. Senza return la funzione restituisce None.")
def _(r):
    x, y = r.randint(1, 9), r.randint(10, 20)
    return f"x = {x}\n\ndef g(x):\n    x = x + {y}\n    print(\"dentro\", x)\n\ndef h():\n    return x * 2\n\nprint(g(x))\nprint(x, h())"


@modello(5, "difficile", "Funzioni che modificano liste", "Una lista passata a una funzione è lo stesso oggetto: append la modifica anche fuori, mentre un nuovo assegnamento al parametro no.")
def _(r):
    l = [r.randint(1, 9) for _ in range(3)]
    v = r.randint(10, 20)
    return f"def aggiungi(lista):\n    lista.append({v})\n\ndef rimpiazza(lista):\n    lista = [0]\n    return lista\n\nl = {l}\naggiungi(l)\nm = rimpiazza(l)\nprint(l)\nprint(m)"


# ---------------------------------------------------------------- capitolo 6
@modello(6, "facile", "Metodi delle liste", "append aggiunge in fondo, insert(i, x) in posizione i, pop() toglie e restituisce l'ultimo, remove(x) toglie la prima occorrenza di x.")
def _(r):
    l = [r.randint(1, 9) for _ in range(4)]
    return f"l = {l}\nl.append({r.randint(10, 20)})\nl.insert({r.randint(0, 3)}, 0)\nx = l.pop()\nl.remove(l[-1])\nprint(l, x, len(l))"


@modello(6, "facile", "Indici e fette di liste", "Le fette di una lista sono liste nuove; gli indici negativi contano dalla fine.")
def _(r):
    l = r.sample(range(1, 30), 6)
    i, j = r.randint(0, 2), r.randint(3, 6)
    return f"l = {l}\nprint(l[{i}:{j}])\nprint(l[-2:], l[:-4])\nprint(l[::2][1])"


@modello(6, "medio", "Comprehension", "Una list comprehension <code>[espressione for x in ... if condizione]</code> costruisce la lista in una riga.")
def _(r):
    a, b = r.randint(0, 5), r.randint(8, 15)
    k = r.choice([2, 3])
    return f"q = [x * x for x in range({a}, {b}) if x % {k} == 0]\nprint(q)\nprint([len(p) for p in \"{r.choice(['il gatto dorme', 'oggi si studia python', 'tre parole qui'])}\".split()])"


@modello(6, "difficile", "Alias e copie", "<code>b = a</code> non copia la lista: sono due nomi per lo stesso oggetto. <code>a[:]</code> o <code>list(a)</code> fanno una copia.")
def _(r):
    l = [r.randint(1, 9) for _ in range(3)]
    return f"a = {l}\nb = a\nc = a[:]\nb.append({r.randint(10, 20)})\nc[0] = 0\nprint(a)\nprint(b)\nprint(c)\nprint(a is b, a == c)"


@modello(6, "medio", "sort e sorted", "<code>sorted(l)</code> restituisce una lista nuova, <code>l.sort()</code> ordina la lista e restituisce None.")
def _(r):
    l = r.sample(range(1, 40), 5)
    return f"l = {l}\nm = sorted(l, reverse=True)\nprint(l)\nprint(m)\nx = l.sort()\nprint(l, x)"


@modello(6, "medio", "Liste di liste", "<code>m[i][j]</code> è l'elemento alla riga i e colonna j; <code>len(m)</code> è il numero di righe.")
def _(r):
    m = [[r.randint(0, 9) for _ in range(3)] for _ in range(3)]
    i, j = r.randint(0, 2), r.randint(0, 2)
    return f"m = {m}\nprint(m[{i}][{j}], m[-1][0])\nprint([riga[{j}] for riga in m])\nprint(sum(m[{i}]), len(m))"


# ---------------------------------------------------------------- capitolo 7
@modello(7, "difficile", "try, except, else, finally", "Se nel try c'è un'eccezione si salta al primo except adatto; l'else viene eseguito solo se non ci sono state eccezioni; il finally sempre.")
def _(r):
    v = r.choice(['"12"', '"ciao"', '"0"', '"3.5"', '"-4"'])
    return f'def prova(s):\n    try:\n        n = int(s)\n        print(10 // n)\n    except ValueError:\n        print("non è un intero")\n    except ZeroDivisionError:\n        print("diviso zero")\n    else:\n        print("tutto bene")\n    finally:\n        print("fine")\n\nprova({v})'


# ---------------------------------------------------------------- capitolo 8
@modello(8, "medio", "Dizionari", "<code>d.get(k, v)</code> restituisce v se la chiave non c'è; assegnare a una chiave esistente ne cambia il valore; i dizionari ricordano l'ordine di inserimento.")
def _(r):
    p = r.choice(["mela pera mela uva", "a b a c b a", "uno due uno tre", "si no si si"])
    return f'conta = {{}}\nfor w in "{p}".split():\n    conta[w] = conta.get(w, 0) + 1\nprint(conta)\nprint(conta.get("kiwi", 0), len(conta))\nprint(list(conta.keys())[-1])'


@modello(8, "medio", "Insiemi", "Un insieme non ha doppioni: | è l'unione, & l'intersezione, - la differenza. Qui si stampa ordinato con sorted perché gli insiemi non hanno un ordine.")
def _(r):
    a, b = r.sample(range(1, 12), 5), r.sample(range(1, 12), 5)
    return f"a = set({a})\nb = set({b})\nprint(sorted(a & b))\nprint(sorted(a - b))\nprint(len(a | b))"


# ---------------------------------------------------------------- capitolo 9
@modello(9, "medio", "Oggetti e metodi", "<code>__init__</code> prepara l'oggetto, ogni oggetto ha i suoi attributi; <code>__str__</code> decide cosa stampa print.")
def _(r):
    a, b = r.randint(1, 50), r.randint(1, 50)
    return f'class Contatore:\n    def __init__(self, partenza):\n        self.valore = partenza\n\n    def scatta(self, passo=1):\n        self.valore += passo\n        return self.valore\n\n    def __str__(self):\n        return f"Contatore({{self.valore}})"\n\nc1 = Contatore({a})\nc2 = Contatore({b})\nc1.scatta()\nprint(c2.scatta(5), c1)\nprint(c1.valore + c2.valore)'


# ---------------------------------------------------------------- capitolo 11
@modello(11, "difficile", "Seguire la ricorsione", "Le stampe prima della chiamata ricorsiva escono in discesa, quelle dopo in risalita, in ordine inverso.")
def _(r):
    n = r.randint(2, 4)
    return f'def f(n):\n    if n == 0:\n        print("base")\n        return 0\n    print("giù", n)\n    r = n + f(n - 1)\n    print("su", n, r)\n    return r\n\nprint(f({n}))'


@modello(11, "medio", "Ricorsione sulle stringhe", "La funzione lavora sul primo carattere e richiama sé stessa sul resto: il caso base è la stringa vuota.")
def _(r):
    s = r.choice(["ciao", "roma", "python", "abc", "lista"])
    return f'def g(s):\n    if s == "":\n        return ""\n    return g(s[1:]) + s[0].upper()\n\nprint(g("{s}"))'


for ch, diff, titolo, spiega, n, f in MODELLI:
    r = rng("out-" + titolo)
    fatti = 0
    for k in range(n * 4):
        if fatti == n:
            break
        snip = f(r)
        prima = len(__import__("build").OSEEN)
        O(f"o-{ch}-{len(__import__('build').OSEEN) + 1:03}", titolo, ch, diff, snip, spiega)
        if len(__import__("build").OSEEN) > prima:
            fatti += 1

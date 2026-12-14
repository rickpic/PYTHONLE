# Capitolo 4 — Cicli: proprietà dei numeri (famiglia combinatoria) ed esercizi classici con while/for
from build import C, T, ts, rng

CH = 4

# ---------------------------------------------------------------- famiglia: proprietà dei numeri
# (slug, singolare, plurale, descrizione, codice del predicato, limite per le liste, k massimo, difficoltà)
PROP = [
    ("primo", "primo", "primi", "un intero è <b>primo</b> se è maggiore di 1 e ha come divisori solo 1 e sé stesso", '''
def e_primo(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
''', 400, 60, "facile"),
    ("perfetto", "perfetto", "perfetti", "un intero positivo è <b>perfetto</b> se è uguale alla somma dei suoi divisori propri (quelli minori di lui): 6 = 1+2+3", '''
def e_perfetto(n):
    return n > 1 and sum(d for d in range(1, n) if n % d == 0) == n
''', 500, 3, "medio"),
    ("abbondante", "abbondante", "abbondanti", "un intero positivo è <b>abbondante</b> se è minore della somma dei suoi divisori propri: 12 &lt; 1+2+3+4+6", '''
def e_abbondante(n):
    return n > 0 and sum(d for d in range(1, n) if n % d == 0) > n
''', 300, 20, "medio"),
    ("palindromo", "palindromo", "palindromi", "un intero non negativo è <b>palindromo</b> se si legge uguale da sinistra e da destra (121, 7, 4554)", '''
def e_palindromo(n):
    return n >= 0 and str(n) == str(n)[::-1]
''', 400, 40, "facile"),
    ("armstrong", "di Armstrong", "di Armstrong", "un intero positivo con <i>k</i> cifre è <b>di Armstrong</b> se è uguale alla somma delle sue cifre elevate alla <i>k</i>: 153 = 1³+5³+3³", '''
def e_armstrong(n):
    k = len(str(n))
    return n > 0 and sum(int(c) ** k for c in str(n)) == n
''', 1000, 13, "medio"),
    ("felice", "felice", "felici", "un intero positivo è <b>felice</b> se, sostituendolo ripetutamente con la somma dei quadrati delle sue cifre, si arriva a 1 (se si entra in un ciclo che non contiene 1, non è felice). 19 → 82 → 68 → 100 → 1", '''
def e_felice(n):
    visti = set()
    while n != 1 and n not in visti and n > 0:
        visti.add(n)
        n = sum(int(c) ** 2 for c in str(n))
    return n == 1
''', 300, 30, "difficile"),
    ("triangolare", "triangolare", "triangolari", "un intero è <b>triangolare</b> se si scrive come 1+2+…+k per qualche k ≥ 1 (1, 3, 6, 10, 15, …)", '''
def e_triangolare(n):
    s = k = 0
    while s < n:
        k += 1
        s += k
    return n > 0 and s == n
''', 500, 40, "facile"),
    ("quadrato", "quadrato perfetto", "quadrati perfetti", "un intero è un <b>quadrato perfetto</b> se è il quadrato di un intero (0, 1, 4, 9, …); i negativi non lo sono", '''
def e_quadrato(n):
    k = 0
    while k * k < n:
        k += 1
    return k * k == n
''', 500, 40, "facile"),
    ("fibonacci", "di Fibonacci", "di Fibonacci", "la successione di Fibonacci è 1, 1, 2, 3, 5, 8, … (ogni termine è la somma dei due precedenti); un intero positivo è <b>di Fibonacci</b> se compare nella successione", '''
def e_fibonacci(n):
    a, b = 1, 1
    while a < n:
        a, b = b, a + b
    return n >= 1 and a == n
''', 1000, 25, "medio"),
    ("harshad", "di Harshad", "di Harshad", "un intero positivo è <b>di Harshad</b> se è divisibile per la somma delle sue cifre (18 è divisibile per 1+8)", '''
def e_harshad(n):
    return n > 0 and n % sum(int(c) for c in str(n)) == 0
''', 200, 40, "facile"),
    ("distinte", "a cifre distinte", "a cifre distinte", "un intero non negativo è <b>a cifre distinte</b> se nessuna cifra compare due volte (1234 sì, 1231 no)", '''
def e_distinte(n):
    s = str(n)
    return n >= 0 and len(set(s)) == len(s)
''', 150, 60, "facile"),
    ("crescente", "a cifre crescenti", "a cifre crescenti", "un intero positivo è <b>a cifre crescenti</b> se ogni cifra è strettamente maggiore della precedente (1359 sì, 1335 no; quelli di una cifra sì)", '''
def e_crescente(n):
    s = str(n)
    return n > 0 and all(a < b for a, b in zip(s, s[1:]))
''', 300, 60, "medio"),
    ("potenza2", "potenza di 2", "potenze di 2", "un intero è una <b>potenza di 2</b> se vale 2<sup>k</sup> per qualche k ≥ 0 (1, 2, 4, 8, …)", '''
def e_potenza2(n):
    if n < 1:
        return False
    while n % 2 == 0:
        n //= 2
    return n == 1
''', 3000, 12, "facile"),
    ("deficiente", "deficiente", "deficienti", "un intero positivo è <b>deficiente</b> se è maggiore della somma dei suoi divisori propri (8 &gt; 1+2+4)", '''
def e_deficiente(n):
    return n > 0 and sum(d for d in range(1, n) if n % d == 0) < n
''', 100, 40, "facile"),
    ("semiprimo", "semiprimo", "semiprimi", "un intero è <b>semiprimo</b> se è il prodotto di esattamente due numeri primi, anche uguali (4 = 2·2, 15 = 3·5; 12 no)", '''
def e_semiprimo(n):
    fattori, d = 0, 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            fattori += 1
        d += 1
    if n > 1:
        fattori += 1
    return fattori == 2
''', 200, 40, "medio"),
]

for slug, sing, plur, desc, pred, lim, kmax, diff in PROP:
    r = rng("prop" + slug)
    fn = f"e_{slug}"
    ns = {}
    exec(pred, ns)
    known = [n for n in range(-3, lim + 1) if ns[fn](n)]
    vals = (known[:2] + r.sample(range(-5, lim + 1), 3))
    hid = known[2:6] + r.sample(range(-20, lim * 2), 5) + [0, 1]
    C(f"c04-e-{slug}", f"È {sing}?", CH, diff, f"<p>Diciamo che {desc}.</p><p>Scrivi <code>{fn}(n)</code> che restituisce <code>True</code> se <code>n</code> è {sing}, altrimenti <code>False</code>.</p>",
      pred, ts(*vals), ts(*hid))
    nomel = f"lista_{slug}"
    C(f"c04-lista-{slug}", f"Tutti i {plur}", CH, "facile" if diff == "facile" else "medio",
      f"<p>Diciamo che {desc}.</p><p>Scrivi <code>{nomel}(n)</code> che restituisce la lista crescente dei numeri {plur} compresi tra 1 e <code>n</code> (inclusi).</p>",
      pred + f"\n\ndef {nomel}(n):\n    return [x for x in range(1, n + 1) if {fn}(x)]\n",
      ts(lim // 4, 1, lim // 2), ts(0, lim, r.randint(lim // 3, lim)))
    nomec = f"conta_{slug}"
    a1, b1 = sorted(r.sample(range(1, lim), 2))
    C(f"c04-conta-{slug}", f"Quanti {plur}?", CH, "medio",
      f"<p>Diciamo che {desc}.</p><p>Scrivi <code>{nomec}(a, b)</code> che restituisce <b>quanti</b> numeri {plur} ci sono nell'intervallo <code>[a, b]</code>, estremi inclusi. Se <code>a &gt; b</code> l'intervallo è vuoto.</p>",
      pred + f"\n\ndef {nomec}(a, b):\n    c = 0\n    for x in range(a, b + 1):\n        if {fn}(x):\n            c += 1\n    return c\n",
      ts((1, lim // 3), (a1, b1), (10, 5)), ts((1, lim), (-10, 10), (lim // 2, lim // 2 + 37), (7, 7)))
    nomek = f"kesimo_{slug}"
    C(f"c04-kesimo-{slug}", f"Il k-esimo {sing}", CH, "medio" if diff == "facile" else "difficile",
      f"<p>Diciamo che {desc}.</p><p>Scrivi <code>{nomek}(k)</code> che restituisce il <code>k</code>-esimo numero {sing} (contando da <code>k = 1</code>), "
      f"cercando tra gli interi positivi in ordine crescente. Usa un ciclo <code>while</code>: non sai in anticipo dove fermarti.</p>",
      pred + f"\n\ndef {nomek}(k):\n    n = 0\n    while k > 0:\n        n += 1\n        if {fn}(n):\n            k -= 1\n    return n\n",
      ts(1, 2, min(kmax, 5)), ts(*sorted({3, kmax, max(1, kmax // 2), max(1, kmax - 1)})))
    nomep = f"precedente_{slug}"
    C(f"c04-prec-{slug}", f"Il {sing} più vicino", CH, "medio",
      f"<p>Diciamo che {desc}.</p><p>Scrivi <code>{nomep}(n)</code> che restituisce il <b>più grande</b> numero {sing} minore o uguale a <code>n</code>, "
      f"cercando tra gli interi positivi. Se non ce n'è nessuno restituisci <code>None</code>.</p>",
      pred + f"\n\ndef {nomep}(n):\n    while n >= 1:\n        if {fn}(n):\n            return n\n        n -= 1\n    return None\n",
      ts(lim // 2, known[1] if len(known) > 1 else 3, 0), ts(lim, -4, r.randint(1, lim), known[0] if known else 1))

# ---------------------------------------------------------------- esercizi classici sui cicli
def E(id, title, diff, text, ref, tests, hidden=()):
    C("c04-" + id, title, CH, diff, text, ref, tests, hidden)


E("serie-armonica", "Serie armonica", "facile", "<p>Scrivi <code>armonica(n)</code> che restituisce la somma 1 + 1/2 + 1/3 + … + 1/n (un float). Per <code>n = 0</code> restituisci <code>0.0</code>.</p>", '''
def armonica(n):
    s = 0.0
    for k in range(1, n + 1):
        s += 1 / k
    return s
''', ts(1, 4, 10), ts(0, 100, 2))

E("fattoriale", "Fattoriale con un ciclo", "facile", "<p>Scrivi <code>fattoriale(n)</code> che calcola n! = 1·2·…·n con un ciclo (0! = 1).</p>", '''
def fattoriale(n):
    p = 1
    for k in range(2, n + 1):
        p *= k
    return p
''', ts(0, 5, 10), ts(1, 20, 3))

E("mcd", "Massimo comun divisore", "facile", "<p>Scrivi <code>mcd(a, b)</code> con l'<b>algoritmo di Euclide</b>: finché <code>b</code> non è 0, sostituisci <code>(a, b)</code> con <code>(b, a % b)</code>. Gli argomenti sono interi positivi.</p>", '''
def mcd(a, b):
    while b:
        a, b = b, a % b
    return a
''', ts((12, 18), (17, 5), (100, 75)), ts((1, 1), (270, 192), (13, 26), (1071, 462)))

E("mcm", "Minimo comune multiplo", "facile", "<p>Scrivi <code>mcm(a, b)</code> che restituisce il minimo comune multiplo di due interi positivi (suggerimento: <code>a·b / mcd(a, b)</code>, ma restituisci un <b>int</b>).</p>", '''
def mcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    return a * b // x
''', ts((4, 6), (5, 7), (12, 18)), ts((1, 9), (21, 6), (100, 100)))

E("collatz", "Congettura di Collatz", "facile", "<p>Partendo da <code>n ≥ 1</code>: se è pari dividilo per 2, se è dispari sostituiscilo con 3n+1. Scrivi <code>collatz(n)</code> che restituisce quanti passi servono per arrivare a 1.</p>", '''
def collatz(n):
    passi = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        passi += 1
    return passi
''', ts(1, 6, 7), ts(27, 97, 2, 871))

E("collatz-sequenza", "Sequenza di Collatz", "facile", "<p>Come in <i>Congettura di Collatz</i>, ma <code>sequenza_collatz(n)</code> restituisce la <b>lista</b> di tutti i valori, da <code>n</code> fino a 1 compreso.</p>", '''
def sequenza_collatz(n):
    s = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        s.append(n)
    return s
''', ts(1, 6, 3), ts(7, 16, 11))

E("radice-digitale", "Radice digitale", "medio", "<p>Somma le cifre di <code>n ≥ 0</code>, poi le cifre del risultato, e così via finché resta <b>una sola cifra</b>. Scrivi <code>radice_digitale(n)</code>.</p>", '''
def radice_digitale(n):
    while n >= 10:
        n = sum(int(c) for c in str(n))
    return n
''', ts(16, 942, 7), ts(0, 132189, 493193, 999999999999))

E("inverti-cifre", "Cifre al contrario", "facile", "<p>Scrivi <code>inverti(n)</code> che restituisce l'intero con le cifre di <code>n ≥ 0</code> in ordine inverso, <b>senza</b> convertire in stringa: usa <code>% 10</code> e <code>// 10</code>. (1230 → 321)</p>", '''
def inverti(n):
    r = 0
    while n > 0:
        r = r * 10 + n % 10
        n //= 10
    return r
''', ts(1234, 1230, 7), ts(0, 1000001, 908070))

E("base-b", "Cambio di base", "medio", "<p>Scrivi <code>in_base(n, b)</code> che restituisce la stringa che rappresenta <code>n ≥ 0</code> in base <code>b</code> (2 ≤ b ≤ 16), usando le cifre <code>0123456789ABCDEF</code>. Per <code>n = 0</code> restituisci <code>'0'</code>.</p>", '''
def in_base(n, b):
    cifre = '0123456789ABCDEF'
    s = ''
    while n > 0:
        s = cifre[n % b] + s
        n //= b
    return s or '0'
''', ts((10, 2), (255, 16), (0, 7)), ts((1, 2), (4095, 16), (100, 3), (35, 8)))

E("da-base", "Dalla base b", "medio", "<p>Scrivi <code>da_base(s, b)</code> che converte la stringa <code>s</code> (cifre <code>0-9</code> e <code>A-F</code> maiuscole) da base <code>b</code> a intero, con un ciclo (non usare <code>int(s, b)</code>).</p>", '''
def da_base(s, b):
    n = 0
    for c in s:
        n = n * b + '0123456789ABCDEF'.index(c)
    return n
''', ts(("1010", 2), ("FF", 16), ("0", 5)), ts(("777", 8), ("ABC", 16), ("1", 2), ("2120", 3)))

E("tabellina", "Tabellina", "facile", "<p>Scrivi <code>tabellina(n, k)</code> che restituisce la lista <code>[n·1, n·2, …, n·k]</code>.</p>", '''
def tabellina(n, k):
    return [n * i for i in range(1, k + 1)]
''', ts((3, 5), (7, 1), (2, 0)), ts((12, 12), (-1, 3)))

E("quadrato-asterischi", "Quadrato vuoto", "medio", "<p>Scrivi <code>quadrato(n)</code> che restituisce una stringa con un quadrato <code>n × n</code> disegnato con <code>*</code> sul bordo e spazi all'interno; le righe sono separate da <code>'\\n'</code> (nessun a capo finale). Per <code>n = 3</code>: <code>'***\\n* *\\n***'</code>.</p>", '''
def quadrato(n):
    righe = []
    for i in range(n):
        if i in (0, n - 1):
            righe.append('*' * n)
        else:
            righe.append('*' + ' ' * (n - 2) + '*')
    return '\\n'.join(righe)
''', ts(3, 1, 4), ts(2, 6))

E("triangolo-numeri", "Triangolo di numeri", "facile", "<p>Scrivi <code>triangolo(n)</code> che restituisce una stringa di <code>n</code> righe: la riga <code>i</code> (da 1) contiene i numeri da 1 a <code>i</code> separati da uno spazio. Righe separate da <code>'\\n'</code>. Per <code>n = 3</code>: <code>'1\\n1 2\\n1 2 3'</code>.</p>", '''
def triangolo(n):
    return '\\n'.join(' '.join(str(k) for k in range(1, i + 1)) for i in range(1, n + 1))
''', ts(3, 1, 0), ts(5, 10))

E("piramide", "Piramide", "medio", "<p>Scrivi <code>piramide(n)</code> che restituisce una piramide di <code>*</code> alta <code>n</code>: la riga <code>i</code> (da 0) ha <code>n-1-i</code> spazi e poi <code>2i+1</code> asterischi (niente spazi a destra). Righe separate da <code>'\\n'</code>.</p>", '''
def piramide(n):
    return '\\n'.join(' ' * (n - 1 - i) + '*' * (2 * i + 1) for i in range(n))
''', ts(3, 1, 2), ts(5, 0))

E("fizzbuzz", "FizzBuzz", "facile", "<p>Scrivi <code>fizzbuzz(n)</code> che restituisce una lista di stringhe per i numeri da 1 a <code>n</code>: <code>'FizzBuzz'</code> se il numero è multiplo di 15, <code>'Fizz'</code> se multiplo di 3, <code>'Buzz'</code> se multiplo di 5, altrimenti il numero come stringa.</p>", '''
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append('FizzBuzz')
        elif i % 3 == 0:
            out.append('Fizz')
        elif i % 5 == 0:
            out.append('Buzz')
        else:
            out.append(str(i))
    return out
''', ts(5, 15, 1), ts(0, 31))

E("multipli-3-5", "Multipli di 3 o di 5", "facile", "<p>Scrivi <code>somma_multipli(n)</code> che restituisce la somma di tutti i numeri <b>minori</b> di <code>n</code> che sono multipli di 3 o di 5.</p>", '''
def somma_multipli(n):
    return sum(x for x in range(n) if x % 3 == 0 or x % 5 == 0)
''', ts(10, 16, 1), ts(1000, 3, 6))

E("leibniz", "Pi greco con Leibniz", "medio", "<p>π/4 = 1 − 1/3 + 1/5 − 1/7 + … Scrivi <code>pi_leibniz(n)</code> che somma i primi <code>n</code> termini e restituisce l'approssimazione di π (cioè 4 volte la somma).</p>", '''
def pi_leibniz(n):
    s = 0.0
    for k in range(n):
        s += (-1) ** k / (2 * k + 1)
    return 4 * s
''', ts(1, 2, 10), ts(1000, 0))

E("newton", "Radice con Newton", "medio", "<p>Per calcolare √a (a &gt; 0) parti da <code>x = a</code> e ripeti <code>x = (x + a/x) / 2</code> finché due valori consecutivi differiscono meno di <code>1e-12</code>. Scrivi <code>radice(a)</code>.</p>", '''
def radice(a):
    x = a
    while True:
        y = (x + a / x) / 2
        if abs(y - x) < 1e-12:
            return y
        x = y
''', ts(4, 2, 0.25), ts(1e6, 10, 1))

E("conta-cifra", "Quante volte la cifra", "medio", "<p>Scrivi <code>conta_cifra(n, d)</code> che restituisce quante volte la cifra <code>d</code> compare scrivendo tutti i numeri da 1 a <code>n</code>.</p>", '''
def conta_cifra(n, d):
    return sum(str(x).count(str(d)) for x in range(1, n + 1))
''', ts((13, 1), (100, 0), (9, 7)), ts((1000, 1), (55, 5)))

E("trattini", "Numeri col trattino", "facile", "<p>Scrivi <code>trattini(n)</code> che restituisce la stringa <code>'1-2-3-…-n'</code>. Per <code>n = 0</code> la stringa è vuota.</p>", '''
def trattini(n):
    return '-'.join(str(i) for i in range(1, n + 1))
''', ts(5, 1, 0), ts(12,))

E("passi-zero", "Fino a zero", "facile", "<p>Partendo da <code>n ≥ 0</code>: se è pari dividilo per 2, se è dispari sottrai 1. Scrivi <code>passi_zero(n)</code> che conta i passi per arrivare a 0.</p>", '''
def passi_zero(n):
    passi = 0
    while n > 0:
        n = n // 2 if n % 2 == 0 else n - 1
        passi += 1
    return passi
''', ts(14, 8, 0), ts(123, 1, 1023))

E("raddoppio", "Raddoppiare il capitale", "facile", "<p>Un capitale cresce del <code>t</code>% all'anno (interesse composto). Scrivi <code>anni_raddoppio(t)</code> che restituisce dopo quanti anni interi il capitale è <b>almeno</b> raddoppiato (t &gt; 0).</p>", '''
def anni_raddoppio(t):
    c, anni = 1.0, 0
    while c < 2:
        c *= 1 + t / 100
        anni += 1
    return anni
''', ts(10, 100, 7), ts(1, 3.5, 50))

E("risparmio", "Piano di risparmio", "medio", "<p>Ogni mese versi <code>rata</code> euro su un conto che rende <code>t</code>% all'anno, accreditato ogni mese come <code>t/12</code>% sul saldo (prima interessi, poi versamento). Scrivi <code>saldo(rata, t, mesi)</code> che restituisce il saldo finale arrotondato a 2 decimali con <code>round</code>.</p>", '''
def saldo(rata, t, mesi):
    s = 0.0
    for _ in range(mesi):
        s = s * (1 + t / 1200) + rata
    return round(s, 2)
''', ts((100, 0, 12), (100, 12, 2), (50, 6, 0)), ts((200, 3, 120), (1, 100, 24)))

E("pari-dispari-cifre", "Cifre pari e dispari", "facile", "<p>Scrivi <code>pari_dispari(n)</code> che restituisce la tupla <code>(quante cifre pari, quante cifre dispari)</code> dell'intero <code>n ≥ 0</code>.</p>", '''
def pari_dispari(n):
    p = sum(int(c) % 2 == 0 for c in str(n))
    return p, len(str(n)) - p
''', ts(123456, 0, 1357), ts(2468, 10203040))

E("rle", "Run-length encoding", "medio", "<p>Scrivi <code>rle(s)</code> che comprime la stringa: ogni gruppo di caratteri uguali consecutivi diventa il carattere seguito dalla lunghezza del gruppo. <code>'aaabcc'</code> → <code>'a3b1c2'</code>.</p>", '''
def rle(s):
    out, i = '', 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out += s[i] + str(j - i)
        i = j
    return out
''', ts("aaabcc", "", "abc"), ts("zzzzzzzzzzzz", "aabbaa", "x"))

E("rle-decode", "Decompressione", "medio", "<p>Inverso di <i>Run-length encoding</i>: scrivi <code>espandi(s)</code> che riceve stringhe come <code>'a3b1c12'</code> (carattere non numerico seguito da un numero, anche di più cifre) e restituisce la stringa espansa.</p>", '''
def espandi(s):
    out, i = '', 0
    while i < len(s):
        c = s[i]
        i += 1
        num = ''
        while i < len(s) and s[i].isdigit():
            num += s[i]
            i += 1
        out += c * int(num)
    return out
''', ts("a3b1c2", "", "x10"), ts("a1b2c3d4", "z12y1"))

E("piu-frequente", "Il carattere più frequente", "medio", "<p>Scrivi <code>piu_frequente(s)</code> che restituisce il carattere che compare più volte nella stringa non vuota <code>s</code>; in caso di parità, quello che compare <b>per primo</b> nella stringa.</p>", '''
def piu_frequente(s):
    best = s[0]
    for c in s:
        if s.count(c) > s.count(best):
            best = c
    return best
''', ts("programmazione", "abc", "aabbbcc"), ts("x", "zzyyyx", "mississippi"))

E("prefisso-comune", "Prefisso comune", "medio", "<p>Scrivi <code>prefisso(parole)</code> che restituisce il più lungo prefisso comune a tutte le stringhe della lista (vuota se la lista è vuota).</p>", '''
def prefisso(parole):
    if not parole:
        return ''
    p = parole[0]
    for w in parole[1:]:
        while not w.startswith(p):
            p = p[:-1]
    return p
''', ts((["programma", "progetto", "prova"],), (["casa", "cane"],), ([],)), ts((["uno"],), (["abc", "xyz"],), (["aa", "a", "aaa"],)))

E("fibonacci-fino", "Fibonacci fino a n", "facile", "<p>Scrivi <code>fibonacci(n)</code> che restituisce la lista dei numeri di Fibonacci (1, 1, 2, 3, 5, …) <b>minori o uguali</b> a <code>n</code>.</p>", '''
def fibonacci(n):
    out, a, b = [], 1, 1
    while a <= n:
        out.append(a)
        a, b = b, a + b
    return out
''', ts(10, 1, 0), ts(100, 2, 1000))

E("fattori-primi", "Scomposizione", "medio", "<p>Scrivi <code>fattori(n)</code> che restituisce la lista crescente dei fattori primi di <code>n ≥ 2</code>, <b>con ripetizione</b>: <code>fattori(12)</code> → <code>[2, 2, 3]</code>.</p>", '''
def fattori(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out
''', ts(12, 17, 100), ts(2, 1024, 9973, 600851))

E("divisori", "Tutti i divisori", "facile", "<p>Scrivi <code>divisori(n)</code> che restituisce la lista crescente di tutti i divisori positivi di <code>n ≥ 1</code>.</p>", '''
def divisori(n):
    return [d for d in range(1, n + 1) if n % d == 0]
''', ts(12, 1, 13), ts(36, 100))

E("k-divisori", "Il primo con k divisori", "difficile", "<p>Scrivi <code>primo_con_divisori(k)</code> che restituisce il più piccolo intero positivo che ha <b>esattamente</b> <code>k</code> divisori (k ≥ 1).</p>", '''
def primo_con_divisori(k):
    n = 1
    while sum(1 for d in range(1, n + 1) if n % d == 0) != k:
        n += 1
    return n
''', ts(1, 2, 6), ts(4, 8, 12))

E("binario-uni", "Uni consecutivi", "medio", "<p>Scrivi <code>max_uni(n)</code> che restituisce la lunghezza della più lunga sequenza di <code>1</code> consecutivi nella rappresentazione binaria di <code>n ≥ 0</code>.</p>", '''
def max_uni(n):
    best = cur = 0
    while n:
        cur = cur + 1 if n % 2 else 0
        best = max(best, cur)
        n //= 2
    return best
''', ts(13, 7, 0), ts(1775, 1023, 1024))

E("parole-lunghe", "Parole lunghe", "facile", "<p>Scrivi <code>parole_lunghe(frase, k)</code> che conta le parole (separate da spazi) con <b>più</b> di <code>k</code> caratteri.</p>", '''
def parole_lunghe(frase, k):
    c = 0
    for w in frase.split():
        if len(w) > k:
            c += 1
    return c
''', ts(("il gatto mangia la pappa", 3), ("", 0), ("a bb ccc", 2)), ts(("uno  due   tre", 2), ("supercalifragilistico", 20)))

E("sentinella", "Media fino alla sentinella", "facile", "<p><code>valori</code> è una lista di numeri che termina (prima o poi) con il valore sentinella <code>-1</code>: i valori dopo il primo <code>-1</code> vanno ignorati. Scrivi <code>media_sentinella(valori)</code> che restituisce la media dei valori prima della sentinella (<code>0</code> se non ce ne sono).</p>", '''
def media_sentinella(valori):
    somma = n = 0
    for v in valori:
        if v == -1:
            break
        somma += v
        n += 1
    return somma / n if n else 0
''', ts(([4, 6, 8, -1, 100],), ([-1, 5],), ([1, 2, -1],)), ts(([10, -1],), ([3, 3, 3, 3, -1, -1],)))

E("cifra-max", "La cifra più grande", "facile", "<p>Scrivi <code>cifra_max(n)</code> che restituisce la cifra più grande dell'intero <code>n ≥ 0</code> usando <code>%</code> e <code>//</code> in un ciclo.</p>", '''
def cifra_max(n):
    m = n % 10
    while n > 0:
        m = max(m, n % 10)
        n //= 10
    return m
''', ts(3819, 0, 7), ts(1111, 90009, 123456789))

E("numeri-primi-gemelli", "Primi gemelli", "medio", "<p>Due primi sono <b>gemelli</b> se differiscono di 2 (3 e 5, 11 e 13). Scrivi <code>gemelli(n)</code> che restituisce la lista delle coppie <code>(p, p+2)</code> di primi gemelli con <code>p + 2 ≤ n</code>.</p>", '''
def gemelli(n):
    def primo(x):
        return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))
    return [(p, p + 2) for p in range(2, n - 1) if primo(p) and primo(p + 2)]
''', ts(20, 5, 4), ts(100, 2))

E("goldbach", "Goldbach", "difficile", "<p>Ogni pari maggiore di 2 sembra essere somma di due primi. Scrivi <code>goldbach(n)</code> che, per <code>n</code> pari ≥ 4, restituisce la coppia <code>(p, q)</code> di primi con <code>p + q = n</code> e <code>p</code> il più piccolo possibile.</p>", '''
def goldbach(n):
    def primo(x):
        return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))
    p = 2
    while not (primo(p) and primo(n - p)):
        p += 1
    return p, n - p
''', ts(4, 28, 100), ts(6, 1000, 98))

E("scala", "Scalini", "medio", "<p>Una scala ha <code>n</code> gradini e puoi salire di 1 o 2 gradini alla volta. Scrivi <code>modi_scala(n)</code> che conta in quanti modi puoi arrivare in cima, usando un <b>ciclo</b> (non la ricorsione). <code>modi_scala(0) = 1</code>.</p>", '''
def modi_scala(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a
''', ts(1, 3, 0), ts(10, 40, 2))

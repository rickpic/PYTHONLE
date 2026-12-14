# Livello BOSS: prove lunghe nello stile dei laboratori (cartella Bottoni), più varianti nuove.
from build import C, T, rng

# ---------------------------------------------------------------- file e tag
TAGFILES = {
    "file1.txt": "drago abaco\nContenuto file 1",
    "file2.txt": "abaco bici\nIl secondo file\nsu due righe",
    "file3.txt": "bici cane drago\nterzo",
    "file4.txt": "cane\nTorta di pesce per bene",
    "file5.txt": "\nfile senza tag",
}
C("boss-tag-file", "Tag nei file", 7, "boss", """
<p>Ogni file ha nella <b>prima riga</b> una lista di tag separati da spazi; le righe successive sono il contenuto.</p>
<p>Scrivi <code>ex1(files, tag)</code> che riceve una lista di nomi di file e un tag, e restituisce un <b>dizionario</b>
che ha per chiavi i nomi dei file che contengono quel tag e per valori il loro contenuto (tutto il testo dopo la prima riga,
così com'è nel file). Se nessun file ha il tag, restituisci <code>{}</code>.</p>""", '''
def ex1(files, tag):
    r = {}
    for nome in files:
        with open(nome) as f:
            if tag in f.readline().split():
                r[nome] = f.read()
    return r
''', [T(["file1.txt", "file2.txt"], "abaco", files=TAGFILES), T(["file1.txt", "file2.txt", "file3.txt"], "bici", files=TAGFILES),
      T(["file1.txt", "file2.txt"], "drago2", files=TAGFILES)],
  [T(list(TAGFILES), "drago", files=TAGFILES), T(list(TAGFILES), "cane", files=TAGFILES), T([], "x", files=TAGFILES),
   T(["file4.txt", "file5.txt"], "pesce", files=TAGFILES)])

C("boss-tag-indice", "Indice dei tag", 7, "boss", """
<p>Come in <i>Tag nei file</i>: la prima riga di ogni file contiene i suoi tag.</p>
<p>Scrivi <code>indice(files)</code> che restituisce un dizionario <b>tag → lista dei file</b> che hanno quel tag,
con i file nell'ordine in cui compaiono in <code>files</code>. Un tag ripetuto nella stessa riga conta una volta sola.</p>""", '''
def indice(files):
    r = {}
    for nome in files:
        with open(nome) as f:
            for t in dict.fromkeys(f.readline().split()):
                r.setdefault(t, []).append(nome)
    return r
''', [T(["file1.txt", "file2.txt"], files=TAGFILES), T(["file3.txt"], files=TAGFILES)],
  [T(list(TAGFILES), files=TAGFILES), T(["a.txt"], files={"a.txt": "x x y\ncorpo"}), T([], files={})])

# ---------------------------------------------------------------- coppie di lambda
C("boss-lambda-pitagora", "Coppia di lambda", 5, "boss", """
<p>Scrivi <code>ex2()</code>, senza parametri, che restituisce una <b>coppia di funzioni lambda</b> <code>(f, g)</code>.</p>
<ul><li><code>f(c1, c2, c3, k)</code> prende il più grande dei tre numeri <code>c1, c2, c3</code> (diciamo <code>m</code>)
e restituisce <code>True</code> se <code>m**k</code> è uguale alla somma delle potenze <code>k</code>-esime degli altri due.</li>
<li><code>g(l)</code> prende una lista di stringhe e restituisce una <b>nuova</b> lista in cui, in ogni stringa,
la <b>prima</b> <code>'o'</code> è sostituita da <code>'0'</code>.</li></ul>""", '''
def ex2():
    f = lambda c1, c2, c3, k: 2 * max(c1, c2, c3) ** k == c1 ** k + c2 ** k + c3 ** k
    g = lambda l: [s.replace('o', '0', 1) for s in l]
    return f, g
''', [T(setup="f, g = ex2()", code="f(3.0, 5.0, 4.0, 2.0)"), T(setup="f, g = ex2()", code="f(1.0, 2.0, 3.0, 2.0)"),
      T(setup="f, g = ex2()", code="g(['otto', 'fatto', 'ciao'])")],
  [T(setup="f, g = ex2()", code="f(5.0, 3.0, 4.0, 2.0)"), T(setup="f, g = ex2()", code="f(1.0, 2.0, 3.0, 1.0)"),
   T(setup="f, g = ex2()", code="f(2.0, 2.0, 2.0, 3.0)"), T(setup="f, g = ex2()", code="g([])"),
   T(setup="f, g = ex2()", code="g(['oooo', 'xyz', 'Oo'])"), T(setup="f, g = ex2()\nl = ['po']\ng(l)", code="l")])

C("boss-lambda-somme", "Coppia di funzioni", 5, "boss", """
<p>Scrivi <code>ex5()</code>, senza parametri, che restituisce una coppia di funzioni <code>(f, g)</code>.</p>
<ul><li><code>f(c1, c2, c3, k)</code> restituisce <code>True</code> se la somma di <b>almeno due</b> dei numeri
<code>c1, c2, c3</code> (una coppia qualsiasi, oppure tutti e tre) è uguale a <code>k</code>.</li>
<li><code>g(l)</code> prende una lista di stringhe e restituisce una nuova lista in cui ogni <code>'o'</code> è sostituita da
<code>'.'</code>, con le stringhe in <b>ordine inverso</b>.</li></ul>
<p>Esempio: <code>g(['ciao', 'sapienza'])</code> → <code>['sapienza', 'cia.']</code>.</p>""", '''
def ex5():
    def f(c1, c2, c3, k):
        return k in (c1 + c2, c1 + c3, c2 + c3, c1 + c2 + c3)
    def g(l):
        return [s.replace('o', '.') for s in l[::-1]]
    return f, g
''', [T(setup="f, g = ex5()", code="f(1.0, 2.0, 3.0, 4.0)"), T(setup="f, g = ex5()", code="f(1.0, 2.0, 3.0, 2.0)"),
      T(setup="f, g = ex5()", code="g(['ciao', 'sapienza'])")],
  [T(setup="f, g = ex5()", code="f(1.0, 2.0, 3.0, 6.0)"), T(setup="f, g = ex5()", code="f(0.5, 0.25, 9.0, 0.75)"),
   T(setup="f, g = ex5()", code="f(1.0, 1.0, 1.0, 1.0)"), T(setup="f, g = ex5()", code="g(['oro', '', 'boo', 'x'])"),
   T(setup="f, g = ex5()\nl = ['ok', 'no']\ng(l)", code="l")])

C("boss-lambda-tris", "Tre lambda", 5, "boss", """
<p>Scrivi <code>tre()</code> che restituisce una <b>tupla di tre funzioni</b> <code>(media, pari, iniziali)</code>, definite con <code>lambda</code>:</p>
<ul><li><code>media(l)</code>: media aritmetica della lista di numeri <code>l</code> (<code>0</code> se è vuota);</li>
<li><code>pari(l)</code>: lista dei numeri pari di <code>l</code>, in ordine <b>decrescente</b>;</li>
<li><code>iniziali(frase)</code>: stringa con l'iniziale <b>maiuscola</b> di ogni parola della frase.</li></ul>""", '''
def tre():
    media = lambda l: sum(l) / len(l) if l else 0
    pari = lambda l: sorted((x for x in l if x % 2 == 0), reverse=True)
    iniziali = lambda frase: ''.join(p[0].upper() for p in frase.split())
    return media, pari, iniziali
''', [T(setup="media, pari, iniziali = tre()", code="media([1, 2, 3, 4])"),
      T(setup="media, pari, iniziali = tre()", code="pari([5, 8, 2, 7, 10])"),
      T(setup="media, pari, iniziali = tre()", code="iniziali('fondamenti di programmazione')")],
  [T(setup="media, pari, iniziali = tre()", code="media([])"), T(setup="media, pari, iniziali = tre()", code="pari([1, 3])"),
   T(setup="media, pari, iniziali = tre()", code="pari([-2, 0, 4, -6])"),
   T(setup="media, pari, iniziali = tre()", code="iniziali('  tanti   spazi qui ')"),
   T(setup="media, pari, iniziali = tre()", code="media([2.5, 3.5])")])

# ---------------------------------------------------------------- sottostringhe
C("boss-alternata", "Sottostringa senza doppie", 2, "boss", """
<p>Scrivi <code>ex3(s)</code> che restituisce una coppia <code>(t, c)</code>:</p>
<ul><li><code>t</code> è la sottostringa (contigua) <b>più lunga</b> di <code>s</code> in cui due caratteri consecutivi non sono mai uguali;
se ce n'è più d'una, la prima da sinistra;</li><li><code>c</code> è la lunghezza di <code>t</code>.</li></ul>
<p>Esempi: <code>'abbazia'</code> → <code>('bazia', 5)</code>, <code>'attacco'</code> → <code>('tac', 3)</code>. Per la stringa vuota → <code>('', 0)</code>.</p>""", '''
def ex3(s):
    best = cur = s[:1]
    for c in s[1:]:
        cur = cur + c if c != cur[-1] else c
        if len(cur) > len(best):
            best = cur
    return best, len(best)
''', [T("abbazia"), T("attacco"), T("aaabbccbacddabcdaadadaddadadadadaad")],
  [T(""), T("x"), T("aaaa"), T("abcdef"), T("aabbaabb"), T("mississippi")])

C("boss-crescente", "Sottostringa crescente", 2, "boss", """
<p>Scrivi <code>crescente(s)</code> che restituisce la coppia <code>(t, c)</code> dove <code>t</code> è la sottostringa
contigua più lunga di <code>s</code> i cui caratteri sono in ordine <b>strettamente crescente</b> (per codice, cioè
confrontati con <code>&lt;</code>) e <code>c</code> la sua lunghezza. A parità, la prima da sinistra.</p>""", '''
def crescente(s):
    best = cur = s[:1]
    for c in s[1:]:
        cur = cur + c if c > cur[-1] else c
        if len(cur) > len(best):
            best = cur
    return best, len(best)
''', [T("abcabcd"), T("zyx"), T("aceg")], [T(""), T("abzabcdy"), T("aabbcc"), T("ABCabc"), T("0123x0")])

C("boss-vocali-split", "Taglia sulle vocali", 2, "boss", """
<p>Scrivi <code>ex3(s)</code> che divide la stringa in base alle sue vocali (<code>aeiou</code>, maiuscole comprese):</p>
<ul><li>nessuna vocale → restituisci la stringa vuota <code>''</code>;</li>
<li>una sola vocale → restituisci l'intera stringa;</li>
<li>numero <b>pari</b> <code>n</code> di vocali → una tupla di due stringhe: la prima arriva fino alla vocale numero <code>n/2</code> (inclusa), la seconda è il resto;</li>
<li>numero <b>dispari</b> <code>n</code> → una tupla di tre stringhe: fino alla vocale numero <code>n//2</code> (inclusa), poi fino alla vocale mediana (inclusa), poi il resto.</li></ul>
<p>Esempio: <code>'abcdefghiigluoaolobb'</code> (9 vocali) → <code>('abcdefghii', 'glu', 'oaolobb')</code>.</p>""", '''
def ex3(s):
    v = [i for i, c in enumerate(s) if c.lower() in 'aeiou']
    n = len(v)
    if n == 0:
        return ''
    if n == 1:
        return s
    a = v[n // 2 - 1] + 1
    if n % 2 == 0:
        return s[:a], s[a:]
    b = v[n // 2] + 1
    return s[:a], s[a:b], s[b:]
''', [T("abcdefghiigluooo"), T("abcdefghiigluoaolobb"), T("bcdefgwtw")],
  [T("abcdeifghil"), T("kjhgtrwbnmsxcvbnm"), T("aeiouAEIOUa"), T(""), T("ae"), T("xax")])

C("boss-tokenizer", "Tokenizer", 7, "boss", """
<p>Scrivi <code>ex4(seq)</code> che analizza la stringa ed estrae, nell'ordine, operatori, numeri e identificatori,
restituendo una lista di coppie:</p>
<ul><li>operatori <code>+ - * //</code> → <code>('PLUS', '+')</code>, <code>('MINUS', '-')</code>, <code>('TIMES', '*')</code>, <code>('DIV', '//')</code>;</li>
<li>una sequenza di sole cifre tra operatori (o inizio/fine) → <code>('NUM', x)</code>;</li>
<li>una sequenza di caratteri alfanumerici che non sono tutti cifre → <code>('ID', y)</code>.</li></ul>
<p>Se la stringa contiene un carattere non previsto (per esempio uno spazio, <code>$</code> o una <code>/</code> da sola),
la funzione deve <b>sollevare un'eccezione</b>.</p>""", '''
def ex4(seq):
    ops = {'+': 'PLUS', '-': 'MINUS', '*': 'TIMES', '//': 'DIV'}
    out, tok, i = [], '', 0
    while i < len(seq):
        op = '//' if seq.startswith('//', i) else seq[i]
        if op in ops:
            if tok:
                out.append(('NUM' if tok.isdigit() else 'ID', tok))
                tok = ''
            out.append((ops[op], op))
            i += len(op)
        elif seq[i].isalnum():
            tok += seq[i]
            i += 1
        else:
            raise ValueError('carattere non valido: ' + seq[i])
    if tok:
        out.append(('NUM' if tok.isdigit() else 'ID', tok))
    return out
''', [T("2+pippo*minnie//5"), T("pippo*minnie*pluto+23//42+paperino"), T("2+$", anyexc=True)],
  [T(""), T("x"), T("a1-1a"), T("3/4", anyexc=True), T("a + b", anyexc=True), T("12//3//4"), T("-5")])

C("boss-tokenizer-parentesi", "Tokenizer con parentesi", 7, "boss", """
<p>Estendi il tokenizer: oltre a <code>+ - * //</code> (<code>PLUS MINUS TIMES DIV</code>) riconosci <code>**</code> → <code>('POW', '**')</code>,
<code>(</code> → <code>('LPAR', '(')</code> e <code>)</code> → <code>('RPAR', ')')</code>. Attenzione: <code>**</code> va riconosciuto prima di <code>*</code>.</p>
<p>Numeri e identificatori come prima (<code>NUM</code>, <code>ID</code>). Gli <b>spazi</b> separano i token ma vengono ignorati.
Scrivi <code>token(s)</code>; se c'è un carattere non previsto, o se le parentesi non sono <b>bilanciate</b>, solleva un'eccezione.</p>""", '''
def token(s):
    ops = {'**': 'POW', '//': 'DIV', '+': 'PLUS', '-': 'MINUS', '*': 'TIMES', '(': 'LPAR', ')': 'RPAR'}
    out, tok, i, aperte = [], '', 0, 0
    def chiudi():
        nonlocal tok
        if tok:
            out.append(('NUM' if tok.isdigit() else 'ID', tok))
            tok = ''
    while i < len(s):
        op = next((o for o in ops if s.startswith(o, i)), None)
        if op:
            chiudi()
            aperte += (op == '(') - (op == ')')
            if aperte < 0:
                raise ValueError('parentesi')
            out.append((ops[op], op))
            i += len(op)
        elif s[i] == ' ':
            chiudi()
            i += 1
        elif s[i].isalnum():
            tok += s[i]
            i += 1
        else:
            raise ValueError(s[i])
    chiudi()
    if aperte:
        raise ValueError('parentesi')
    return out
''', [T("(a+2)**3"), T("x // (y - 1)"), T("(a", anyexc=True)],
  [T(""), T("2***3"), T(")(", anyexc=True), T("a ^ b", anyexc=True), T("f1 * (g2 + 33) // 4")])

# ---------------------------------------------------------------- scacchiere N-dimensionali
C("boss-passi", "Passi nella scacchiera", 6, "boss", """
<p>Una scacchiera ha <code>len(dims)</code> dimensioni (per esempio <code>dims = [5, 7]</code> è una griglia 5×7).
Scrivi <code>ex5(dims, start, end)</code> che restituisce un <b>dizionario</b>: per ogni dimensione <code>d</code> in cui
<code>start</code> ed <code>end</code> differiscono, la chiave <code>d</code> ha come valore la lista dei <b>passi unitari</b>
da fare in quella direzione. Un passo è una lista lunga quanto <code>dims</code>, con <code>1</code> o <code>-1</code> nella posizione <code>d</code> e <code>0</code> altrove.</p>
<p>Esempio: <code>ex5([5, 7], [2, 2], [0, 4])</code> → <code>{0: [[-1, 0], [-1, 0]], 1: [[0, 1], [0, 1]]}</code>.</p>""", '''
def ex5(dims, start, end):
    r = {}
    for d, (a, b) in enumerate(zip(start, end)):
        if a != b:
            passo = [0] * len(dims)
            passo[d] = 1 if b > a else -1
            r[d] = [passo[:] for _ in range(abs(b - a))]
    return r
''', [T([5, 7], [1, 1], [4, 3]), T([5, 7], [2, 2], [0, 4]), T([3, 3], [1, 1], [1, 1])],
  [T([3, 7, 5], [0, 6, 2], [2, 0, 2]), T([10], [9], [0]), T([2, 2, 2, 2], [0, 0, 0, 0], [1, 1, 1, 1])])

C("boss-applica-passi", "Applica i passi", 6, "boss", """
<p>Come in <i>Passi nella scacchiera</i>: <code>dims</code> descrive una scacchiera N-dimensionale e <code>movements</code>
è un dizionario <code>dimensione → lista di passi unitari</code>.</p>
<p>Scrivi <code>ex6(dims, start, movements)</code> che applica tutti i passi a partire da <code>start</code> e restituisce la
posizione d'arrivo (una lista). Se l'arrivo è <b>fuori</b> dalla scacchiera (coordinate da 0 a <code>dims[d]-1</code>),
restituisci <code>[]</code>.</p>""", '''
def ex6(dims, start, movements):
    pos = list(start)
    for passi in movements.values():
        for p in passi:
            pos = [x + y for x, y in zip(pos, p)]
    return pos if all(0 <= x < d for x, d in zip(pos, dims)) else []
''', [T([5, 7], [1, 1], {0: [[1, 0]] * 3, 1: [[0, 1]] * 2}), T([5, 7], [2, 2], {0: [[-1, 0]] * 3}), T([4, 4], [0, 0], {})],
  [T([3, 3, 3], [1, 1, 1], {2: [[0, 0, 1]], 0: [[-1, 0, 0]]}), T([2], [0], {0: [[1], [1]]}), T([6, 6], [5, 5], {1: [[0, -1]] * 5})])

C("boss-punto-ndim", "Punto nello spazio", 6, "boss", """
<p>Scrivi <code>ex3(p, a, b)</code>: <code>p</code> è un punto in <i>n</i> dimensioni, <code>a</code> e <code>b</code> due vertici
opposti di un iper-rettangolo. Restituisci <code>True</code> se, in <b>ogni</b> dimensione, la coordinata di <code>p</code> è
compresa (estremi inclusi) tra quelle di <code>a</code> e <code>b</code>. Attenzione: <code>a[i]</code> può essere maggiore di <code>b[i]</code>.</p>
<p>Le liste possono avere lunghezze diverse: allunga le più corte <b>ripetendole</b> per intero (e tagliando) fino alla lunghezza della più lunga.
Esempio: <code>[12, 3]</code> portata a lunghezza 5 diventa <code>[12, 3, 12, 3, 12]</code>.</p>""", '''
def ex3(p, a, b):
    n = max(len(p), len(a), len(b))
    lungo = lambda l: (l * n)[:n]
    return all(min(x, y) <= v <= max(x, y) for v, x, y in zip(lungo(p), lungo(a), lungo(b)))
''', [T([3, 5, 5], [-1, 3, 5], [12, 10, 7]), T([3, 5, 5], [-1, 10, 5], [12, 3, 7]), T([0, 5, 10, 100], [-1, 10, 5, 200, 32], [12, 3])],
  [T([0], [0], [0]), T([13, 5, 5], [-1, 3, 5], [12, 10, 7]), T([1, 2], [0, 0, 0, 0], [5, 5, 5, 5]), T([1, 9], [0, 0, 0, 0], [5, 5, 5, 5])])

# ---------------------------------------------------------------- insiemi e transizioni
TS = [({"a"}, {"z"}, {"b"}), ({"a", "c"}, set(), {"d", "e"}), ({"x"}, set(), {"y"}), (set(), {"a"}, {"w"})]
C("boss-transizioni", "Transizioni di stato", 8, "boss", """
<p>Uno <code>state</code> è un insieme; ogni transizione in <code>ts</code> è una tupla di tre insiemi
<code>(required, forbidden, product)</code>. Una transizione è <b>applicabile</b> se <code>required</code> è sottoinsieme di
<code>state</code> e <code>forbidden</code> non ha elementi in comune con <code>state</code>.</p>
<p>Scrivi <code>ex1(state, ts)</code> che restituisce la tripla <code>(state, applied_products, r)</code>: la lista dei
<code>product</code> delle transizioni applicabili (nell'ordine di <code>ts</code>) e l'insieme <code>r</code>, unione di quei product.</p>""", '''
def ex1(state, ts):
    applied = [p for req, forb, p in ts if req <= state and not forb & state]
    return state, applied, set().union(*applied)
''', [T({"a", "c"}, TS), T({"a", "z"}, TS), T(set(), TS)],
  [T({"x", "a", "c"}, TS), T({"q"}, []), T({1, 2}, [({1}, {3}, {4}), ({2}, {1}, {5}), ({1, 2}, set(), {6, 4})])])

C("boss-transizioni-consumo", "Transizioni che consumano", 8, "boss", """
<p>Variante di <i>Transizioni di stato</i>: stesse regole di applicabilità. Ora però il nuovo insieme <code>r</code> è l'unione
dei <code>product</code> applicati con l'insieme <code>c</code>, cioè gli elementi di <code>state</code> che <b>non</b> stanno
in nessun <code>required</code> delle transizioni applicate (i reagenti vengono consumati).</p>
<p>Scrivi <code>ex2(state, ts)</code> che restituisce <code>(state, applied_products, r)</code>.</p>""", '''
def ex2(state, ts):
    applied = [(req, p) for req, forb, p in ts if req <= state and not forb & state]
    usati = set().union(*(req for req, _ in applied))
    prodotti = [p for _, p in applied]
    return state, prodotti, (state - usati) | set().union(*prodotti)
''', [T({"a", "c"}, TS), T({"a", "z", "k"}, TS), T({"k"}, TS)],
  [T({"x", "a", "c", "q"}, TS), T(set(), []), T({1, 2, 3}, [({1}, {9}, {4}), ({2}, {1}, {5}), ({1, 2}, set(), {6})])])

C("boss-transizioni-passi", "Simulazione in k passi", 8, "boss", """
<p>Con le regole di <i>Transizioni che consumano</i>, a ogni passo lo stato diventa il nuovo insieme <code>r</code>.</p>
<p>Scrivi <code>simula(state, ts, k)</code> che applica <code>k</code> passi e restituisce la <b>lista degli stati</b>
attraversati, compreso quello iniziale (quindi <code>k + 1</code> insiemi). Se uno stato si ripete identico al precedente,
fermati prima (lo stato non cambierà più).</p>""", '''
def simula(state, ts, k):
    stati = [state]
    for _ in range(k):
        applied = [(req, p) for req, forb, p in ts if req <= state and not forb & state]
        usati = set().union(*(req for req, _ in applied))
        nuovo = (state - usati) | set().union(*(p for _, p in applied))
        if nuovo == state:
            break
        stati.append(nuovo)
        state = nuovo
    return stati
''', [T({"a"}, [({"a"}, set(), {"b"}), ({"b"}, set(), {"c"})], 5), T({"x"}, [({"x"}, {"y"}, {"y"})], 3), T({"q"}, [], 2)],
  [T({1}, [({1}, set(), {2}), ({2}, set(), {1})], 4), T({"a", "b"}, [({"a", "b"}, set(), {"c"}), ({"c"}, set(), {"a", "b", "d"})], 3),
   T(set(), [(set(), set(), {"z"})], 3)])

# ---------------------------------------------------------------- frequenze nei file
WF = {"file1.txt": "abaco drago abaco circo 234", "file2.txt": "circo\nregione drago giroscopio",
      "file3.txt": "circo unione abaco\nquattro 234 098210 indaco", "file4.txt": "", "file5.txt": "Drago drago\n\n  drago  "}
C("boss-frequenze-file", "Frequenze nei file", 7, "boss", """
<p>Scrivi <code>ex4(files, n)</code>: conta quante volte compare ogni parola (sequenza separata da spazi o a capo) nell'insieme
dei file elencati in <code>files</code> e restituisci una lista di coppie <code>(parola, conteggio)</code> con le sole parole che
compaiono <b>almeno</b> <code>n</code> volte. <b>Qualsiasi ordine</b> della lista è accettato. Maiuscole e minuscole contano.</p>""", '''
def ex4(files, n):
    conta = {}
    for nome in files:
        with open(nome) as f:
            for w in f.read().split():
                conta[w] = conta.get(w, 0) + 1
    return [(w, c) for w, c in conta.items() if c >= n]
''', [T(["file1.txt", "file2.txt", "file3.txt"], 2, files=WF, cmp="unordered"), T(["file1.txt"], 1, files=WF, cmp="unordered"),
      T(["file4.txt"], 1, files=WF, cmp="unordered")],
  [T(list(WF), 3, files=WF, cmp="unordered"), T(["file5.txt"], 2, files=WF, cmp="unordered"), T(list(WF), 99, files=WF, cmp="unordered")])

C("boss-top-parole", "Le parole più usate", 7, "boss", """
<p>Scrivi <code>top(files, k)</code>: conta le parole in tutti i file (separando sugli spazi e <b>ignorando maiuscole/minuscole</b>,
cioè contando tutto in minuscolo) e restituisci la lista delle <code>k</code> coppie <code>(parola, conteggio)</code> più frequenti,
in ordine di conteggio <b>decrescente</b> e, a parità, in ordine alfabetico.</p>""", '''
def top(files, k):
    conta = {}
    for nome in files:
        with open(nome) as f:
            for w in f.read().lower().split():
                conta[w] = conta.get(w, 0) + 1
    return sorted(conta.items(), key=lambda p: (-p[1], p[0]))[:k]
''', [T(["file1.txt", "file2.txt", "file3.txt"], 3, files=WF), T(["file5.txt"], 5, files=WF), T(["file4.txt"], 2, files=WF)],
  [T(list(WF), 4, files=WF), T(list(WF), 0, files=WF), T(["file1.txt"], 10, files=WF)])

# ---------------------------------------------------------------- cartelle, matrici da file
DIR1 = {"cartella/input_0.txt": "3 Lorem ipsum dolorem\n2 fondamenti di programmazione\n",
        "cartella/input_1.txt": "1 ciao\n0 niente\n4 a b", "cartella/altro.txt": "5 da ignorare"}
C("boss-ripeti-righe", "Righe ripetute", 7, "boss", """
<p>Scrivi <code>ex1(dir)</code>. La cartella <code>dir</code> contiene file <code>input_0.txt</code>, <code>input_1.txt</code>, …
(ed eventualmente altri file da ignorare). Ogni riga è fatta da un intero <code>n</code>, uno spazio e poi un testo qualsiasi.</p>
<p>Per ogni <code>input_K.txt</code> crea nella stessa cartella il file <code>output_K.txt</code>: per ogni riga d'ingresso,
una riga con <code>n</code> copie del testo separate da uno spazio (riga vuota se <code>n = 0</code>), e <b>ogni riga termina con un a capo</b>.
La funzione non restituisce nulla.</p>""", '''
import os

def ex1(dir):
    for nome in os.listdir(dir):
        if nome.startswith('input_'):
            with open(os.path.join(dir, nome)) as f:
                righe = f.read().splitlines()
            with open(os.path.join(dir, nome.replace('input_', 'output_', 1)), 'w') as f:
                for r in righe:
                    n, testo = r.split(' ', 1)
                    f.write(' '.join([testo] * int(n)) + '\\n')
''', [T(files=DIR1, setup="ex1('cartella')", code="open('cartella/output_0.txt').read()"),
      T(files=DIR1, setup="ex1('cartella')", code="open('cartella/output_1.txt').read()"),
      T(files=DIR1, setup="import os\nex1('cartella')", code="sorted(os.listdir('cartella'))")],
  [T(files={"d/input_3.txt": "2 @%1249 9fas 0mgj\n3 @%1249 9fas0mgj"}, setup="ex1('d')", code="open('d/output_3.txt').read()"),
   T(files={"d/input_0.txt": ""}, setup="ex1('d')", code="open('d/output_0.txt').read()")])

DIR2 = {"dati/input_0.txt": "abc 123\nnessuna cifra\n4 gatti e 2 cani\n2023-11-01", "dati/input_1.txt": "x1\ny22\nz333",
        "dati/note.txt": "999"}
C("boss-matrice-cifre", "Matrice delle cifre", 7, "boss", """
<p>Scrivi <code>ex2(fname, count)</code> che legge il file e restituisce una <b>matrice</b> (lista di liste) con due colonne:
nella prima una riga del file (senza a capo), nella seconda il numero di <b>cifre</b> contenute in quella riga.
Le righe restano nell'ordine del file, ma escludi quelle con meno di <code>count</code> cifre.</p>""", '''
def ex2(fname, count):
    with open(fname) as f:
        righe = f.read().splitlines()
    m = []
    for r in righe:
        n = sum(c.isdigit() for c in r)
        if n >= count:
            m.append([r, n])
    return m
''', [T("dati/input_0.txt", 0, files=DIR2), T("dati/input_0.txt", 3, files=DIR2), T("dati/input_1.txt", 2, files=DIR2)],
  [T("dati/input_1.txt", 7, files=DIR2), T("dati/note.txt", 1, files=DIR2)])

C("boss-matrici-cartella", "Matrici di una cartella", 7, "boss", """
<p>Usando <code>ex2(fname, count)</code> (vedi <i>Matrice delle cifre</i>, va riscritta qui), scrivi <code>ex3(dir, count)</code>:
per ogni file della cartella il cui nome <b>inizia</b> con <code>input_</code> calcola la matrice e restituisci un dizionario
<code>nome del file → matrice</code> (la chiave è solo il nome, non il percorso).</p>""", '''
import os

def ex2(fname, count):
    with open(fname) as f:
        righe = f.read().splitlines()
    return [[r, n] for r in righe if (n := sum(c.isdigit() for c in r)) >= count]

def ex3(dir, count):
    return {n: ex2(os.path.join(dir, n), count) for n in os.listdir(dir) if n.startswith('input_')}
''', [T("dati", 1, files=DIR2), T("dati", 3, files=DIR2), T("dati", 0, files={"dati/x.txt": "1"})],
  [T("dati", 10, files=DIR2), T("dati", 0, files=DIR2)],
  starter="def ex2(fname, count):\n    pass\n\n\ndef ex3(dir, count):\n    # scrivi qui la tua soluzione\n    pass\n")

# ---------------------------------------------------------------- dizionari di relazioni
REG = [("coppola", ["apocalypseNow", "godfather"]), ("scorsese", ["goodfellas", "casino"]), ("fellini", ["dolcevita", "cabiria"]),
       ("lucas", ["indianaJones", "starWars", "americanGraffiti"]), ("spielberg", ["duel", "indianaJones", "starWars"])]
C("boss-relazioni", "Relazioni inverse", 8, "boss", """
<p>Scrivi <code>ex4(relation)</code>: <code>relation</code> è una lista di coppie <code>(elemento, lista di elementi collegati)</code>,
per esempio un regista e i suoi film. Restituisci il dizionario <b>inverso</b>: per ogni elemento collegato, la lista degli elementi
che lo citano, nell'ordine in cui compaiono in <code>relation</code>.</p>
<p>Esempio: da <code>[('lucas', ['starWars']), ('spielberg', ['duel', 'starWars'])]</code> si ottiene
<code>{'starWars': ['lucas', 'spielberg'], 'duel': ['spielberg']}</code>.</p>""", '''
def ex4(relation):
    r = {}
    for chi, elementi in relation:
        for e in elementi:
            r.setdefault(e, []).append(chi)
    return r
''', [T(REG), T([("a", ["x"]), ("b", ["x", "y"])]), T([])],
  [T([("a", [])]), T([("p", ["q", "r"]), ("q", ["p"]), ("r", ["q", "p", "r"])])])

C("boss-relazioni-comuni", "Collaborazioni", 8, "boss", """
<p>Con lo stesso formato di <i>Relazioni inverse</i> (per esempio registi e film), scrivi <code>comuni(relation)</code> che restituisce un
dizionario: per ogni coppia di elementi <b>diversi</b> che condividono almeno un collegato, la chiave è la tupla dei due nomi in
<b>ordine alfabetico</b> e il valore è l'<b>insieme</b> dei collegati in comune.</p>""", '''
def comuni(relation):
    r = {}
    for i, (a, la) in enumerate(relation):
        for b, lb in relation[i + 1:]:
            c = set(la) & set(lb)
            if c and a != b:
                r[tuple(sorted((a, b)))] = c
    return r
''', [T(REG), T([("a", ["x", "y"]), ("b", ["y"]), ("c", ["x", "y", "z"])]), T([])],
  [T([("solo", ["x"])]), T([("b", [1, 2]), ("a", [2, 3]), ("c", [4])])])

# ---------------------------------------------------------------- cubo e matrici
def cubo(c, v, eccezioni=()):
    m = [[[v] * c for _ in range(c)] for _ in range(c)]
    for i, j, k, x in eccezioni:
        m[i][j][k] = x
    return m

C("boss-cubo", "Il cubo", 6, "boss", """
<p>Scrivi <code>ex5(cube, c)</code>: <code>cube</code> è una matrice tridimensionale <code>c × c × c</code> (un cubo) di interi
fra 0 e 5. Restituisci <code>True</code> se <b>tutti</b> gli elementi <b>esterni</b> (quelli che stanno su almeno una delle sei facce)
hanno lo stesso valore. Gli elementi interni non contano.</p>""", '''
def ex5(cube, c):
    esterni = {cube[i][j][k] for i in range(c) for j in range(c) for k in range(c)
               if 0 in (i, j, k) or c - 1 in (i, j, k)}
    return len(esterni) == 1
''', [T(cubo(2, 1), 2), T(cubo(2, 1, [(1, 0, 0, 4)]), 2), T(cubo(3, 2, [(1, 1, 1, 5)]), 3)],
  [T(cubo(1, 0), 1), T(cubo(4, 3, [(2, 2, 3, 1)]), 4), T(cubo(4, 3, [(1, 2, 2, 0), (2, 1, 1, 5)]), 4), T(cubo(3, 0, [(0, 1, 1, 1)]), 3)])

C("boss-cubo-facce", "Facce uniformi", 6, "boss", """
<p>Come nel <i>cubo</i>: <code>cube</code> è un cubo <code>c × c × c</code>. Le sei facce sono quelle con <code>i = 0</code>,
<code>i = c-1</code>, <code>j = 0</code>, <code>j = c-1</code>, <code>k = 0</code>, <code>k = c-1</code>.</p>
<p>Scrivi <code>facce(cube, c)</code> che restituisce <b>quante</b> delle sei facce sono uniformi (tutti i <code>c×c</code> valori uguali).</p>""", '''
def facce(cube, c):
    lati = []
    for x in (0, c - 1):
        lati.append({cube[x][j][k] for j in range(c) for k in range(c)})
        lati.append({cube[i][x][k] for i in range(c) for k in range(c)})
        lati.append({cube[i][j][x] for i in range(c) for j in range(c)})
    return sum(len(l) == 1 for l in lati)
''', [T(cubo(2, 1), 2), T(cubo(3, 1, [(0, 0, 0, 2)]), 3), T(cubo(3, 1, [(1, 1, 1, 2)]), 3)],
  [T(cubo(3, 1, [(0, 1, 1, 2)]), 3), T(cubo(4, 0, [(0, 0, 3, 1), (3, 3, 0, 1)]), 4), T(cubo(2, 5, [(0, 0, 0, 1), (1, 1, 1, 2)]), 2)])

C("boss-toroidale", "Matrice toroidale", 6, "boss", """
<p>Scrivi <code>ex4(m)</code>: <code>m</code> è una matrice di interi positivi (almeno 2×2). Restituisci una <b>nuova</b> matrice in cui
è messo a <code>0</code> ogni elemento i cui quattro vicini (nord, sud, est, ovest) sono <b>tutti uguali tra loro</b>.
Gli altri restano invariati. Considera la matrice <b>toroidale</b>: a nord della riga 0 c'è l'ultima riga, a est dell'ultima colonna c'è la colonna 0, ecc.
Tutti i controlli si fanno sulla matrice <b>originale</b>.</p>""", '''
def ex4(m):
    R, C = len(m), len(m[0])
    out = [riga[:] for riga in m]
    for i in range(R):
        for j in range(C):
            if len({m[i - 1][j], m[(i + 1) % R][j], m[i][j - 1], m[i][(j + 1) % C]}) == 1:
                out[i][j] = 0
    return out
''', [T([[1, 1, 1, 4], [1, 3, 1, 5], [1, 1, 1, 6], [4, 5, 6, 7]]), T([[1, 1], [1, 3], [1, 4], [2, 5], [1, 6]]),
      T([[1, 1, 1, 2], [1, 3, 1, 2], [1, 1, 1, 2], [2, 2, 2, 2]])],
  [T([[1, 1, 1, 1, 1], [1, 3, 1, 4, 1], [9, 1, 9, 1, 4], [5, 6, 7, 8, 9], [9, 8, 7, 6, 5]]), T([[2, 2], [2, 2]]), T([[1, 2], [3, 4]])])

C("boss-toroidale-vita", "Un passo di vita", 6, "boss", """
<p>Gioco della vita su una griglia <b>toroidale</b> (bordi che si richiudono). <code>m</code> è una lista di liste di 0 (morta) e 1 (viva).
Ogni cella ha 8 vicini (anche in diagonale). Calcola la generazione successiva:</p>
<ul><li>una cella viva con 2 o 3 vicini vivi resta viva, altrimenti muore;</li><li>una cella morta con esattamente 3 vicini vivi nasce.</li></ul>
<p>Scrivi <code>passo(m)</code> che restituisce la nuova matrice senza modificare <code>m</code>.</p>""", '''
def passo(m):
    R, C = len(m), len(m[0])
    nuova = []
    for i in range(R):
        riga = []
        for j in range(C):
            v = sum(m[(i + a) % R][(j + b) % C] for a in (-1, 0, 1) for b in (-1, 0, 1)) - m[i][j]
            riga.append(1 if v == 3 or (m[i][j] and v == 2) else 0)
        nuova.append(riga)
    return nuova
''', [T([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0]]), T([[1, 1], [1, 1]]),
      T([[0, 0, 0], [0, 1, 0], [0, 0, 0]])],
  [T([[0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, 0], [0, 0, 0, 0]]), T([[1, 0, 1], [0, 0, 0], [1, 0, 1]])])

C("boss-serpentina", "Matrice a serpentina", 6, "boss", """
<p>Scrivi <code>ex2(n)</code>. Costruisci una matrice <code>n × n</code> con i numeri da <code>0</code> a <code>n²-1</code>: le righe di indice pari
in ordine crescente, quelle dispari in ordine decrescente (per <code>n = 4</code> la seconda riga è <code>[7, 6, 5, 4]</code>).</p>
<p>Poi estendi <b>prima le righe</b>: detta <code>s</code> la somma della riga, aggiungi <code>s // 2</code> e <code>2 * s</code>. Nelle righe di indice pari
<code>s // 2</code> va a sinistra e <code>2 * s</code> a destra; nelle dispari il contrario.</p>
<p>Poi estendi le <b>colonne</b> della matrice ottenuta allo stesso modo: nelle colonne di indice pari <code>s // 2</code> va in cima e <code>2 * s</code> in fondo;
nelle dispari il contrario. Restituisci la matrice <code>(n+2) × (n+2)</code>.</p>""", '''
def ex2(n):
    m = [list(range(i * n, i * n + n))[::1 if i % 2 == 0 else -1] for i in range(n)]
    for i, r in enumerate(m):
        s = sum(r)
        m[i] = [s // 2] + r + [2 * s] if i % 2 == 0 else [2 * s] + r + [s // 2]
    cima, fondo = [], []
    for j, col in enumerate(zip(*m)):
        s = sum(col)
        a, b = (s // 2, 2 * s) if j % 2 == 0 else (2 * s, s // 2)
        cima.append(a)
        fondo.append(b)
    return [cima] + m + [fondo]
''', [T(4), T(2), T(1)], [T(10), T(3), T(5)])

C("boss-spirale-numeri", "Matrice a spirale", 6, "boss", """
<p>Scrivi <code>spirale(n)</code> che restituisce una matrice <code>n × n</code> riempita con i numeri da <code>1</code> a <code>n²</code>
seguendo una <b>spirale oraria</b> che parte dall'angolo in alto a sinistra (prima riga verso destra, poi giù, poi verso sinistra, poi su, …).
Per <code>n = 0</code> restituisci <code>[]</code>.</p>""", '''
def spirale(n):
    m = [[0] * n for _ in range(n)]
    i = j = d = 0
    passi = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for k in range(1, n * n + 1):
        m[i][j] = k
        a, b = i + passi[d][0], j + passi[d][1]
        if not (0 <= a < n and 0 <= b < n and m[a][b] == 0):
            d = (d + 1) % 4
            a, b = i + passi[d][0], j + passi[d][1]
        i, j = a, b
    return m
''', [T(3), T(1), T(4)], [T(0), T(2), T(6)])

# ---------------------------------------------------------------- stringhe da file
RUNS = {"1_in.txt": "aaaaaabbbcddde\naabbccddeee", "2_in.txt": "amsgoawj8j914hhasjoasg\n129_,aspf",
        "3_in.txt": "aaaaaaaaaabccccccccddddddddddddddddddddddddd\neeeeeeeeeeeeeeeffghiiiiiiiiiiiiiiiiiiiiiiii\nlmno"}
C("boss-ripetizioni-esatte", "Via le ripetizioni esatte", 7, "boss", """
<p>Il file <code>fname</code> contiene una stringa per riga. Scrivi <code>ex1(fname, n)</code> che restituisce la lista delle righe modificate:
in ogni riga elimina i gruppi di caratteri uguali consecutivi lunghi <b>esattamente</b> <code>n</code>.</p>
<p>Con <code>n = 3</code>: <code>'aaaaaabbbcddde'</code> → <code>'aaaaaace'</code> (spariscono <code>bbb</code> e <code>ddd</code>, ma non i sei <code>a</code>).</p>""", '''
from itertools import groupby

def ex1(fname, n):
    out = []
    with open(fname) as f:
        for riga in f.read().splitlines():
            s = ''
            for _, g in groupby(riga):
                g = ''.join(g)
                if len(g) != n:
                    s += g
            out.append(s)
    return out
''', [T("1_in.txt", 3, files=RUNS), T("2_in.txt", 1, files=RUNS), T("3_in.txt", 10, files=RUNS)],
  [T("1_in.txt", 1, files=RUNS), T("3_in.txt", 2, files=RUNS), T("x.txt", 2, files={"x.txt": ""})])

C("boss-ripetizioni-limite", "Al massimo n di fila", 7, "boss", """
<p>Il file <code>fname</code> contiene una stringa per riga. Scrivi <code>ex4(fname, n)</code> che restituisce una <b>tupla di due liste</b>:</p>
<ul><li>nella prima, ogni riga senza i gruppi di caratteri uguali consecutivi lunghi <b>più</b> di <code>n</code> (eliminati interi);</li>
<li>nella seconda, ogni riga in cui i gruppi più lunghi di <code>n</code> sono <b>accorciati</b> a <code>n</code> caratteri.</li></ul>
<p>Con <code>n = 3</code>: <code>'aaaaaabbbcddde'</code> → <code>'bbbcddde'</code> nella prima lista e <code>'aaabbbcddde'</code> nella seconda.</p>""", '''
from itertools import groupby

def ex4(fname, n):
    via, tagliate = [], []
    with open(fname) as f:
        for riga in f.read().splitlines():
            gruppi = [''.join(g) for _, g in groupby(riga)]
            via.append(''.join(g for g in gruppi if len(g) <= n))
            tagliate.append(''.join(g[:n] for g in gruppi))
    return via, tagliate
''', [T("1_in.txt", 3, files=RUNS), T("1_in.txt", 1, files=RUNS), T("2_in.txt", 2, files=RUNS)],
  [T("3_in.txt", 3, files=RUNS), T("3_in.txt", 10, files=RUNS), T("2_in.txt", 1, files=RUNS)])

C("boss-rle-file", "Compressione delle righe", 7, "boss", """
<p>Scrivi <code>comprimi(fin, fout)</code>: per ogni riga di <code>fin</code> scrivi in <code>fout</code> la sua versione compressa,
in cui ogni gruppo di caratteri uguali consecutivi diventa il carattere seguito dalla lunghezza del gruppo se questa è maggiore di 1
(<code>'aaabcc'</code> → <code>'a3bc2'</code>). Ogni riga di output termina con un a capo.
La funzione restituisce il <b>numero totale di caratteri risparmiati</b> (lunghezza originale meno compressa, sommata su tutte le righe, a capo esclusi).</p>""", '''
from itertools import groupby

def comprimi(fin, fout):
    risparmio = 0
    with open(fin) as f, open(fout, 'w') as g:
        for riga in f.read().splitlines():
            c = ''.join(k + (str(n) if (n := len(list(gr))) > 1 else '') for k, gr in groupby(riga))
            risparmio += len(riga) - len(c)
            g.write(c + '\\n')
    return risparmio
''', [T("1_in.txt", "out.txt", files=RUNS), T(files=RUNS, setup="comprimi('1_in.txt', 'out.txt')", code="open('out.txt').read()"),
      T(files=RUNS, setup="comprimi('2_in.txt', 'out.txt')", code="open('out.txt').read()")],
  [T("3_in.txt", "o.txt", files=RUNS), T(files=RUNS, setup="comprimi('3_in.txt', 'o.txt')", code="open('o.txt').read()")])

# ---------------------------------------------------------------- numeri e divisori
C("boss-perfetti", "Perfetti, abbondanti, semiperfetti", 4, "boss", """
<p>Per un intero <code>x</code> considera i suoi divisori <b>propri</b> (minori di <code>x</code>).</p>
<ul><li><b>perfetto</b>: <code>x</code> è uguale alla somma di tutti i suoi divisori propri (28 = 1+2+4+7+14);</li>
<li><b>abbondante</b>: <code>x</code> è minore di quella somma (12 &lt; 1+2+3+4+6);</li>
<li><b>semiperfetto</b>: <code>x</code> è la somma di <b>alcuni</b> (ma non tutti) i suoi divisori propri (104 = 1+4+8+13+26+52).</li></ul>
<p>Scrivi <code>ex2(n)</code> che restituisce un dizionario con chiavi <code>'abbondanti'</code>, <code>'semiperfetti'</code>, <code>'perfetti'</code> e per valori
le liste crescenti dei numeri di quel tipo tra 1 e <code>n</code>. Una chiave senza numeri <b>non</b> deve comparire.</p>""", '''
def ex2(n):
    r = {}
    for x in range(1, n + 1):
        div = [d for d in range(1, x) if x % d == 0]
        s = sum(div)
        somme = {0}
        for d in div:
            somme |= {t + d for t in somme if t + d <= x}
        if s > x:
            r.setdefault('abbondanti', []).append(x)
        if s == x:
            r.setdefault('perfetti', []).append(x)
        elif x in somme:
            r.setdefault('semiperfetti', []).append(x)
    return r
''', [T(30), T(5), T(12)], [T(1), T(104), T(200)])

C("boss-sigma", "La funzione sigma", 4, "boss", """
<p><code>sigma(x)</code> è la somma di <b>tutti</b> i divisori di <code>x</code> (compresi 1 e <code>x</code>). Un naturale <code>x</code> è:</p>
<ul><li><b>highlyAbundant</b> se <code>sigma(x) &gt; sigma(y)</code> per ogni <code>y &lt; x</code>;</li>
<li><b>superAbundant</b> se <code>sigma(x)/x &gt; sigma(y)/y</code> per ogni <code>y &lt; x</code>;</li>
<li><b>quasiPerfect</b> se <code>sigma(x) = 2x + 1</code>;</li><li><b>deficient</b> se <code>sigma(x) &lt; 2x</code>.</li></ul>
<p>Scrivi <code>ex1(n)</code> che restituisce un dizionario con le chiavi <code>"highlyAbundant"</code>, <code>"superAbundant"</code>,
<code>"quasiPerfect"</code>, <code>"deficient"</code>: per ognuna una coppia <code>(lista dei numeri da 1 a n di quel tipo, loro somma)</code>.</p>""", '''
def ex1(n):
    def sigma(x):
        return sum(d for d in range(1, x + 1) if x % d == 0)
    r = {k: [] for k in ('highlyAbundant', 'superAbundant', 'quasiPerfect', 'deficient')}
    max_s = max_r = 0
    for x in range(1, n + 1):
        s = sigma(x)
        if s > max_s:
            r['highlyAbundant'].append(x)
            max_s = s
        if s / x > max_r:
            r['superAbundant'].append(x)
            max_r = s / x
        if s == 2 * x + 1:
            r['quasiPerfect'].append(x)
        if s < 2 * x:
            r['deficient'].append(x)
    return {k: (v, sum(v)) for k, v in r.items()}
''', [T(20), T(45), T(1)], [T(130), T(2), T(60)])

C("boss-amicabili", "Numeri amicabili", 4, "boss", """
<p>Due numeri distinti <code>a &lt; b</code> sono <b>amicabili</b> se la somma dei divisori propri di <code>a</code> è <code>b</code>
e la somma dei divisori propri di <code>b</code> è <code>a</code> (per esempio 220 e 284).</p>
<p>Scrivi <code>amicabili(n)</code> che restituisce la lista delle coppie <code>(a, b)</code> con <code>b ≤ n</code>, ordinate per <code>a</code>.</p>""", '''
def amicabili(n):
    s = [0] * (n + 1)
    for d in range(1, n // 2 + 1):
        for m in range(2 * d, n + 1, d):
            s[m] += d
    return [(a, s[a]) for a in range(1, n + 1) if a < s[a] <= n and s[s[a]] == a]
''', [T(300), T(100), T(1300)], [T(3000), T(1)])

# ---------------------------------------------------------------- classifica
C("boss-classifica", "Classifica del campionato", 8, "boss", """
<p>Scrivi <code>ex3(matches)</code>. Ogni partita è una tupla <code>(casa, gol_casa, ospite, gol_ospite)</code>. Una vittoria vale 3 punti,
un pareggio 1, una sconfitta 0.</p>
<p>Restituisci la lista delle coppie <code>(squadra, punti)</code> ordinata per punti <b>decrescenti</b> e, a parità, per nome in ordine alfabetico;
le squadre che hanno sempre perso compaiono con 0 punti.</p>
<p>Il campionato è valido solo se ogni coppia di squadre ha giocato <b>esattamente</b> due partite, una in casa di ciascuna, e nessuna squadra
gioca contro sé stessa. Se non è valido restituisci <code>[]</code>.</p>""", '''
def ex3(matches):
    squadre = {m[0] for m in matches} | {m[2] for m in matches}
    partite = [(c, o) for c, _, o, _ in matches]
    if any(c == o for c, o in partite) or len(set(partite)) != len(partite):
        return []
    if len(partite) != len(squadre) * (len(squadre) - 1):
        return []
    punti = dict.fromkeys(squadre, 0)
    for c, gc, o, go in matches:
        if gc > go:
            punti[c] += 3
        elif gc < go:
            punti[o] += 3
        else:
            punti[c] += 1
            punti[o] += 1
    return sorted(punti.items(), key=lambda p: (-p[1], p[0]))
''', [T([("TeamA", 2, "TeamB", 0), ("TeamB", 1, "TeamA", 2)]), T([("TeamA", 2, "TeamB", 2), ("TeamB", 1, "TeamA", 1)]),
      T([("TeamA", 2, "TeamB", 0)])],
  [T([("TeamA", 2, "TeamB", 0), ("TeamA", 1, "TeamB", 2)]), T([("TeamA", 2, "TeamB", 0), ("TeamB", 1, "TeamC", 2)]),
   T([("TeamA", 2, "TeamB", 0), ("TeamB", 1, "TeamA", 2), ("TeamA", 1, "TeamC", 3), ("TeamC", 0, "TeamA", 1), ("TeamC", 0, "TeamB", 0), ("TeamB", 4, "TeamC", 2)]),
   T([("TeamA", 2, "TeamB", 0), ("TeamB", 1, "TeamA", 2), ("TeamB", 1, "TeamB", 2)]), T([])])

C("boss-classifica-reti", "Classifica con differenza reti", 8, "boss", """
<p>Come nella <i>Classifica del campionato</i> (3 punti la vittoria, 1 il pareggio), ma senza controlli di validità.
Scrivi <code>classifica(matches)</code> che restituisce una lista di tuple <code>(squadra, punti, gol_fatti, gol_subiti)</code> ordinata per:
punti decrescenti, poi <b>differenza reti</b> (fatti − subiti) decrescente, poi gol fatti decrescenti, poi nome.</p>""", '''
def classifica(matches):
    t = {}
    for c, gc, o, go in matches:
        for s, f, sub in ((c, gc, go), (o, go, gc)):
            p, a, b = t.get(s, (0, 0, 0))
            t[s] = (p + (3 if f > sub else f == sub), a + f, b + sub)
    return sorted(((s, *v) for s, v in t.items()), key=lambda r: (-r[1], r[3] - r[2], -r[2], r[0]))
''', [T([("Roma", 2, "Lazio", 2), ("Lazio", 0, "Roma", 1), ("Roma", 0, "Inter", 3)]), T([("A", 1, "B", 0), ("B", 3, "C", 2), ("C", 1, "A", 0)]),
      T([])],
  [T([("A", 0, "B", 0), ("C", 0, "D", 0)]), T([("X", 5, "Y", 0), ("Y", 2, "Z", 0), ("Z", 1, "X", 0), ("Y", 1, "X", 0)])])

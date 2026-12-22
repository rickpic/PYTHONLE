# PYTHONLE — esercizi "che cosa stampa" per C e C++: un programma breve con valori casuali; l'output giusto
# lo ricava il build compilandolo. Gli schemi coprono le trappole classiche (divisione intera, ++, switch senza break…).
from .codice import Codice
from .core import rng


def _prog(L, righe, funz=(), inc_c="", inc_cpp=""):
    k = Codice(L).include(c=inc_c or None, cpp=inc_cpp or None)
    for f in funz:
        k.funz(f)
    k.ln(*righe)
    return k.testo()


def tutti(R, L, varianti=22):
    S = lambda t, k=None: Codice(L).s(t)

    def O(id, ch, diff, title, gen, explain, n=varianti):
        r = rng(L + "out" + id)
        for i in range(n * 3):
            righe, funz, inc = gen(r)
            prog = _prog(L, righe, funz, *inc)
            prima = len(R.tutti)
            R.O(f"out{ch}-{id}-{i}", title, ch, diff, prog, explain)
            if len(R.tutti) > prima and sum(1 for c in R.tutti if c["id"].startswith(f"out{ch}-{id}-")) >= n:
                break

    no = ("", "")
    O("divisione", 2, "facile", "Divisione intera e resto",
      lambda r: ([f"int a = {r.randint(5, 60)}, b = {r.randint(2, 9)};", S("{a / b:d} {a % b:d}"), S("{a / (double) b:f}")], (), no),
      "Fra due <code>int</code> la divisione <code>/</code> tronca la parte decimale e <code>%</code> dà il resto. Basta che uno dei due sia <code>double</code> (qui il cast) per avere la divisione con la virgola.")
    O("negativi", 2, "medio", "Divisione con i negativi",
      lambda r: ([f"int a = -{r.randint(5, 40)}, b = {r.randint(2, 7)};", S("{a / b:d}"), S("{a % b:d}")], (), no),
      "In C e C++ la divisione intera tronca verso lo zero: -7 / 2 vale -3 (non -4 come in Python) e il resto ha il segno del dividendo: -7 % 2 vale -1.")
    O("precedenza", 2, "facile", "Precedenza degli operatori",
      lambda r: (lambda a, b, c: ([f"int a = {a}, b = {b}, c = {c};", S("{a + b * c:d}"), S("{(a + b) * c:d}"), S("{a - b - c:d}"), S("{a % b * c:d}")], (), no))(r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)),
      "<code>*</code>, <code>/</code> e <code>%</code> hanno la precedenza su <code>+</code> e <code>-</code>; a parità di precedenza si calcola da sinistra a destra (<code>a - b - c</code> è <code>(a - b) - c</code>).")
    O("incremento", 2, "medio", "++ prima e dopo",
      lambda r: ([f"int x = {r.randint(0, 9)};", "int y = x++;", "int z = ++x;", S("{x:d} {y:d} {z:d}")], (), no),
      "<code>x++</code> vale x <b>prima</b> dell'incremento, <code>++x</code> vale x <b>dopo</b>; in entrambi i casi x aumenta di 1.")
    O("composte", 2, "facile", "Assegnazioni composte",
      lambda r: ([f"int x = {r.randint(1, 9)};", f"x += {r.randint(1, 9)};", f"x *= {r.randint(2, 4)};", f"x -= {r.randint(1, 9)};", f"x /= {r.randint(2, 3)};", S("{x:d}")], (), no),
      "<code>x += 3</code> è <code>x = x + 3</code>, e così via; <code>/=</code> fra interi tronca.")
    O("char", 7, "facile", "Caratteri e numeri",
      lambda r: (lambda k, base: ([f"char c = '{base}' + {k};", S("{c:c} {(int) c:d}"), f"c = c - 1;" if True else "", S("{c:c}")], (), no))(r.randint(0, 20), r.choice("aA")),
      "Un <code>char</code> è un numero (il codice ASCII): <code>'a'</code> vale 97 e <code>'A'</code> 65, quindi <code>'a' + 2</code> è <code>'c'</code>.")
    O("if", 3, "facile", "Quale ramo?",
      lambda r: (lambda x: ([f"int x = {x};", "if (x > 10) {", "    " + S("grande"), "} else if (x > 5) {", "    " + S("medio"), "} else if (x >= 0) {", "    " + S("piccolo"), "} else {", "    " + S("negativo"), "}",
                             "if (x % 2 == 0) {", "    " + S("pari"), "}"], (), no))(r.randint(-5, 20)),
      "In una catena di <code>else if</code> si esegue solo il primo ramo con la condizione vera; il secondo <code>if</code> è separato e si controlla comunque.")
    O("switch", 3, "medio", "switch senza break",
      lambda r: (lambda k, b: ([f"int k = {k};", "switch (k) {", "    case 1:", "        " + S("uno"), *(["        break;"] if b else []), "    case 2:", "        " + S("due"), "    case 3:", "        " + S("tre"), "        break;",
                                "    default:", "        " + S("altro"), "}"], (), no))(r.randint(1, 4), r.random() < 0.5),
      "Senza <code>break</code>, dopo il <code>case</code> giusto si prosegue nei successivi (<i>fall through</i>) fino al primo <code>break</code>.")
    O("logica", 3, "medio", "Vero e falso",
      lambda r: (lambda a, b: ([f"int a = {a}, b = {b};", S("{a > b && b > 0:d}"), S("{a == b || a % 2 == 0:d}"), S("{!(a < b):d}"), S("{a && b:d}")], (), no))(r.randint(-3, 9), r.randint(-3, 9)),
      "In C un confronto vale 1 (vero) o 0 (falso), e ogni numero diverso da 0 conta come vero: per questo <code>a &amp;&amp; b</code> stampa 0 o 1.")
    O("for", 4, "facile", "Un ciclo for",
      lambda r: (lambda a, p: ([f"for (int i = {a}; i < {a + r.randint(3, 15)}; i += {p}) {{", "    " + Codice(L).s("{i:d} ", a_capo=False), "}", S("")], (), no))(r.randint(-3, 5), r.randint(1, 4)),
      "Il ciclo parte dal valore iniziale, controlla la condizione <b>prima</b> di ogni giro e aggiunge il passo alla fine di ogni giro.")
    O("while", 4, "facile", "Dimezzare",
      lambda r: ([f"int n = {r.randint(5, 200)}, passi = 0;", "while (n > 1) {", "    n /= 2;", "    passi++;", "}", S("{n:d} {passi:d}")], (), no),
      "Ogni giro dimezza n (divisione intera): il ciclo si ferma quando n arriva a 1.")
    O("annidati", 4, "medio", "Cicli annidati",
      lambda r: (lambda n: ([f"for (int i = 1; i <= {n}; i++) {{", "    for (int j = 1; j <= i; j++) {", "        " + Codice(L).s("{i * j:d} ", a_capo=False), "    }", "    " + S(""), "}"], (), no))(r.randint(2, 4)),
      "Per ogni valore di i il ciclo interno ricomincia da 1 e arriva fino a i: la riga i ha i numeri.")
    O("continue", 4, "medio", "break e continue",
      lambda r: (lambda k, m: ([f"for (int i = 1; i <= 20; i++) {{", f"    if (i % {k} == 0) {{", "        continue;", "    }", f"    if (i > {m}) {{", "        break;", "    }", "    " + Codice(L).s("{i:d} ", a_capo=False), "}", S("")], (), no))(r.randint(2, 4), r.randint(5, 12)),
      "<code>continue</code> salta il resto del giro (qui i multipli) e passa al successivo; <code>break</code> esce subito dal ciclo.")
    O("dowhile", 4, "facile", "do while",
      lambda r: (lambda x: ([f"int x = {x};", "do {", "    " + S("{x:d}"), "    x += 3;", "} while (x < 5);"], (), no))(r.randint(0, 9)),
      "Il corpo di un <code>do … while</code> si esegue almeno una volta: la condizione si controlla alla fine.")
    if L == "c":
        O("copia", 5, "medio", "Il parametro è una copia",
          lambda r: ([f"int a = {r.randint(1, 20)};", "raddoppia(a);", S("{a:d}")], ("void raddoppia(int x) {\n    x = x * 2;\n}",), no),
          "In C i parametri passano per valore: la funzione lavora su una copia, quindi <code>a</code> non cambia. Per modificarla servirebbe un puntatore.")
    else:
        O("copia", 5, "medio", "Copia o riferimento?",
          lambda r: ([f"int a = {r.randint(1, 20)}, b = a;", "raddoppia(a);", "triplica(b);", S("{a:d} {b:d}")], ("void raddoppia(int x) {\n    x = x * 2;\n}", "void triplica(int &x) {\n    x = x * 3;\n}"), no),
          "<code>raddoppia</code> riceve una copia, quindi <code>a</code> non cambia; <code>triplica</code> riceve un riferimento (<code>int &amp;x</code>) e modifica davvero <code>b</code>.")
    O("composizione", 5, "facile", "Funzioni dentro funzioni",
      lambda r: (lambda a, k: ([f"int a = {a};", S("{f(a):d}"), S("{f(f(a)):d}")], (f"int f(int x) {{\n    return x * x - {k};\n}}",), no))(r.randint(-3, 5), r.randint(0, 5)),
      "Prima si calcola l'argomento: in <code>f(f(a))</code> la chiamata interna dà un numero che diventa l'argomento di quella esterna.")
    O("scope", 5, "medio", "Visibilità delle variabili",
      lambda r: (lambda x, y: ([f"int x = {x};", "{", f"    int x = {y};", "    " + S("{x:d}"), "}", S("{x:d}")], (), no))(r.randint(1, 9), r.randint(10, 30)),
      "La <code>x</code> dichiarata dentro il blocco <code>{ }</code> è un'altra variabile che nasconde quella esterna solo lì dentro.")
    O("array", 6, "facile", "Indici degli array",
      lambda r: (lambda xs: ([f"int a[] = {{{', '.join(map(str, xs))}}};", S("{a[0] + a[4]:d}"), S("{a[a[0] % 5]:d}"), "int s = 0;", "for (int i = 1; i < 5; i += 2) {", "    s += a[i];", "}", S("{s:d}")], (), no))([r.randint(0, 9) for _ in range(5)]),
      "Gli indici partono da 0: in un array di 5 elementi l'ultimo è <code>a[4]</code>. Un indice può essere un'espressione, anche un altro elemento.")
    O("array-modifica", 6, "medio", "Modificare un array in un ciclo",
      lambda r: (lambda xs: ([f"int a[] = {{{', '.join(map(str, xs))}}};", "for (int i = 1; i < 5; i++) {", "    a[i] = a[i] + a[i - 1];", "}", "for (int i = 0; i < 5; i++) {", "    " + Codice(L).s("{a[i]:d} ", a_capo=False), "}", S("")], (), no))([r.randint(0, 5) for _ in range(5)]),
      "Ogni elemento diventa la somma di sé e del precedente, che è <b>già stato modificato</b>: alla fine ogni posizione contiene la somma progressiva.")
    if L == "c":
        O("stringa", 7, "medio", "Stringhe in C",
          lambda r: (lambda w: ([f'char s[] = "{w}";', S("{(int) strlen(s):d}"), S("{s[1]:c}"), f"s[0] = '{r.choice('XYZ')}';", S("{s:s}"), S("{(int) sizeof s:d}")], (), ("string.h", "")))(r.choice(["ciao", "mondo", "C17", "radar", "casa", "abc"])),
          "<code>strlen</code> conta i caratteri fino al terminatore <code>'\\0'</code>, che invece occupa un byte in più: per questo <code>sizeof</code> dell'array è strlen + 1.")
        O("puntatori", 8, "medio", "Puntatori",
          lambda r: (lambda a, b: ([f"int x = {a};", "int *p = &x;", f"*p += {b};", S("{x:d}"), "int v[] = {10, 20, 30, 40};", "int *q = v;", "q++;", S("{*q:d} {*(q + 2):d}")], (), no))(r.randint(1, 20), r.randint(1, 9)),
          "<code>*p</code> è la variabile a cui p punta: modificarla cambia x. Su un array, <code>q++</code> passa all'elemento successivo e <code>*(q + 2)</code> è due elementi più avanti.")
        O("struct", 9, "medio", "Struct copiate",
          lambda r: (lambda a, b: ([f"Punto p = {{{a}, {b}}};", "Punto q = p;", "q.x = 0;", S("{p.x:d} {q.x:d} {p.y + q.y:d}")], ("typedef struct {\n    int x, y;\n} Punto;",), no))(r.randint(1, 9), r.randint(1, 9)),
          "Assegnare una struct ne copia tutti i campi: modificare <code>q</code> non cambia <code>p</code>.")
    else:
        O("stringa", 7, "medio", "Stringhe in C++",
          lambda r: (lambda w: ([f'string s = "{w}";', S("{(int) s.length():d}"), S("{s[1]:c}"), 's += "!";', S("{s:s}"), S("{s.substr(1, 2):s}")], (), ("", "string")))(r.choice(["ciao", "mondo", "C17", "radar", "casa", "abc"])),
          "<code>length()</code> dà i caratteri, <code>s[1]</code> è il secondo, <code>+=</code> aggiunge in fondo e <code>substr(1, 2)</code> prende 2 caratteri partendo dalla posizione 1.")
        O("riferimenti", 8, "medio", "Riferimenti e puntatori",
          lambda r: (lambda a, b: ([f"int x = {a};", "int &r = x;", f"r += {b};", "int *p = &x;", "*p *= 2;", S("{x:d} {r:d}")], (), no))(r.randint(1, 20), r.randint(1, 9)),
          "Un riferimento (<code>int &amp;r = x</code>) è un altro nome per x; anche <code>*p</code> è x. Tutte le modifiche finiscono sulla stessa variabile.")
        O("struct", 9, "medio", "Oggetti copiati",
          lambda r: (lambda a, b: ([f"Punto p{{{a}, {b}}};", "Punto q = p;", "q.x = 0;", S("{p.x:d} {q.x:d} {p.y + q.y:d}")], ("struct Punto {\n    int x, y;\n};",), no))(r.randint(1, 9), r.randint(1, 9)),
          "Assegnare una struct (o un oggetto) ne copia tutti i campi: modificare <code>q</code> non cambia <code>p</code>.")
        O("vector", 6, "facile", "vector e push_back",
          lambda r: (lambda xs: ([f"vector<int> v = {{{', '.join(map(str, xs))}}};", f"v.push_back({r.randint(0, 9)});", S("{(int) v.size():d}"), S("{v.back():d} {v[0]:d}"), "v.pop_back();", S("{(int) v.size():d}")], (), ("", "vector")))([r.randint(0, 9) for _ in range(r.randint(1, 5))]),
          "<code>push_back</code> aggiunge in fondo e fa crescere <code>size()</code>; <code>back()</code> è l'ultimo elemento; <code>pop_back</code> lo toglie.")
    O("ricorsione", 11, "medio", "Una funzione ricorsiva",
      lambda r: (lambda n, k: ([S("{f(" + str(n) + "):d}")], (f"int f(int n) {{\n    if (n <= 1) {{\n        return {k};\n    }}\n    return n + f(n - 1);\n}}",), no))(r.randint(1, 8), r.randint(0, 3)),
      "f(n) = n + f(n−1) finché n arriva a 1, dove la funzione restituisce il caso base: il risultato è la somma dei numeri da n a 2 più il caso base.")
    O("ordine-chiamate", 11, "difficile", "L'ordine delle chiamate",
      lambda r: ([S("inizio"), f"g({r.randint(1, 3)});"], ("void g(int n) {\n    if (n == 0) {\n        return;\n    }\n    " + Codice(L).s("prima {n:d}") + "\n    g(n - 1);\n    " + Codice(L).s("dopo {n:d}") + "\n}",), no),
      "Le stampe prima della chiamata ricorsiva escono scendendo (n, n−1, …); quelle dopo escono risalendo, quando le chiamate più profonde sono finite.")
    O("bubble-passata", 12, "medio", "Una passata del bubble sort",
      lambda r: (lambda xs: ([f"int a[] = {{{', '.join(map(str, xs))}}};", "for (int j = 0; j < 4; j++) {", "    if (a[j] > a[j + 1]) {", "        int t = a[j];", "        a[j] = a[j + 1];", "        a[j + 1] = t;", "    }", "}",
                              "for (int i = 0; i < 5; i++) {", "    " + Codice(L).s("{a[i]:d} ", a_capo=False), "}", S("")], (), no))(r.sample(range(1, 10), 5)),
      "Una sola passata confronta le coppie vicine da sinistra a destra e le scambia se sono fuori ordine: alla fine il massimo è arrivato in fondo, ma il resto non è ancora ordinato.")

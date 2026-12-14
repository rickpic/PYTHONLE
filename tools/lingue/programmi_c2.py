# PYTHONLE — altri esercizi "programma" per C e C++: stringhe, puntatori/riferimenti, struct, file, ricorsione,
# ordinamento e i progetti del video di Bro Code (banca, quiz, impiccato, sasso-carta-forbici, carta di credito).
# Qui C e C++ sono spesso diversi (char[] contro string, FILE* contro ifstream): le soluzioni si scrivono per ognuno.
from .codice import Codice
from .programmi_c import casi, code

PAROLE = ["casa", "Python", "radar", "Anna", "programma", "ciao", "mondo", "Otto", "abc", "zebra", "livello", "Roma", "ala", "computer", "x", "esempio"]
FRASI = ["Ciao Mondo", "il C è un linguaggio compilato", "Bro Code e CS50", "anna va a casa", "Oggi piove 3 volte", "Hello, World!",
         "ABC def GHI", "una frase con   spazi doppi", "x", "Programmare in C++ 17 e divertente", "uno due tre quattro", "Roma 2024: che anno!"]


def K(L):
    return Codice(L)


def leggi_riga(k):
    return k.leggi("riga", "s")


def per_char(L, corpo):
    """Ciclo su ogni carattere c della stringa s (righe del corpo indentate di 4)."""
    if L == "c":
        return ["for (int i = 0; s[i] != '\\0'; i++) {", "    char c = s[i];"] + ["    " + r for r in corpo] + ["}"]
    return ["for (char c : s) {"] + ["    " + r for r in corpo] + ["}"]


import string as _string
PYCLASSE = {"vocali": lambda c: c in "aeiouAEIOU", "consonanti": lambda c: c.isascii() and c.isalpha() and c not in "aeiouAEIOU",
            "maiuscole": lambda c: c.isascii() and c.isupper(), "minuscole": lambda c: c.isascii() and c.islower(), "cifre": lambda c: c.isdigit(),
            "spazi": lambda c: c == " ", "punteggiatura": lambda c: c in _string.punctuation}


def frasi_per(cid, solo):
    """Le frasi che danno un output non vuoto: con almeno un carattere della classe (solo) o almeno uno fuori (senza)."""
    f = [x for x in FRASI if "è" not in x]
    # (un output di soli spazi non si vede: serve almeno un carattere visibile)
    return [x for x in f if any(PYCLASSE[cid](c) and c != " " for c in x)] if solo else [x for x in f if any(not PYCLASSE[cid](c) and c != " " for c in x)]


CLASSI = [  # id, descrizione, condizione su c (C, C++)
    ("vocali", "le vocali (aeiou, anche maiuscole)", 'strchr("aeiouAEIOU", c) != NULL', 'string("aeiouAEIOU").find(c) != string::npos'),
    ("consonanti", "le consonanti (lettere che non sono vocali)", 'isalpha(c) && strchr("aeiouAEIOU", c) == NULL', 'isalpha(c) && string("aeiouAEIOU").find(c) == string::npos'),
    ("maiuscole", "le lettere maiuscole", "isupper(c)", "isupper(c)"),
    ("minuscole", "le lettere minuscole", "islower(c)", "islower(c)"),
    ("cifre", "le cifre", "isdigit(c)", "isdigit(c)"),
    ("spazi", "gli spazi", "c == ' '", "c == ' '"),
    ("punteggiatura", "i segni di punteggiatura", "ispunct(c)", "ispunct(c)"),
]


def stringhe(R, L):
    gen_frase = lambda r: [r.choice(FRASI)]
    gen_parola = lambda r: [r.choice(PAROLE)]

    def P(id, title, diff, text, k, gen, ch=7, **kw):
        R.P(f"s7-{id}", title, ch, diff, text, k.testo(), casi(gen, L + "s" + id), **kw)

    def base(k):
        return k.include(c="string.h ctype.h", cpp="string cctype")

    for cid, desc, cond_c, cond_cpp in CLASSI:
        cond = cond_c if L == "c" else cond_cpp
        k = base(K(L))
        leggi_riga(k).ln("int n = 0;", *per_char(L, [f"if ({cond}) {{", "    n++;", "}"])).stampa(f"{cid.capitalize()}: {{n:d}}")
        P(f"conta-{cid}", f"Quante {cid}" if cid != "spazi" else "Quanti spazi", "facile", f"<p>Leggi una riga di testo e stampa quante sono {desc}, come <code>{cid.capitalize()}: 4</code>.</p>", k, lambda r, cid=cid: [r.choice(frasi_per(cid, True) + FRASI[:3])])
        k = base(K(L))
        leggi_riga(k).ln(*per_char(L, [f"if (!({cond})) {{", "    " + K(L).s("{c:c}", a_capo=False), "}"])).stampa("")
        P(f"senza-{cid}", f"Senza {cid}", "facile", f"<p>Leggi una riga di testo e stampala togliendo {desc}.</p>", k, lambda r, cid=cid: [r.choice(frasi_per(cid, False))])
        if cid == "spazi":
            continue  # "stampa solo gli spazi" non si vedrebbe
        k = base(K(L))
        leggi_riga(k).ln(*per_char(L, [f"if ({cond}) {{", "    " + K(L).s("{c:c}", a_capo=False), "}"])).stampa("")
        P(f"solo-{cid}", f"Solo {cid}", "facile", f"<p>Leggi una riga di testo e stampa solo {desc}, nell'ordine, senza separatori.</p>", k, lambda r, cid=cid: [r.choice(frasi_per(cid, True))])

    k = base(K(L)).leggi("parola", "s")
    k.stampa("Lunghezza: {(int) strlen(s):d}" if L == "c" else "Lunghezza: {(int) s.length():d}")
    P("lunghezza", "Lunghezza di una parola", "facile", f"<p>Leggi una parola e stampa quanti caratteri ha, come <code>Lunghezza: 5</code> ({code('strlen')} in C, {code('.length()')} in C++).</p>", k, gen_parola)
    k = base(K(L))
    leggi_riga(k).ln(*per_char(L, [K(L).s("{(char) toupper(c):c}", a_capo=False)])).stampa("")
    P("maiuscolo", "Tutto maiuscolo", "facile", f"<p>Leggi una riga e stampala tutta in maiuscolo, carattere per carattere con {code('toupper')}.</p>", k, gen_frase)
    k = base(K(L)).leggi("parola", "s")
    if L == "c":
        k.ln("for (int i = (int) strlen(s) - 1; i >= 0; i--) {", "    " + K(L).s("{s[i]:c}", a_capo=False), "}").stampa("")
    else:
        k.ln("for (int i = (int) s.length() - 1; i >= 0; i--) {", "    " + K(L).s("{s[i]:c}", a_capo=False), "}").stampa("")
    P("al-contrario", "Parola al contrario", "facile", "<p>Leggi una parola e stampala al contrario.</p>", k, gen_parola)
    k = base(K(L)).leggi("parola", "s")
    ln = "(int) strlen(s)" if L == "c" else "(int) s.length()"
    k.ln(f"int n = {ln}, pal = 1;", "for (int i = 0; i < n / 2; i++) {", "    if (tolower(s[i]) != tolower(s[n - 1 - i])) {", "        pal = 0;", "    }", "}",
         "if (pal) {", "    " + K(L).s("palindroma"), "} else {", "    " + K(L).s("non palindroma"), "}")
    P("palindroma", "Parola palindroma", "medio", "<p>Leggi una parola e stampa <code>palindroma</code> se si legge uguale al contrario senza badare a maiuscole e minuscole (<code>Anna</code> sì), altrimenti <code>non palindroma</code>.</p>", k, gen_parola)
    k = base(K(L))
    leggi_riga(k).ln("int parole = 0, dentro = 0;", *per_char(L, ["if (c == ' ') {", "    dentro = 0;", "} else if (!dentro) {", "    dentro = 1;", "    parole++;", "}"])).stampa("Parole: {parole:d}")
    P("conta-parole", "Quante parole", "medio", "<p>Leggi una riga e stampa quante parole contiene (le parole sono separate da uno o più spazi), come <code>Parole: 4</code>.</p>", k, gen_frase)
    k = base(K(L))
    leggi_riga(k).ln("char prima = ' ';", *per_char(L, ["if (c != ' ' && prima == ' ') {", "    " + K(L).s("{(char) toupper(c):c}", a_capo=False), "}", "prima = c;"])).stampa("")
    P("iniziali", "Le iniziali", "medio", "<p>Leggi una riga e stampa le iniziali delle parole, in maiuscolo e attaccate (<code>il C è bello</code> → <code>ICÈB</code> non serve: le lettere accentate non ci sono negli esempi).</p>", k,
      lambda r: [r.choice([f for f in FRASI if "è" not in f])])
    for kk in (1, 3, 5, 13):
        k = base(K(L))
        leggi_riga(k).ln(*per_char(L, ["if (islower(c)) {", f"    c = (char) ((c - 'a' + {kk}) % 26 + 'a');", "} else if (isupper(c)) {", f"    c = (char) ((c - 'A' + {kk}) % 26 + 'A');", "}", K(L).s("{c:c}", a_capo=False)])).stampa("")
        P(f"cesare-{kk}", f"Cifrario di Cesare ({kk})" if kk != 13 else "ROT13", "medio", f"<p>Leggi una riga e stampala cifrata spostando ogni lettera di {kk} posizioni nell'alfabeto inglese (z torna ad a), mantenendo maiuscole e minuscole; gli altri caratteri restano uguali. È il problem set <i>Caesar</i> di CS50.</p>", k,
          lambda r: [r.choice([f for f in FRASI if "è" not in f])])
    k = base(K(L)).leggi("parola", "s").ln("char x;").ln(*(['scanf(" %c", &x);'] if L == "c" else ["cin >> x;"])).ln("int n = 0;", *per_char(L, ["if (c == x) {", "    n++;", "}"])).stampa("{x:c} compare {n:d} volte")
    P("conta-carattere", "Quante volte un carattere", "facile", "<p>Leggi una parola e poi un carattere, e stampa quante volte il carattere compare nella parola, come <code>a compare 2 volte</code>.</p>", k,
      lambda r: [r.choice(PAROLE), r.choice("aoerx")])
    k = base(K(L))
    leggi_riga(k).ln("int prima = 1;", *per_char(L, ["if (prima && c != ' ') {", "    c = (char) toupper(c);", "    prima = 0;", "} else if (c == ' ') {", "    prima = 1;", "} else {", "    c = (char) tolower(c);", "}", K(L).s("{c:c}", a_capo=False)])).stampa("")
    P("titolo", "Iniziali maiuscole", "medio", "<p>Leggi una riga e stampala con la prima lettera di ogni parola maiuscola e le altre minuscole (<code>ciao MONDO</code> → <code>Ciao Mondo</code>).</p>", k, lambda r: [r.choice([f for f in FRASI if "è" not in f])])
    k = base(K(L))
    leggi_riga(k).ln(*per_char(L, ["if (c == 'a') {", "    c = '4';", "} else if (c == 'e') {", "    c = '3';", "} else if (c == 'i') {", "    c = '1';", "} else if (c == 'o') {", "    c = '0';", "}", K(L).s("{c:c}", a_capo=False)])).stampa("")
    P("leet", "Linguaggio da hacker", "facile", "<p>Leggi una riga e stampala sostituendo <code>a</code> con 4, <code>e</code> con 3, <code>i</code> con 1 e <code>o</code> con 0 (solo le minuscole).</p>", k, gen_frase)
    k = base(K(L))
    leggi_riga(k).ln("int i = 0;", *per_char(L, ["if (i % 2 == 0) {", "    c = (char) toupper(c);", "} else {", "    c = (char) tolower(c);", "}", "i++;", K(L).s("{c:c}", a_capo=False)])).stampa("")
    if L == "c":
        k.corpo = [r.replace("for (int i = 0; s[i] != '\\0'; i++) {", "for (int j = 0; s[j] != '\\0'; j++) {").replace("char c = s[i];", "char c = s[j];") for r in k.corpo]
    P("alterna", "Maiuscole alternate", "facile", "<p>Leggi una riga e stampala alternando maiuscole e minuscole: il carattere in posizione 0 maiuscolo, in posizione 1 minuscolo, e così via (contano anche spazi e simboli).</p>", k, gen_frase)
    k = base(K(L)).leggi("parola", "a", "b")
    if L == "c":
        k.ln("int cmp = strcmp(a, b);")
    else:
        k.ln("int cmp = a < b ? -1 : (a > b ? 1 : 0);")
    k.ln("if (cmp < 0) {", "    " + K(L).s("{a:s} viene prima di {b:s}"), "} else if (cmp > 0) {", "    " + K(L).s("{b:s} viene prima di {a:s}"), "} else {", "    " + K(L).s("sono uguali"), "}")
    P("ordine-alfabetico", "In ordine alfabetico", "facile", f"<p>Leggi due parole e stampa quale viene prima in ordine alfabetico (secondo i codici dei caratteri, quindi le maiuscole prima delle minuscole), come <code>casa viene prima di zebra</code>, o <code>sono uguali</code>. In C si usa {code('strcmp')}, in C++ si confrontano le stringhe con {code('&lt;')}.</p>", k,
      lambda r: [r.choice(PAROLE), r.choice(PAROLE)])
    k = base(K(L)).leggi("parola", "a", "b").ln("int f[26] = {0};", *(["for (int i = 0; a[i] != '\\0'; i++) {", "    f[tolower(a[i]) - 'a']++;", "}", "for (int i = 0; b[i] != '\\0'; i++) {", "    f[tolower(b[i]) - 'a']--;", "}"] if L == "c" else
                                                                       ["for (char c : a) {", "    f[tolower(c) - 'a']++;", "}", "for (char c : b) {", "    f[tolower(c) - 'a']--;", "}"]),
                                                   "int ok = 1;", "for (int i = 0; i < 26; i++) {", "    if (f[i] != 0) {", "        ok = 0;", "    }", "}", "if (ok) {", "    " + K(L).s("anagrammi"), "} else {", "    " + K(L).s("non anagrammi"), "}")
    P("anagrammi", "Anagrammi", "medio", "<p>Leggi due parole fatte solo di lettere e stampa <code>anagrammi</code> se hanno le stesse lettere lo stesso numero di volte (senza badare a maiuscole e minuscole: <code>Roma</code> e <code>amor</code>), altrimenti <code>non anagrammi</code>. Usa un array di 26 contatori.</p>", k,
      lambda r: r.choice([["Roma", "amor"], ["radar", "darar"], ["casa", "sacca"], ["abc", "cab"], ["ciao", "oiac"], [r.choice(PAROLE), r.choice(PAROLE)]]))
    k = base(K(L)).leggi("parola", "p").ln("int n = 0, cifra = 0, maiu = 0;", *(["for (int i = 0; p[i] != '\\0'; i++) {", "    char c = p[i];"] if L == "c" else ["for (char c : p) {"]),
                                                "    n++;", "    if (isdigit(c)) {", "        cifra = 1;", "    }", "    if (isupper(c)) {", "        maiu = 1;", "    }", "}",
                                                "if (n >= 8 && cifra && maiu) {", "    " + K(L).s("password valida"), "} else {", "    " + K(L).s("password debole"), "}")
    P("password", "Password valida", "facile", "<p>Leggi una password (una parola) e stampa <code>password valida</code> se ha almeno 8 caratteri, almeno una cifra e almeno una maiuscola, altrimenti <code>password debole</code>.</p>", k,
      lambda r: [r.choice(["ciao", "Ciao12345", "password", "Password1", "ABCDEFG1", "abcdefg1", "Sh0rt", "Lunghissima9"])])
    k = base(K(L))
    leggi_riga(k).ln("int f[26] = {0};", *per_char(L, ["if (isalpha(c)) {", "    f[tolower(c) - 'a']++;", "}"]), "for (int i = 0; i < 26; i++) {", "    if (f[i] > 0) {", "        " + K(L).s("{(char) ('a' + i):c}: {f[i]:d}"), "    }", "}")
    P("frequenze", "Frequenze delle lettere", "medio", "<p>Leggi una riga e stampa, in ordine alfabetico, quante volte compare ogni lettera presente (contando insieme maiuscole e minuscole), una riga per lettera come <code>a: 3</code>.</p>", k,
      lambda r: [r.choice([f for f in FRASI if "è" not in f])])
    k = base(K(L)).leggi("parola", "s")
    if L == "c":
        k.ln("int n = (int) strlen(s);", "for (int i = 0; i < n; ) {", "    int j = i;", "    while (j < n && s[j] == s[i]) {", "        j++;", "    }", "    " + K(L).s("{s[i]:c}{j - i:d}", a_capo=False), "    i = j;", "}").stampa("")
    else:
        k.ln("int n = (int) s.length();", "for (int i = 0; i < n; ) {", "    int j = i;", "    while (j < n && s[j] == s[i]) {", "        j++;", "    }", "    " + K(L).s("{s[i]:c}{j - i:d}", a_capo=False), "    i = j;", "}").stampa("")
    P("rle", "Compressione RLE", "difficile", "<p>Leggi una parola e stampala compressa con il <i>run-length encoding</i>: ogni gruppo di caratteri uguali consecutivi diventa il carattere seguito da quante volte si ripete (<code>aaabcc</code> → <code>a3b1c2</code>).</p>", k,
      lambda r: [r.choice(["aaabcc", "abc", "zzzzzz", "aabbaa", "x", "programma", "mississippi"])])


# ------------------------------------------------------------------ puntatori (C) e riferimenti (C++)
def memoria(R, L):
    def P(id, title, diff, text, k, gen):
        R.P(f"m8-{id}", title, 8, diff, text, k.testo(), casi(gen, L + "m" + id))
    if L == "c":
        k = K(L).funz("void scambia(int *a, int *b) {\n    int t = *a;\n    *a = *b;\n    *b = t;\n}").leggi("int", "x", "y").ln("scambia(&x, &y);").stampa("x = {x:d}, y = {y:d}")
        P("scambia", "Scambio con i puntatori", "facile", "<p>Leggi due interi <code>x</code> e <code>y</code>, scambiali con una funzione <code>void scambia(int *a, int *b)</code> (lo <i>swap</i> di CS50, lezione 4) e stampa <code>x = …, y = …</code>.</p>", k, lambda r: [r.randint(-50, 50), r.randint(-50, 50)])
        k = K(L).funz("void minmax(int a[], int n, int *min, int *max) {\n    *min = a[0];\n    *max = a[0];\n    for (int i = 1; i < n; i++) {\n        if (a[i] < *min) {\n            *min = a[i];\n        }\n        if (a[i] > *max) {\n            *max = a[i];\n        }\n    }\n}")
        k.leggi("int", "n").ln("int a[100];", "for (int i = 0; i < n; i++) {", '    scanf("%d", &a[i]);', "}", "int mi, ma;", "minmax(a, n, &mi, &ma);").stampa("Minimo {mi:d}, massimo {ma:d}")
        P("minmax", "Due risultati con i puntatori", "medio", "<p>Leggi n e poi n interi. Scrivi <code>void minmax(int a[], int n, int *min, int *max)</code> che mette il minimo e il massimo nelle variabili puntate, e stampa <code>Minimo …, massimo …</code>.</p>", k,
          lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-50, 50) for _ in range(r.randint(1, 8))]))
        k = K(L).include(c="stdlib.h").leggi("int", "n").ln("int *a = malloc(n * sizeof(int));", "if (a == NULL) {", "    return 1;", "}", "for (int i = 0; i < n; i++) {", '    scanf("%d", &a[i]);', "}",
                                                         "for (int i = n - 1; i >= 0; i--) {", '    printf("%d ", a[i]);', "}", 'printf("\\n");', "free(a);")
        P("malloc", "Array con malloc", "medio", "<p>Leggi n, crea un array di n interi con <code>malloc</code>, leggi i numeri, stampali al contrario su una riga e libera la memoria con <code>free</code>.</p>", k,
          lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-20, 99) for _ in range(r.randint(1, 10))]))
        k = K(L).include(c="stdlib.h").ln("int cap = 2, n = 0;", "int *a = malloc(cap * sizeof(int));", "if (a == NULL) {", "    return 1;", "}", "int x;", 'scanf("%d", &x);', "while (x != 0) {", "    if (n == cap) {",
                                         "        cap *= 2;", "        int *b = realloc(a, cap * sizeof(int));", "        if (b == NULL) {", "            free(a);", "            return 1;", "        }", "        a = b;", "    }", "    a[n++] = x;", '    scanf("%d", &x);', "}",
                                         'printf("Letti %d numeri, capacità %d\\n", n, cap);', "for (int i = 0; i < n; i++) {", '    printf("%d ", a[i]);', "}", 'printf("\\n");', "free(a);")
        P("realloc", "Un array che cresce", "difficile", "<p>Leggi interi fino a 0. Tienili in un array creato con <code>malloc</code> di capacità 2 che, quando è pieno, raddoppia con <code>realloc</code> (CS50 lezione 5). Alla fine stampa <code>Letti 5 numeri, capacità 8</code> e poi i numeri su una riga.</p>", k,
          lambda r: [r.randint(1, 50) for _ in range(r.randint(1, 12))] + [0])
        k = K(L).leggi("int", "n").ln("int a[100];", "for (int i = 0; i < n; i++) {", '    scanf("%d", a + i);', "}", "int s = 0;", "for (int *p = a; p < a + n; p++) {", "    s += *p;", "}").stampa("Somma: {s:d}")
        P("aritmetica", "Aritmetica dei puntatori", "medio", "<p>Leggi n e n interi in un array, poi calcola la somma scorrendo l'array con un puntatore (<code>for (int *p = a; p &lt; a + n; p++)</code>) invece che con un indice. Stampa <code>Somma: …</code>.</p>", k,
          lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-20, 99) for _ in range(r.randint(1, 10))]))
    else:
        k = K(L).funz("void scambia(int &a, int &b) {\n    int t = a;\n    a = b;\n    b = t;\n}").leggi("int", "x", "y").ln("scambia(x, y);").stampa("x = {x:d}, y = {y:d}")
        P("scambia", "Scambio per riferimento", "facile", "<p>Leggi due interi <code>x</code> e <code>y</code>, scambiali con una funzione <code>void scambia(int &amp;a, int &amp;b)</code> (passaggio per riferimento, come nel video) e stampa <code>x = …, y = …</code>.</p>", k, lambda r: [r.randint(-50, 50), r.randint(-50, 50)])
        k = K(L).include(cpp="vector").funz("void minmax(const vector<int> &v, int &mi, int &ma) {\n    mi = v[0];\n    ma = v[0];\n    for (int x : v) {\n        if (x < mi) {\n            mi = x;\n        }\n        if (x > ma) {\n            ma = x;\n        }\n    }\n}")
        k.leggi("int", "n").ln("vector<int> v(n);", "for (int &x : v) {", "    cin >> x;", "}", "int mi, ma;", "minmax(v, mi, ma);").stampa("Minimo {mi:d}, massimo {ma:d}")
        P("minmax", "Due risultati per riferimento", "medio", "<p>Leggi n e poi n interi in un <code>vector</code>. Scrivi <code>void minmax(const vector&lt;int&gt; &amp;v, int &amp;mi, int &amp;ma)</code> e stampa <code>Minimo …, massimo …</code>.</p>", k,
          lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-50, 50) for _ in range(r.randint(1, 8))]))
        k = K(L).leggi("int", "n").ln("int *a = new int[n];", "for (int i = 0; i < n; i++) {", "    cin >> a[i];", "}", "for (int i = n - 1; i >= 0; i--) {", '    cout << a[i] << " ";', "}", 'cout << "\\n";', "delete[] a;")
        P("new-delete", "Array con new", "medio", "<p>Leggi n, crea un array dinamico con <code>new int[n]</code> (memoria dinamica del video), leggi i numeri, stampali al contrario su una riga e libera la memoria con <code>delete[]</code>.</p>", k,
          lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-20, 99) for _ in range(r.randint(1, 10))]))
        k = K(L).include(cpp="vector").ln("vector<int> v;", "int x;", "cin >> x;", "while (x != 0) {", "    v.push_back(x);", "    cin >> x;", "}", 'cout << "Letti " << v.size() << " numeri\\n";', "for (int y : v) {", '    cout << y << " ";', "}", 'cout << "\\n";')
        P("push-back", "Un vector che cresce", "facile", "<p>Leggi interi fino a 0 e aggiungili a un <code>vector</code> con <code>push_back</code>. Alla fine stampa <code>Letti 5 numeri</code> e poi i numeri su una riga.</p>", k,
          lambda r: [r.randint(1, 50) for _ in range(r.randint(1, 12))] + [0])
        k = K(L).leggi("int", "x").ln("int *p = &x;", "*p = *p * 2;", 'cout << "x = " << x << "\\n";', "int *q = nullptr;", "if (q == nullptr) {", '    cout << "q non punta a niente\\n";', "}")
        P("puntatori", "Puntatori e nullptr", "facile", "<p>Leggi un intero <code>x</code>, raddoppialo passando da un puntatore <code>int *p = &amp;x</code> (<code>*p = *p * 2</code>) e stampa <code>x = …</code>. Poi crea un puntatore <code>q</code> inizializzato a <code>nullptr</code> e, dopo averlo controllato, stampa <code>q non punta a niente</code>.</p>", k,
          lambda r: [r.randint(-100, 100)])


# ------------------------------------------------------------------ struct
def strutture(R, L):
    gen = lambda r: (lambda st: [len(st)] + [v for s in st for v in s])([[r.choice(["Ada", "Bob", "Eva", "Ugo", "Lia", "Max", "Zoe", "Tea"]), r.randint(18, 30)] for _ in range(r.randint(1, 6))])
    if L == "c":
        tipo = "typedef struct {\n    char nome[20];\n    int voto;\n} Studente;"
        leggi = ["int n;", 'scanf("%d", &n);', "Studente s[50];", "for (int i = 0; i < n; i++) {", '    scanf("%19s %d", s[i].nome, &s[i].voto);', "}"]
    else:
        tipo = "struct Studente {\n    string nome;\n    int voto;\n};"
        leggi = ["int n;", "cin >> n;", "vector<Studente> s(n);", "for (auto &x : s) {", "    cin >> x.nome >> x.voto;", "}"]

    def P(id, title, diff, text, corpo):
        k = K(L).include(cpp="string vector").funz(tipo).ln(*leggi).ln(*corpo)
        R.P(f"t9-{id}", title, 9, diff, "<p>Leggi n e poi n studenti, ognuno come nome (una parola) e voto. Tienili in un array di <code>struct</code>. " + text + "</p>", k.testo(), casi(gen, L + "t" + id))
    S = lambda t: K(L).s(t)
    P("migliore", "Il migliore", "facile", "Stampa il nome e il voto dello studente con il voto più alto (il primo, a parità), come <code>Eva 30</code>.",
      ["int m = 0;", "for (int i = 1; i < n; i++) {", "    if (s[i].voto > s[m].voto) {", "        m = i;", "    }", "}", S("{s[m].nome:s} {s[m].voto:d}") if L == "c" else 'cout << s[m].nome << " " << s[m].voto << "\\n";'])
    P("media", "La media della classe", "facile", "Stampa la media dei voti con due decimali, come <code>Media: 25.33</code>.",
      ["double t = 0;", "for (int i = 0; i < n; i++) {", "    t += s[i].voto;", "}", S("Media: {t / n:f}")])
    P("sopra-media", "Sopra la media", "medio", "Stampa i nomi di chi ha un voto strettamente maggiore della media, uno per riga, nell'ordine (nessuna riga se non c'è nessuno… ma c'è sempre almeno una riga: se tutti hanno lo stesso voto stampa <code>nessuno</code>).",
      ["double t = 0;", "for (int i = 0; i < n; i++) {", "    t += s[i].voto;", "}", "double media = t / n;", "int trovati = 0;", "for (int i = 0; i < n; i++) {", "    if (s[i].voto > media) {",
       "        " + (S("{s[i].nome:s}") if L == "c" else 'cout << s[i].nome << "\\n";'), "        trovati++;", "    }", "}", "if (trovati == 0) {", "    " + S("nessuno"), "}"])
    P("ordina", "Classifica", "medio", "Stampa la classifica dal voto più alto al più basso (a parità, nell'ordine in cui sono stati letti), una riga per studente come <code>Eva 30</code>.",
      ["for (int i = 1; i < n; i++) {", "    Studente x = s[i];", "    int j = i - 1;", "    while (j >= 0 && s[j].voto < x.voto) {", "        s[j + 1] = s[j];", "        j--;", "    }", "    s[j + 1] = x;", "}",
       "for (int i = 0; i < n; i++) {", "    " + (S("{s[i].nome:s} {s[i].voto:d}") if L == "c" else 'cout << s[i].nome << " " << s[i].voto << "\\n";'), "}"])
    P("promossi", "Promossi e bocciati", "facile", "Stampa quanti hanno almeno 18 (<code>Promossi: 3</code>) e quanti almeno 27 (<code>Con merito: 1</code>), su due righe.",
      ["int p = 0, m = 0;", "for (int i = 0; i < n; i++) {", "    if (s[i].voto >= 18) {", "        p++;", "    }", "    if (s[i].voto >= 27) {", "        m++;", "    }", "}", S("Promossi: {p:d}"), S("Con merito: {m:d}")])
    # punti
    tipo_p = "typedef struct {\n    double x, y;\n} Punto;" if L == "c" else "struct Punto {\n    double x, y;\n};"
    k = K(L).funz(tipo_p).funz("double distanza(Punto a, Punto b) {\n    return sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y));\n}").ln("Punto a, b;").ln(
        *(['scanf("%lf %lf %lf %lf", &a.x, &a.y, &b.x, &b.y);'] if L == "c" else ["cin >> a.x >> a.y >> b.x >> b.y;"])).stampa("Distanza: {distanza(a, b):f}")
    R.P("t9-distanza", "Distanza fra due punti", 9, "facile", "<p>Definisci una <code>struct Punto</code> con <code>x</code> e <code>y</code> e una funzione <code>distanza</code>. Leggi due punti (x1 y1 x2 y2) e stampa <code>Distanza: …</code> con due decimali.</p>", k.testo(),
        casi(lambda r: [r.randint(-10, 10) for _ in range(4)], L + "dist"))
    tipo_f = "typedef struct {\n    int num, den;\n} Frazione;" if L == "c" else "struct Frazione {\n    int num, den;\n};"
    k = K(L).funz(tipo_f).funz("int mcd(int a, int b) {\n    while (b != 0) {\n        int r = a % b;\n        a = b;\n        b = r;\n    }\n    return a;\n}").funz(
        "Frazione somma(Frazione a, Frazione b) {\n    Frazione s;\n    s.num = a.num * b.den + b.num * a.den;\n    s.den = a.den * b.den;\n    int m = mcd(s.num, s.den);\n    s.num /= m;\n    s.den /= m;\n    return s;\n}").ln("Frazione a, b;").ln(
        *(['scanf("%d %d %d %d", &a.num, &a.den, &b.num, &b.den);'] if L == "c" else ["cin >> a.num >> a.den >> b.num >> b.den;"]), "Frazione s = somma(a, b);").stampa("{s.num:d}/{s.den:d}")
    R.P("t9-frazioni", "Somma di frazioni", 9, "medio", "<p>Definisci una <code>struct Frazione</code> (numeratore e denominatore positivi). Leggi due frazioni come <code>1 2 1 3</code> (cioè 1/2 e 1/3) e stampa la somma ridotta ai minimi termini, come <code>5/6</code>.</p>", k.testo(),
        casi(lambda r: [r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)], L + "fraz"))
    if L == "c":
        k = K(L).funz("enum Giorno { LUN, MAR, MER, GIO, VEN, SAB, DOM };").leggi("int", "g").ln("enum Giorno d = (enum Giorno) ((g - 1) % 7);", "if (d == SAB || d == DOM) {", "    " + K(L).s("fine settimana"), "} else {", "    " + K(L).s("giorno feriale"), "}")
    else:
        k = K(L).funz("enum Giorno { LUN, MAR, MER, GIO, VEN, SAB, DOM };").leggi("int", "g").ln("Giorno d = static_cast<Giorno>((g - 1) % 7);", "if (d == SAB || d == DOM) {", "    " + K(L).s("fine settimana"), "} else {", "    " + K(L).s("giorno feriale"), "}")
    R.P("t9-enum", "Feriale o festivo", 9, "facile", "<p>Definisci <code>enum Giorno { LUN, MAR, MER, GIO, VEN, SAB, DOM }</code>. Leggi un numero di giorno (1 = lunedì, e si ricomincia dopo 7: 8 è di nuovo lunedì) e stampa <code>fine settimana</code> o <code>giorno feriale</code>.</p>", k.testo(),
        casi(lambda r: [r.randint(1, 30)], L + "enum"))


# ------------------------------------------------------------------ file
FILES = {
    "numeri.txt": "12\n7\n-3\n45\n0\n18\n7\n",
    "divina.txt": "Nel mezzo del cammin di nostra vita\nmi ritrovai per una selva oscura\nche la diritta via era smarrita\n\nAhi quanto a dir qual era e cosa dura\n",
    "voti.csv": "Ada,28\nBob,19\nEva,30\nUgo,24\nLia,27\n",
    "vuoto.txt": "",
    "spesa.txt": "pane 2\nlatte 1\nuova 6\nmele 4\n",
}


def file_(R, L):
    gen = lambda r, i: [["numeri.txt", "divina.txt", "spesa.txt", "voti.csv", "nessuno.txt", "vuoto.txt"][i % 6]]

    def P(id, title, diff, text, corpo_c, corpo_cpp, g=gen, files=FILES):
        k = K(L).include(c="string.h", cpp="string fstream")
        k.leggi("parola", "nomefile")
        if L == "c":
            k.ln("FILE *f = fopen(nomefile, \"r\");", "if (f == NULL) {", "    " + K(L).s("File non trovato"), "    return 0;", "}", *corpo_c, "fclose(f);")
        else:
            k.ln("ifstream f(nomefile);", "if (!f) {", "    " + K(L).s("File non trovato"), "    return 0;", "}", *corpo_cpp)
        R.P(f"f10-{id}", title, 10, diff, f"<p>Leggi il nome di un file e aprilo (se non esiste stampa <code>File non trovato</code>). {text}</p>", k.testo(), casi(g, L + "f" + id), files=files)
    P("righe", "Quante righe", "facile", "Stampa quante righe contiene, come <code>Righe: 5</code>.",
      ["char riga[256];", "int n = 0;", "while (fgets(riga, sizeof riga, f) != NULL) {", "    n++;", "}", K(L).s("Righe: {n:d}")],
      ["string riga;", "int n = 0;", "while (getline(f, riga)) {", "    n++;", "}", K(L).s("Righe: {n:d}")])
    P("caratteri", "Quanti caratteri", "facile", "Stampa quanti caratteri contiene, a capo compresi, come <code>Caratteri: 120</code>.",
      ["int n = 0;", "while (fgetc(f) != EOF) {", "    n++;", "}", K(L).s("Caratteri: {n:d}")],
      ["int n = 0;", "char c;", "while (f.get(c)) {", "    n++;", "}", K(L).s("Caratteri: {n:d}")])
    P("parole", "Quante parole", "facile", "Stampa quante parole contiene (sequenze separate da spazi o a capo), come <code>Parole: 26</code>.",
      ["char w[100];", "int n = 0;", 'while (fscanf(f, "%99s", w) == 1) {', "    n++;", "}", K(L).s("Parole: {n:d}")],
      ["string w;", "int n = 0;", "while (f >> w) {", "    n++;", "}", K(L).s("Parole: {n:d}")])
    gn = lambda r, i: [["numeri.txt", "nessuno.txt", "numeri.txt"][i % 3]]
    P("somma-numeri", "Somma dei numeri", "facile", "Il file contiene un intero per riga: stampa la loro somma (<code>Somma: 86</code>) e quanti sono (<code>Numeri: 7</code>).",
      ["int x, s = 0, n = 0;", 'while (fscanf(f, "%d", &x) == 1) {', "    s += x;", "    n++;", "}", K(L).s("Somma: {s:d}"), K(L).s("Numeri: {n:d}")],
      ["int x, s = 0, n = 0;", "while (f >> x) {", "    s += x;", "    n++;", "}", K(L).s("Somma: {s:d}"), K(L).s("Numeri: {n:d}")], g=gn)
    P("max-numeri", "Il numero più grande", "facile", "Il file contiene un intero per riga (almeno uno): stampa il più grande, come <code>Massimo: 45</code>.",
      ["int x, m = 0, primo = 1;", 'while (fscanf(f, "%d", &x) == 1) {', "    if (primo || x > m) {", "        m = x;", "        primo = 0;", "    }", "}", K(L).s("Massimo: {m:d}")],
      ["int x, m = 0;", "bool primo = true;", "while (f >> x) {", "    if (primo || x > m) {", "        m = x;", "        primo = false;", "    }", "}", K(L).s("Massimo: {m:d}")], g=gn)
    P("riga-lunga", "La riga più lunga", "medio", "Stampa la riga più lunga (la prima, a parità), senza il carattere di a capo.",
      ["char riga[256], best[256] = \"\";", "while (fgets(riga, sizeof riga, f) != NULL) {", '    riga[strcspn(riga, "\\n")] = \'\\0\';', "    if (strlen(riga) > strlen(best)) {", "        strcpy(best, riga);", "    }", "}", K(L).s("{best:s}")],
      ["string riga, best;", "while (getline(f, riga)) {", "    if (riga.length() > best.length()) {", "        best = riga;", "    }", "}", 'cout << best << "\\n";'],
      g=lambda r, i: [["divina.txt", "spesa.txt", "voti.csv", "nessuno.txt"][i % 4]])
    P("numera", "Righe numerate", "facile", "Stampa ogni riga preceduta dal suo numero e da due punti, come <code>1: pane 2</code>.",
      ["char riga[256];", "int n = 0;", "while (fgets(riga, sizeof riga, f) != NULL) {", '    riga[strcspn(riga, "\\n")] = \'\\0\';', "    n++;", "    " + K(L).s("{n:d}: {riga:s}"), "}"],
      ["string riga;", "int n = 0;", "while (getline(f, riga)) {", "    n++;", '    cout << n << ": " << riga << "\\n";', "}"],
      g=lambda r, i: [["divina.txt", "spesa.txt", "voti.csv", "nessuno.txt"][i % 4]])
    P("spesa", "La lista della spesa", "medio", "Il file contiene righe come <code>pane 2</code> (prodotto e quantità): stampa il prodotto con la quantità più grande e il totale degli articoli, come <code>Più comprato: uova</code> e <code>Totale: 13</code>.",
      ["char p[50], best[50] = \"\";", "int q, m = -1, t = 0;", 'while (fscanf(f, "%49s %d", p, &q) == 2) {', "    t += q;", "    if (q > m) {", "        m = q;", "        strcpy(best, p);", "    }", "}", K(L).s("Più comprato: {best:s}"), K(L).s("Totale: {t:d}")],
      ["string p, best;", "int q, m = -1, t = 0;", "while (f >> p >> q) {", "    t += q;", "    if (q > m) {", "        m = q;", "        best = p;", "    }", "}", 'cout << "Più comprato: " << best << "\\n";', K(L).s("Totale: {t:d}")],
      g=lambda r, i: [["spesa.txt", "nessuno.txt", "spesa.txt"][i % 3]])
    P("voti-csv", "Media da un CSV", "medio", "Il file ha righe come <code>Ada,28</code>: stampa la media dei voti con due decimali (<code>Media: 25.60</code>) e il nome di chi ha il voto più alto (<code>Migliore: Eva</code>).",
      ["char nome[50], best[50] = \"\";", "int v, m = -1, n = 0;", "double t = 0;", 'while (fscanf(f, " %49[^,],%d", nome, &v) == 2) {', "    t += v;", "    n++;", "    if (v > m) {", "        m = v;", "        strcpy(best, nome);", "    }", "}",
       "if (n > 0) {", "    " + K(L).s("Media: {t / n:f}"), "    " + K(L).s("Migliore: {best:s}"), "}"],
      ["string riga, best;", "int m = -1, n = 0;", "double t = 0;", "while (getline(f, riga)) {", "    size_t k = riga.find(',');", "    string nome = riga.substr(0, k);", "    int v = stoi(riga.substr(k + 1));", "    t += v;", "    n++;", "    if (v > m) {", "        m = v;", "        best = nome;", "    }", "}",
       "if (n > 0) {", "    " + K(L).s("Media: {t / n:f}"), '    cout << "Migliore: " << best << "\\n";', "}"],
      g=lambda r, i: [["voti.csv", "nessuno.txt", "voti.csv"][i % 3]])
    k = K(L).include(c="string.h", cpp="string fstream")
    k.leggi("parola", "parola")
    if L == "c":
        k.ln('FILE *f = fopen("divina.txt", "r");', "if (f == NULL) {", "    return 1;", "}", "char w[100];", "int n = 0;", 'while (fscanf(f, "%99s", w) == 1) {', "    if (strcmp(w, parola) == 0) {", "        n++;", "    }", "}", "fclose(f);")
    else:
        k.ln('ifstream f("divina.txt");', "string w;", "int n = 0;", "while (f >> w) {", "    if (w == parola) {", "        n++;", "    }", "}")
    k.stampa("{parola:s}: {n:d}" if L == "c" else "{parola:s}: {n:d}")
    R.P("f10-cerca-parola", "Cerca una parola", 10, "medio", "<p>Leggi una parola e conta quante volte compare (identica) nel file <code>divina.txt</code>, come <code>era: 2</code>.</p>", k.testo(),
        casi(lambda r: [r.choice(["era", "la", "via", "Nel", "vita", "gatto", "che"])], L + "cerca"), files=FILES)
    k = K(L).include(cpp="fstream")
    k.leggi("int", "n")
    if L == "c":
        k.ln('FILE *f = fopen("quadrati.txt", "w");', "if (f == NULL) {", "    return 1;", "}", "for (int i = 1; i <= n; i++) {", '    fprintf(f, "%d\\n", i * i);', "}", "fclose(f);",
             'f = fopen("quadrati.txt", "r");', "if (f == NULL) {", "    return 1;", "}", "int x, s = 0;", 'while (fscanf(f, "%d", &x) == 1) {', "    s += x;", "}", "fclose(f);")
    else:
        k.ln('ofstream out("quadrati.txt");', "for (int i = 1; i <= n; i++) {", '    out << i * i << "\\n";', "}", "out.close();", 'ifstream in("quadrati.txt");', "int x, s = 0;", "while (in >> x) {", "    s += x;", "}")
    k.stampa("Somma letta dal file: {s:d}")
    R.P("f10-scrivi", "Scrivere e rileggere", 10, "medio", "<p>Leggi n, scrivi nel file <code>quadrati.txt</code> i quadrati da 1 a n (uno per riga), chiudilo, riaprilo in lettura e stampa la somma dei numeri letti, come <code>Somma letta dal file: 14</code>.</p>", k.testo(),
        casi(lambda r: [r.randint(1, 20)], L + "scrivi"))


# ------------------------------------------------------------------ ricorsione, ordinamento e ricerca
def ricorsione(R, L):
    def P(id, title, diff, text, f, corpo, gen, ch=11):
        k = K(L).funz(f).ln(*corpo)
        R.P(f"r{ch}-{id}", title, ch, diff, text, k.testo(), casi(gen, L + "r" + id))
    ll = "long long"
    P("fattoriale", "Fattoriale ricorsivo", "facile", "<p>Scrivi una funzione <b>ricorsiva</b> per il fattoriale (caso base: 0! = 1). Leggi n (al massimo 20) e stampa n!.</p>",
      f"{ll} fatt(int n) {{\n    if (n <= 1) {{\n        return 1;\n    }}\n    return n * fatt(n - 1);\n}}", ["int n;", *(['scanf("%d", &n);', 'printf("%lld\\n", fatt(n));'] if L == "c" else ["cin >> n;", 'cout << fatt(n) << "\\n";'])],
      lambda r: [r.randint(0, 20)])
    P("fibonacci", "Fibonacci ricorsivo", "facile", "<p>Scrivi una funzione <b>ricorsiva</b> <code>fib(n)</code> (fib(0) = 0, fib(1) = 1). Leggi n (al massimo 25) e stampa fib(n).</p>",
      "int fib(int n) {\n    if (n < 2) {\n        return n;\n    }\n    return fib(n - 1) + fib(n - 2);\n}", ["int n;", *(['scanf("%d", &n);'] if L == "c" else ["cin >> n;"]), K(L).s("{fib(n):d}")], lambda r: [r.randint(0, 25)])
    P("somma-cifre", "Somma delle cifre ricorsiva", "facile", "<p>Scrivi una funzione <b>ricorsiva</b> che somma le cifre di un intero non negativo. Leggi n e stampa la somma.</p>",
      "int cifre(int n) {\n    if (n < 10) {\n        return n;\n    }\n    return n % 10 + cifre(n / 10);\n}", ["int n;", *(['scanf("%d", &n);'] if L == "c" else ["cin >> n;"]), K(L).s("{cifre(n):d}")], lambda r: [r.randint(0, 999999)])
    P("binario", "In binario", "medio", "<p>Scrivi una funzione <b>ricorsiva</b> <code>void binario(int n)</code> che stampa n in base 2 (prima le cifre più significative). Leggi n ≥ 0 e stampalo in binario, poi vai a capo.</p>",
      "void binario(int n) {\n    if (n >= 2) {\n        binario(n / 2);\n    }\n    " + K(L).s("{n % 2:d}", a_capo=False) + "\n}", ["int n;", *(['scanf("%d", &n);'] if L == "c" else ["cin >> n;"]), "binario(n);", K(L).s("")],
      lambda r: [r.randint(0, 1000)])
    P("hanoi", "Torre di Hanoi", "difficile", "<p>Leggi il numero di dischi n e stampa le mosse per spostarli dal paletto A al paletto C usando B, una per riga come <code>A -> C</code>. La funzione è ricorsiva: sposta n−1 dischi su B, il disco grande su C, poi gli n−1 su C.</p>",
      "void hanoi(int n, char da, char a, char via) {\n    if (n == 0) {\n        return;\n    }\n    hanoi(n - 1, da, via, a);\n    " + K(L).s("{da:c} -> {a:c}") + "\n    hanoi(n - 1, via, a, da);\n}", ["int n;", *(['scanf("%d", &n);'] if L == "c" else ["cin >> n;"]), "hanoi(n, 'A', 'C', 'B');"],
      lambda r: [r.randint(1, 5)])
    P("potenza", "Potenza veloce", "medio", "<p>Scrivi una funzione <b>ricorsiva</b> per la potenza che dimezza l'esponente: b<sup>e</sup> = (b<sup>e/2</sup>)² se e è pari, altrimenti b · b<sup>e−1</sup>. Leggi base ed esponente e stampa il risultato.</p>",
      f"{ll} potenza({ll} b, int e) {{\n    if (e == 0) {{\n        return 1;\n    }}\n    if (e % 2 == 0) {{\n        {ll} m = potenza(b, e / 2);\n        return m * m;\n    }}\n    return b * potenza(b, e - 1);\n}}",
      ["int b, e;", *(['scanf("%d %d", &b, &e);', 'printf("%lld\\n", potenza(b, e));'] if L == "c" else ["cin >> b >> e;", 'cout << potenza(b, e) << "\\n";'])], lambda r: [r.randint(-4, 9), r.randint(0, 12)])
    P("mcd", "MCD ricorsivo", "facile", "<p>Scrivi una funzione <b>ricorsiva</b> per il massimo comun divisore: mcd(a, 0) = a, altrimenti mcd(b, a % b). Leggi due interi positivi e stampa <code>MCD: …</code>.</p>",
      "int mcd(int a, int b) {\n    if (b == 0) {\n        return a;\n    }\n    return mcd(b, a % b);\n}", ["int a, b;", *(['scanf("%d %d", &a, &b);'] if L == "c" else ["cin >> a >> b;"]), K(L).s("MCD: {mcd(a, b):d}")], lambda r: [r.randint(1, 300), r.randint(1, 300)])
    # ricerca binaria e ordinamenti (capitolo 12)
    lettura = (["int n;", 'scanf("%d", &n);', "int a[100];", "for (int i = 0; i < n; i++) {", '    scanf("%d", &a[i]);', "}"] if L == "c" else
               ["int n;", "cin >> n;", "vector<int> a(n);", "for (int &x : a) {", "    cin >> x;", "}"])
    def Q(id, title, diff, text, corpo, gen, f=None):
        k = K(L).include(cpp="vector algorithm")
        if f:
            k.funz(f)
        k.ln(*lettura).ln(*corpo)
        R.P(f"o12-{id}", title, 12, diff, "<p>Leggi n (al massimo 100) e n interi. " + text + "</p>", k.testo(), casi(gen, L + "o" + id))
    gen_sorted = lambda r: (lambda xs: [len(xs)] + xs + [r.choice(xs + [r.randint(-5, 105)])])(sorted(r.sample(range(0, 100), r.randint(1, 12))))
    Q("binaria", "Ricerca binaria", "medio", "I numeri sono in ordine crescente e tutti diversi. Poi leggi x e cercalo con la <b>ricerca binaria</b> (CS50 lezione 3): stampa <code>Trovato in posizione 3 dopo 2 confronti</code> oppure <code>Non trovato dopo 4 confronti</code>, contando quante volte confronti x con un elemento.",
      ["int x;", *(['scanf("%d", &x);'] if L == "c" else ["cin >> x;"]), "int lo = 0, hi = n - 1, passi = 0, pos = -1;", "while (lo <= hi) {", "    int m = (lo + hi) / 2;", "    passi++;", "    if (a[m] == x) {", "        pos = m;", "        break;", "    } else if (a[m] < x) {", "        lo = m + 1;", "    } else {", "        hi = m - 1;", "    }", "}",
       "if (pos >= 0) {", "    " + K(L).s("Trovato in posizione {pos:d} dopo {passi:d} confronti"), "} else {", "    " + K(L).s("Non trovato dopo {passi:d} confronti"), "}"], gen_sorted)
    stampa_a = ["for (int i = 0; i < n; i++) {", "    " + K(L).s("{a[i]:d} ", a_capo=False), "}", K(L).s("")]
    gen_a = lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-20, 60) for _ in range(r.randint(1, 10))])
    Q("insertion", "Insertion sort", "medio", "Ordinali in modo crescente con l'insertion sort (ogni elemento si inserisce al suo posto nella parte già ordinata) e stampali su una riga.",
      ["for (int i = 1; i < n; i++) {", "    int x = a[i];", "    int j = i - 1;", "    while (j >= 0 && a[j] > x) {", "        a[j + 1] = a[j];", "        j--;", "    }", "    a[j + 1] = x;", "}"] + stampa_a, gen_a)
    Q("mediana", "La mediana", "medio", "Stampa la mediana con due decimali: ordina i numeri; se n è dispari è quello in mezzo, se è pari la media dei due centrali.",
      (["for (int i = 1; i < n; i++) {", "    int x = a[i];", "    int j = i - 1;", "    while (j >= 0 && a[j] > x) {", "        a[j + 1] = a[j];", "        j--;", "    }", "    a[j + 1] = x;", "}"] if L == "c" else ["sort(a.begin(), a.end());"]) +
      ["double med;", "if (n % 2 == 1) {", "    med = a[n / 2];", "} else {", "    med = (a[n / 2 - 1] + a[n / 2]) / 2.0;", "}", K(L).s("Mediana: {med:f}")], gen_a)
    Q("moda", "La moda", "medio", "Stampa il valore che compare più volte (il più piccolo, a parità) e quante volte, come <code>Moda: 4 (3 volte)</code>.",
      ["int moda = a[0], volte = 0;", "for (int i = 0; i < n; i++) {", "    int c = 0;", "    for (int j = 0; j < n; j++) {", "        if (a[j] == a[i]) {", "            c++;", "        }", "    }", "    if (c > volte || (c == volte && a[i] < moda)) {", "        moda = a[i];", "        volte = c;", "    }", "}",
       K(L).s("Moda: {moda:d} ({volte:d} volte)")], lambda r: (lambda xs: [len(xs)] + xs)([r.randint(0, 6) for _ in range(r.randint(1, 12))]))
    if L == "cpp":
        Q("sort-stl", "sort della libreria", "facile", "Ordinali in modo decrescente con <code>sort</code> di <code>&lt;algorithm&gt;</code> (con <code>greater&lt;int&gt;()</code>) e stampali su una riga.",
          ["sort(a.begin(), a.end(), greater<int>());"] + stampa_a, gen_a)
    else:
        Q("qsort", "qsort della libreria", "medio", "Ordinali in modo decrescente con <code>qsort</code> di <code>stdlib.h</code>, scrivendo la funzione di confronto, e stampali su una riga.",
          ["qsort(a, n, sizeof(int), confronta);"] + stampa_a, gen_a, f="int confronta(const void *x, const void *y) {\n    int a = *(const int *) x, b = *(const int *) y;\n    return (a < b) - (a > b);\n}")
        R.tutti[-1]["ref"] = R.tutti[-1]["ref"].replace("#include <stdio.h>", "#include <stdio.h>\n#include <stdlib.h>", 1)
    Q("unisci", "Unire due liste ordinate", "difficile", "I numeri sono in ordine crescente. Poi leggi m e altri m interi, anche loro in ordine. Stampa su una riga tutti i numeri in ordine, fondendo le due liste in un solo passaggio (il <i>merge</i> del merge sort).",
      [*(["int m;", 'scanf("%d", &m);', "int b[100];", "for (int i = 0; i < m; i++) {", '    scanf("%d", &b[i]);', "}"] if L == "c" else ["int m;", "cin >> m;", "vector<int> b(m);", "for (int &x : b) {", "    cin >> x;", "}"]),
       "int i = 0, j = 0;", "while (i < n || j < m) {", "    if (j >= m || (i < n && a[i] <= b[j])) {", "        " + K(L).s("{a[i]:d} ", a_capo=False), "        i++;", "    } else {", "        " + K(L).s("{b[j]:d} ", a_capo=False), "        j++;", "    }", "}", K(L).s("")],
      lambda r: (lambda xs, ys: [len(xs)] + xs + [len(ys)] + ys)(sorted(r.randint(0, 50) for _ in range(r.randint(1, 7))), sorted(r.randint(0, 50) for _ in range(r.randint(1, 7)))))


# ------------------------------------------------------------------ i progetti del video (sfide extra)
def progetti(R, L):
    def P(id, title, diff, text, k, gen):
        R.P(f"x13-{id}", title, 13, diff, text, k.testo(), casi(gen, L + "x" + id))
    S = lambda t: K(L).s(t)
    k = K(L).ln("double saldo = 0;", "int scelta;").ln("do {").leggi_in("int", "scelta", ind="    ").ln(
        "    if (scelta == 1) {", "        " + S("Saldo: {saldo:f}"), "    } else if (scelta == 2 || scelta == 3) {", "        double x;").leggi_in("double", "x", ind="        ").ln(
        "        if (x <= 0) {", "            " + S("Importo non valido"), "        } else if (scelta == 3 && x > saldo) {", "            " + S("Fondi insufficienti"), "        } else if (scelta == 2) {", "            saldo += x;", "        } else {", "            saldo -= x;", "        }",
        "    } else if (scelta != 4) {", "        " + S("Scelta non valida"), "    }", "} while (scelta != 4);", S("Arrivederci! Saldo finale: {saldo:f}"))
    P("banca", "Il programma della banca", "difficile", "<p>Il progetto del video. Leggi una scelta alla volta: <code>1</code> stampa <code>Saldo: …</code>; <code>2</code> legge un importo e lo versa; <code>3</code> legge un importo e lo preleva; <code>4</code> esce. Gli importi ≤ 0 danno <code>Importo non valido</code>, un prelievo oltre il saldo <code>Fondi insufficienti</code>, un'altra scelta <code>Scelta non valida</code>. Alla fine stampa <code>Arrivederci! Saldo finale: …</code>. Gli importi con due decimali.</p>", k,
      lambda r: sum([r.choice([[1], [2, r.randint(-10, 300)], [3, r.randint(1, 400)], [7]]) for _ in range(r.randint(2, 7))], []) + [1, 4])
    k = K(L).include(c="ctype.h", cpp="cctype").ln("const char *domande[] = {\"Capitale d'Italia? A) Roma B) Milano C) Napoli\", \"2 + 2 * 2? A) 8 B) 6 C) 4\", \"Chi ha inventato il C? A) Ritchie B) Gates C) Jobs\"};" if L == "c" else
                                                   "string domande[] = {\"Capitale d'Italia? A) Roma B) Milano C) Napoli\", \"2 + 2 * 2? A) 8 B) 6 C) 4\", \"Chi ha inventato il C? A) Ritchie B) Gates C) Jobs\"};",
                                                   "char giuste[] = {'A', 'B', 'A'};", "int punti = 0;", "for (int i = 0; i < 3; i++) {", "    " + (S("{domande[i]:s}") if L == "c" else 'cout << domande[i] << "\\n";'), "    char r;",
                                                   *(['    scanf(" %c", &r);'] if L == "c" else ["    cin >> r;"]), "    if (toupper(r) == giuste[i]) {", "        " + S("Giusto!"), "        punti++;", "    } else {", "        " + S("Sbagliato: era {giuste[i]:c}"), "    }", "}", S("Punteggio: {punti:d}/3"))
    if L == "cpp":
        k.include(cpp="string")
    P("quiz", "Il gioco a quiz", "medio", "<p>Il quiz del video con tre domande fisse (le stampa il programma, come nella soluzione): <i>Capitale d'Italia?</i> (A), <i>2 + 2 * 2?</i> (B), <i>Chi ha inventato il C?</i> (A). Leggi una risposta (una lettera, anche minuscola) dopo ogni domanda e stampa <code>Giusto!</code> o <code>Sbagliato: era A</code>; alla fine <code>Punteggio: 2/3</code>.</p>", k,
      lambda r: [r.choice("ABCabc") for _ in range(3)])
    k = K(L).include(c="string.h", cpp="string")
    if L == "c":
        k.leggi("parola", "segreta").ln("int n = (int) strlen(segreta);", "char vista[100];", "for (int i = 0; i < n; i++) {", "    vista[i] = '_';", "}", "vista[n] = '\\0';", "int errori = 0, mancano = n;", "while (errori < 6 && mancano > 0) {",
                                        "    char c;", '    scanf(" %c", &c);', "    int trovata = 0;", "    for (int i = 0; i < n; i++) {", "        if (segreta[i] == c && vista[i] == '_') {", "            vista[i] = c;", "            mancano--;", "            trovata = 1;", "        }", "    }",
                                        "    if (!trovata) {", "        errori++;", "    }", '    printf("%s (errori: %d)\\n", vista, errori);', "}", "if (mancano == 0) {", '    printf("Hai vinto!\\n");', "} else {", '    printf("Hai perso: era %s\\n", segreta);', "}")
    else:
        k.leggi("parola", "segreta").ln("string vista(segreta.length(), '_');", "int errori = 0, mancano = (int) segreta.length();", "while (errori < 6 && mancano > 0) {", "    char c;", "    cin >> c;", "    bool trovata = false;", "    for (size_t i = 0; i < segreta.length(); i++) {",
                                        "        if (segreta[i] == c && vista[i] == '_') {", "            vista[i] = c;", "            mancano--;", "            trovata = true;", "        }", "    }", "    if (!trovata) {", "        errori++;", "    }",
                                        '    cout << vista << " (errori: " << errori << ")\\n";', "}", "if (mancano == 0) {", '    cout << "Hai vinto!\\n";', "} else {", '    cout << "Hai perso: era " << segreta << "\\n";', "}")
    P("impiccato", "L'impiccato", "difficile", "<p>Leggi la parola segreta (minuscola) e poi una lettera alla volta. Dopo ogni lettera stampa la parola con le lettere scoperte e <code>_</code> al posto delle altre, e gli errori, come <code>c_a_ (errori: 1)</code>. Una lettera già scoperta o assente conta come errore solo se non è nella parola. Finisce con <code>Hai vinto!</code> o, dopo 6 errori, <code>Hai perso: era ciao</code>.</p>", k,
      lambda r: (lambda w: [w] + r.sample("abcdefghilmnoprstuvz", r.randint(4, 12)))(r.choice(["ciao", "casa", "programma", "radar", "computer", "zebra"])))
    k = K(L).include(c="ctype.h", cpp="cctype").ln("char a, b;").ln(*(['scanf(" %c %c", &a, &b);'] if L == "c" else ["cin >> a >> b;"])).ln("a = (char) toupper(a);", "b = (char) toupper(b);",
                                                                                                            "if (a == b) {", "    " + S("Pareggio"), "} else if ((a == 'S' && b == 'F') || (a == 'F' && b == 'C') || (a == 'C' && b == 'S')) {", "    " + S("Vince il primo"), "} else {", "    " + S("Vince il secondo"), "}")
    P("sasso-carta-forbici", "Sasso, carta, forbici", "facile", "<p>Leggi le mosse di due giocatori come lettere (<code>S</code> sasso, <code>C</code> carta, <code>F</code> forbici, anche minuscole) e stampa <code>Pareggio</code>, <code>Vince il primo</code> o <code>Vince il secondo</code>. Il sasso batte le forbici, le forbici la carta, la carta il sasso.</p>", k,
      lambda r: [r.choice("SCFscf"), r.choice("SCFscf")])
    k = K(L).include(c="string.h", cpp="string").leggi("parola", "numero")
    corpo = ["int somma = 0, doppio = 0;", f"for (int i = {'(int) strlen(numero)' if L == 'c' else '(int) numero.length()'} - 1; i >= 0; i--) {{", "    int d = numero[i] - '0';", "    if (doppio) {", "        d *= 2;", "        if (d > 9) {", "            d -= 9;", "        }", "    }", "    somma += d;", "    doppio = !doppio;", "}",
             "if (somma % 10 == 0) {", "    " + S("valida"), "} else {", "    " + S("non valida"), "}"]
    k.ln(*corpo)
    P("carta-credito", "Validatore di carte di credito", "difficile", "<p>Il progetto del video di C++ (e il problem set <i>Credit</i> di CS50): leggi un numero di carta come stringa di cifre e controlla l'algoritmo di Luhn. Partendo dall'ultima cifra, raddoppia una cifra sì e una no (se il doppio supera 9 togli 9), somma tutto: la carta è <code>valida</code> se la somma è multipla di 10, altrimenti <code>non valida</code>.</p>", k,
      lambda r: [r.choice(["4532015112830366", "4111111111111111", "1234567812345678", "79927398713", "79927398710", "6011514433546201", "378282246310005", "5555555555554444"])])
    k = K(L).ln("char t[9];").ln(*(["for (int i = 0; i < 9; i++) {", '    scanf(" %c", &t[i]);', "}"] if L == "c" else ["for (int i = 0; i < 9; i++) {", "    cin >> t[i];", "}"])).ln(
        "int linee[8][3] = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}, {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};", "char vince = '-';", "for (int i = 0; i < 8; i++) {", "    char c = t[linee[i][0]];",
        "    if (c != '.' && c == t[linee[i][1]] && c == t[linee[i][2]]) {", "        vince = c;", "    }", "}", "if (vince != '-') {", "    " + S("Vince {vince:c}"), "} else {", "    " + S("Nessun vincitore"), "}")
    P("tris", "Chi vince a tris?", "medio", "<p>Leggi la griglia del tris come 9 caratteri (<code>X</code>, <code>O</code> o <code>.</code> per la casella vuota), riga per riga, e stampa <code>Vince X</code>, <code>Vince O</code> o <code>Nessun vincitore</code> (al massimo un giocatore ha un tris). Il tris del video, con un array delle 8 linee.</p>", k,
      lambda r: list(r.choice(["XXXO.O...", "XO.XO.X..", "O.X.OX..O", "XOXOXOOXO", ".........", "XXOOOXXOX", "..X.X.X.O"])))
    k = K(L).leggi("int", "n").ln("int pari = 0, dispari = 0, somma = 0, mx = 0, mn = 0;", "for (int i = 0; i < n; i++) {", "    int x;").leggi_in("int", "x", ind="    ").ln(
        "    if (i == 0 || x > mx) {", "        mx = x;", "    }", "    if (i == 0 || x < mn) {", "        mn = x;", "    }", "    if (x % 2 == 0) {", "        pari++;", "    } else {", "        dispari++;", "    }", "    somma += x;", "}",
        S("Pari: {pari:d}, dispari: {dispari:d}"), S("Minimo: {mn:d}, massimo: {mx:d}"), S("Media: {(double) somma / n:f}"))
    P("statistiche", "Statistiche", "medio", "<p>Leggi n (almeno 1) e n interi, e stampa su tre righe quanti sono pari e dispari, il minimo e il massimo, e la media con due decimali, come <code>Pari: 2, dispari: 3</code>, <code>Minimo: -4, massimo: 9</code>, <code>Media: 2.40</code>.</p>", k,
      lambda r: (lambda xs: [len(xs)] + xs)([r.randint(-30, 50) for _ in range(r.randint(1, 9))]))
    k = K(L).ln("double totale = 0;", "int articoli = 0;").ln(*(["char nome[50];", 'while (scanf("%49s", nome) == 1 && strcmp(nome, "fine") != 0) {', "    double prezzo;", "    int q;", '    scanf("%lf %d", &prezzo, &q);'] if L == "c" else
                                                               ["string nome;", 'while (cin >> nome && nome != "fine") {', "    double prezzo;", "    int q;", "    cin >> prezzo >> q;"]),
                                                             "    totale += prezzo * q;", "    articoli += q;", "}", S("Articoli: {articoli:d}"), S("Totale: {totale:f}"))
    k.include(c="string.h", cpp="string")
    P("carrello", "Il carrello della spesa", "medio", "<p>Leggi gli articoli uno alla volta come nome, prezzo e quantità (<code>pane 1.20 2</code>) finché non arriva la parola <code>fine</code>. Stampa il numero di articoli (<code>Articoli: 5</code>) e il totale con due decimali (<code>Totale: 7.40</code>).</p>", k,
      lambda r: sum([[r.choice(["pane", "latte", "uova", "mele", "caffè"]), r.choice([0.99, 1.2, 2.5, 3.0, 4.75]), r.randint(1, 5)] for _ in range(r.randint(1, 5))], []) + ["fine"])


def tutti(R, L):
    stringhe(R, L)
    memoria(R, L)
    strutture(R, L)
    file_(R, L)
    ricorsione(R, L)
    progetti(R, L)

# PYTHONLE — esercizi "funzione" per C e C++: si scrive solo la funzione; il main di prova (generato qui dalla firma)
# legge il numero del test, chiama la funzione con quei valori e stampa il risultato.
from .core import rng
from .programmi_c import PYPRED, PRED

# tipi dei parametri: int, double, char, str (stringa in lettura), arr (array di int: in C con la lunghezza dopo), int_x (un int qualsiasi)
# tipi di ritorno: int, long, double, bool, char, str (C++: string; C: scritta in un buffer out), arr (modifica l'array, si stampa dopo)


def _lit(v, t, L, nome):
    """(dichiarazioni prima della chiamata, argomenti, come si mostra)"""
    if t == "int":
        return [], [str(v)], str(v)
    if t == "double":
        s = repr(float(v))
        return [], [s], s
    if t == "char":
        return [], [repr(v) if v != "'" else "'\\''"], repr(v)
    if t == "str":
        q = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return [], [q], q
    if t == "arr":
        corpo = "{" + ", ".join(map(str, v)) + "}"
        if L == "c":
            return [f"int {nome}[] = {corpo if v else '{0}'};"], [nome, str(len(v))], f"{corpo}, {len(v)}"
        return [f"vector<int> {nome} = {corpo};"], [nome], corpo
    raise ValueError(t)


def driver(L, proto, chiamate, prefisso=""):
    """Il main di prova: chiamate è una lista di righe C/C++ già pronte, una per test."""
    if L == "c":
        head = "#include <stdio.h>\n#include <stdbool.h>\n#include <string.h>\n" + prefisso + proto + ";\n\nint main(void) {\n    int k;\n    if (scanf(\"%d\", &k) != 1) {\n        return 1;\n    }\n    switch (k) {\n"
    else:
        head = "#include <iostream>\n#include <iomanip>\n#include <string>\n#include <vector>\nusing namespace std;\n" + prefisso + proto + ";\n\nint main() {\n    int k;\n    cin >> k;\n    switch (k) {\n"
    casi = "".join(f"    case {i}: {{\n" + "".join("        " + r + "\n" for r in c) + "        break;\n    }\n" for i, c in enumerate(chiamate))
    return head + casi + "    }\n    return 0;\n}\n"


def _stampa(L, ret, expr, arr):
    """Le righe del main di prova che chiamano la funzione e stampano il risultato."""
    if ret == "arr":
        if L == "c":
            return [expr + ";", f"for (int i = 0; i < {arr[1]}; i++) {{", f'    printf("%d ", {arr[0]}[i]);', "}", 'printf("\\n");']
        return [expr + ";", f"for (int x : {arr[0]}) {{", '    cout << x << " ";', "}", 'cout << "\\n";']
    if L == "c":
        if ret == "str":
            return ["char out[512];", expr[:-1] + ", out);", 'printf("%s\\n", out);']
        if ret == "bool":
            return [f'printf("%s\\n", {expr} ? "true" : "false");']
        fmt = {"int": "%d", "long": "%lld", "double": "%.2f", "char": "%c"}[ret]
        return [f'printf("{fmt}\\n", {expr});']
    if ret == "bool":
        return [f'cout << ({expr} ? "true" : "false") << "\\n";']
    if ret == "double":
        return [f'cout << fixed << setprecision(2) << {expr} << "\\n";']
    return [f'cout << {expr} << "\\n";']


def firma(L, nome, ret, params):
    """La riga di dichiarazione della funzione nei due linguaggi."""
    rt = {"int": "int", "long": "long long", "double": "double", "bool": "bool", "char": "char", "arr": "void",
          "str": "void" if L == "c" else "string"}[ret]
    ps = []
    for t, n in params:
        if t == "arr":
            ps += ["int a[]", "int n"] if L == "c" else ["vector<int> &a" if ret == "arr" else "const vector<int> &a"]
        elif t == "str":
            ps.append(f"const char *{n}" if L == "c" else f"const string &{n}")
        else:
            ps.append(f"{t} {n}")
    if ret == "str" and L == "c":
        ps.append("char *out")
    return f"{rt} {nome}({', '.join(ps)})"


def F(R, L, id, title, ch, diff, text, nome, ret, params, corpo, casi, prefisso=""):
    """corpo: dict {"c": "...", "cpp": "..."} oppure una stringa uguale per i due (senza la riga della firma)."""
    corpo = corpo[L] if isinstance(corpo, dict) else corpo
    # le intestazioni che servono alla soluzione (e al main di prova)
    if L == "c" and ret == "bool" and "stdbool" not in prefisso:
        prefisso = "#include <stdbool.h>\n\n" + prefisso
    if L == "cpp" and any(t == "arr" for t, _ in params) and "<vector>" not in prefisso:
        prefisso = "#include <vector>\nusing namespace std;\n\n" + prefisso
    if L == "cpp" and (ret == "str" or any(t == "str" for t, _ in params)) and "<string>" not in prefisso:
        prefisso = "#include <string>\nusing namespace std;\n\n" + prefisso
    proto = firma(L, nome, ret, params)
    ref = prefisso + proto + " {\n" + "\n".join("    " + r if r.strip() else "" for r in corpo.strip("\n").split("\n")) + "\n}\n"
    chiamate, shows = [], []
    for args in casi:
        decl, argv, show = [], [], []
        for (t, n), v in zip(params, args):
            d, a, s = _lit(v, t, L, n)
            decl += d
            argv += a
            show.append(s)
        arr = None
        if any(t == "arr" for t, _ in params):  # nome dell'array (e lunghezza in C), per stamparlo dopo la chiamata
            j = [t for t, _ in params].index("arr")
            pos = sum(2 if t == "arr" and L == "c" else 1 for t, _ in params[:j])
            arr = argv[pos:pos + (2 if L == "c" else 1)]
        expr = f"{nome}({', '.join(argv)})"
        chiamate.append(decl + _stampa(L, ret, expr, arr))
        shows.append(f"{nome}({', '.join(show)})")
    drv = driver(L, proto, chiamate, prefisso)
    R.F(f"fn{ch}-{id}", title, ch, diff, f"<p>{text}</p>", ref, proto, drv, shows)


def casi_r(seed, gen, n=6):
    """n casi diversi; se gen accetta anche l'indice (gen(r, i)) può alternare i tipi di caso."""
    r, out, visti = rng(seed), [], set()
    due = gen.__code__.co_argcount - len(gen.__defaults__ or ()) >= 2
    for _ in range(n * 40):
        x = gen(r, len(out)) if due else gen(r)
        k = repr(x)
        if k not in visti:
            visti.add(k)
            out.append(x)
        if len(out) == n:
            break
    return out


def code(x):
    return f"<code>{x}</code>"


PAROLE = ["Ciao Mondo", "radar", "Anna", "programma", "C e C++", "abc 123", "x", "Hello, World!", "OTTO", "il cane abbaia", "Roma 2024", "zzz"]
# stringhe "estreme", senza qualche tipo di carattere: servono perché i test non diano sempre lo stesso risultato
ESTREME = ["aeiou", "123 456", "!?!", "ABC", "AEIOU", "e", "bcd", "2024", "OK!"]


MISTE = ["Roma 2024!", "C17, C++20?", "a1 b2 c3.", "Hello, World!", "x=1; y=22", "3 gatti, 2 cani"]


def stringa(r, i):
    """A rotazione: una parola qualsiasi, una stringa estrema, una stringa con un po' di tutto."""
    return ([r.choice(PAROLE), r.choice(ESTREME), r.choice(MISTE)][i % 3],)


def tutti(R, L):
    def S(seed):
        return L + seed

    # ---------------------------------------------------------------- 5: interi → vero/falso
    for id, title, desc, corpo, gen in [
        ("pari", "È pari?", "restituisce <code>true</code> se n è pari", "return n % 2 == 0;", lambda r: (r.randint(-50, 50),)),
        ("primo", "È primo?", "restituisce <code>true</code> se n è primo (0 e 1 non lo sono)", "if (n < 2) {\n    return false;\n}\nfor (int d = 2; d * d <= n; d++) {\n    if (n % d == 0) {\n        return false;\n    }\n}\nreturn true;",
         lambda r: (r.choice([0, 1, 2, 9, 97, 91, r.randint(2, 300)]),)),
        ("quadrato", "Quadrato perfetto", "restituisce <code>true</code> se n (≥ 0) è un quadrato perfetto (0, 1, 4, 9…), senza <code>sqrt</code>", "int i = 0;\nwhile (i * i < n) {\n    i++;\n}\nreturn i * i == n;",
         lambda r: (r.choice([0, 1, 16, 15, 49, 50, r.randint(0, 400)]),)),
        ("potenza2", "Potenza di 2", "restituisce <code>true</code> se n è una potenza di 2 (1, 2, 4, 8…)", "if (n < 1) {\n    return false;\n}\nwhile (n % 2 == 0) {\n    n /= 2;\n}\nreturn n == 1;",
         lambda r: (r.choice([0, 1, 2, 6, 64, 96, 1024, r.randint(1, 300)]),)),
        ("palindromo", "Numero palindromo", "restituisce <code>true</code> se n (≥ 0) si legge uguale al contrario", "int m = n, inv = 0;\nwhile (m > 0) {\n    inv = inv * 10 + m % 10;\n    m /= 10;\n}\nreturn inv == n;",
         lambda r: (r.choice([0, 7, 121, 123, 1221, 12321, r.randint(0, 9999)]),)),
        ("perfetto", "Numero perfetto", "restituisce <code>true</code> se n è uguale alla somma dei suoi divisori escluso sé stesso (6, 28)", "int s = 0;\nfor (int d = 1; d < n; d++) {\n    if (n % d == 0) {\n        s += d;\n    }\n}\nreturn n > 0 && s == n;",
         lambda r: (r.choice([6, 28, 496, 12, 1, r.randint(2, 500)]),)),
        ("bisestile", "Anno bisestile", "restituisce <code>true</code> se l'anno n è bisestile", "return (n % 4 == 0 && n % 100 != 0) || n % 400 == 0;", lambda r: (r.choice([1900, 2000, 2024, 2023, 2100, r.randint(1800, 2400)]),)),
        ("armstrong", "Numero di Armstrong", "restituisce <code>true</code> se n, di tre cifre, è uguale alla somma dei cubi delle sue cifre (153 = 1 + 125 + 27)", "int a = n / 100, b = n / 10 % 10, c = n % 10;\nreturn a * a * a + b * b * b + c * c * c == n;",
         lambda r: (r.choice([153, 370, 371, 407, 100, r.randint(100, 999)]),)),
        ("crescenti", "Cifre crescenti", "restituisce <code>true</code> se le cifre di n (≥ 0) sono strettamente crescenti da sinistra a destra (1359 sì, 1335 no)",
         "int ultima = 10;\nwhile (n > 0) {\n    if (n % 10 >= ultima) {\n        return false;\n    }\n    ultima = n % 10;\n    n /= 10;\n}\nreturn true;", lambda r: (r.choice([1359, 1335, 7, 12, 21, 13579, r.randint(0, 9999)]),)),
    ]:
        F(R, L, f"bool-{id}", title, 5, "facile" if id in ("pari", "bisestile") else "medio", f"Scrivi la funzione <code>{firma(L, 'verifica', 'bool', [('int', 'n')])}</code> che {desc}.",
          "verifica", "bool", [("int", "n")], corpo, casi_r(S(id), gen))
    F(R, L, "bool-multiplo", "Multiplo", 5, "facile", f"Scrivi <code>{firma(L, 'multiplo', 'bool', [('int', 'a'), ('int', 'b')])}</code> che restituisce <code>true</code> se a è multiplo di b (b diverso da 0).",
      "multiplo", "bool", [("int", "a"), ("int", "b")], "return a % b == 0;", casi_r(S("mult"), lambda r: (r.randint(-60, 60), r.randint(1, 9))))
    # ---------------------------------------------------------------- 5: interi → interi
    for id, title, nome, ret, params, desc, corpo, gen, diff in [
        ("fattoriale", "Fattoriale", "fattoriale", "long", [("int", "n")], "restituisce n! (n da 0 a 20)", "long long f = 1;\nfor (int i = 2; i <= n; i++) {\n    f *= i;\n}\nreturn f;", lambda r: (r.randint(0, 20),), "facile"),
        ("fibonacci", "Fibonacci", "fibonacci", "long", [("int", "n")], "restituisce l'n-esimo numero di Fibonacci (fib(0) = 0, fib(1) = 1), con un ciclo", "long long a = 0, b = 1;\nfor (int i = 0; i < n; i++) {\n    long long c = a + b;\n    a = b;\n    b = c;\n}\nreturn a;",
         lambda r: (r.randint(0, 60),), "medio"),
        ("mcd", "Massimo comun divisore", "mcd", "int", [("int", "a"), ("int", "b")], "restituisce il massimo comun divisore (algoritmo di Euclide)", "while (b != 0) {\n    int r = a % b;\n    a = b;\n    b = r;\n}\nreturn a;",
         lambda r: (r.randint(1, 300), r.randint(1, 300)), "medio"),
        ("mcm", "Minimo comune multiplo", "mcm", "int", [("int", "a"), ("int", "b")], "restituisce il minimo comune multiplo di due interi positivi", "int m = a;\nwhile (m % b != 0) {\n    m += a;\n}\nreturn m;",
         lambda r: (r.randint(1, 40), r.randint(1, 40)), "medio"),
        ("somma-cifre", "Somma delle cifre", "somma_cifre", "int", [("int", "n")], "restituisce la somma delle cifre di n (≥ 0)", "int s = 0;\nwhile (n > 0) {\n    s += n % 10;\n    n /= 10;\n}\nreturn s;", lambda r: (r.randint(0, 999999),), "facile"),
        ("conta-cifre", "Quante cifre", "conta_cifre", "int", [("int", "n")], "restituisce quante cifre ha n (≥ 0; 0 ha una cifra)", "int c = 1;\nwhile (n >= 10) {\n    n /= 10;\n    c++;\n}\nreturn c;", lambda r: (r.choice([0, 7, r.randint(10, 999999)]),), "facile"),
        ("inverti", "Cifre al contrario", "inverti", "int", [("int", "n")], "restituisce n con le cifre al contrario (1230 → 321)", "int r = 0;\nwhile (n > 0) {\n    r = r * 10 + n % 10;\n    n /= 10;\n}\nreturn r;", lambda r: (r.randint(0, 99999),), "facile"),
        ("potenza", "Potenza", "potenza", "long", [("int", "b"), ("int", "e")], "restituisce b elevato e (e ≥ 0), con un ciclo", "long long p = 1;\nfor (int i = 0; i < e; i++) {\n    p *= b;\n}\nreturn p;", lambda r: (r.randint(-6, 9), r.randint(0, 12)), "facile"),
        ("max3", "Il maggiore di tre", "max3", "int", [("int", "a"), ("int", "b"), ("int", "c")], "restituisce il maggiore", "int m = a;\nif (b > m) {\n    m = b;\n}\nif (c > m) {\n    m = c;\n}\nreturn m;", lambda r: tuple(r.randint(-50, 50) for _ in range(3)), "facile"),
        ("min3", "Il minore di tre", "min3", "int", [("int", "a"), ("int", "b"), ("int", "c")], "restituisce il minore", "int m = a;\nif (b < m) {\n    m = b;\n}\nif (c < m) {\n    m = c;\n}\nreturn m;", lambda r: tuple(r.randint(-50, 50) for _ in range(3)), "facile"),
        ("assoluto", "Valore assoluto", "assoluto", "int", [("int", "n")], "restituisce il valore assoluto, senza usare <code>abs</code>", "return n < 0 ? -n : n;", lambda r: (r.randint(-100, 100),), "facile"),
        ("segno", "Il segno", "segno", "int", [("int", "n")], "restituisce 1 se n è positivo, -1 se è negativo, 0 se è zero", "if (n > 0) {\n    return 1;\n}\nif (n < 0) {\n    return -1;\n}\nreturn 0;", lambda r: (r.choice([0, r.randint(-99, -1), r.randint(1, 99)]),), "facile"),
        ("cifra-max", "La cifra più grande", "cifra_max", "int", [("int", "n")], "restituisce la cifra più grande di n (≥ 0)", "int m = 0;\ndo {\n    if (n % 10 > m) {\n        m = n % 10;\n    }\n    n /= 10;\n} while (n > 0);\nreturn m;", lambda r: (r.randint(0, 999999),), "facile"),
        ("divisori", "Quanti divisori", "divisori", "int", [("int", "n")], "restituisce quanti divisori ha n (≥ 1), 1 e n compresi", "int c = 0;\nfor (int d = 1; d <= n; d++) {\n    if (n % d == 0) {\n        c++;\n    }\n}\nreturn c;", lambda r: (r.randint(1, 300),), "facile"),
        ("collatz", "Passi di Collatz", "collatz", "int", [("int", "n")], "restituisce quanti passi servono per arrivare a 1 (pari: dimezza, dispari: 3n + 1)", "int p = 0;\nwhile (n != 1) {\n    n = n % 2 == 0 ? n / 2 : 3 * n + 1;\n    p++;\n}\nreturn p;", lambda r: (r.randint(1, 500),), "medio"),
        ("triangolare", "Numero triangolare", "triangolare", "int", [("int", "n")], "restituisce 1 + 2 + … + n (0 se n è 0)", "int s = 0;\nfor (int i = 1; i <= n; i++) {\n    s += i;\n}\nreturn s;", lambda r: (r.randint(0, 200),), "facile"),
        ("cifre-pari", "Cifre pari", "cifre_pari", "int", [("int", "n")], "restituisce quante cifre pari ha n (≥ 0; lo 0 è pari)", "int c = 0;\ndo {\n    if (n % 10 % 2 == 0) {\n        c++;\n    }\n    n /= 10;\n} while (n > 0);\nreturn c;", lambda r: (r.randint(0, 999999),), "facile"),
        ("zeri", "Gli zeri", "zeri", "int", [("int", "n")], "restituisce quante cifre 0 ha n (≥ 0)", "int c = 0;\ndo {\n    if (n % 10 == 0) {\n        c++;\n    }\n    n /= 10;\n} while (n > 0);\nreturn c;", lambda r: (r.choice([0, 100, 1002, r.randint(0, 999999)]),), "facile"),
        ("somma-propri", "Somma dei divisori propri", "somma_propri", "int", [("int", "n")], "restituisce la somma dei divisori di n (≥ 1) escluso n", "int s = 0;\nfor (int d = 1; d < n; d++) {\n    if (n % d == 0) {\n        s += d;\n    }\n}\nreturn s;", lambda r: (r.randint(1, 500),), "facile"),
    ]:
        F(R, L, f"int-{id}", title, 5, diff, f"Scrivi <code>{firma(L, nome, ret, params)}</code> che {desc}.", nome, ret, params, corpo, casi_r(S(id), gen))
    for id, title, nome, params, desc, corpo, gen in [
        ("media3", "Media di tre", "media3", [("double", "a"), ("double", "b"), ("double", "c")], "restituisce la media dei tre numeri", "return (a + b + c) / 3;", lambda r: tuple(float(r.randint(0, 30)) for _ in range(3))),
        ("area-cerchio", "Area del cerchio", "area_cerchio", [("double", "r")], "restituisce l'area del cerchio di raggio r (pi = 3.14159265358979)", "return 3.14159265358979 * r * r;", lambda r: (float(r.randint(1, 20)),)),
        ("ipotenusa", "Ipotenusa", "ipotenusa", [("double", "a"), ("double", "b")], "restituisce l'ipotenusa del triangolo rettangolo con cateti a e b (usa <code>sqrt</code>)", "return sqrt(a * a + b * b);", lambda r: (float(r.randint(1, 30)), float(r.randint(1, 30)))),
        ("fahrenheit", "Celsius in Fahrenheit", "fahrenheit", [("double", "c")], "converte una temperatura da °C a °F", "return c * 9 / 5 + 32;", lambda r: (float(r.randint(-30, 45)),)),
        ("distanza", "Distanza fra due punti", "distanza", [("double", "x1"), ("double", "y1"), ("double", "x2"), ("double", "y2")], "restituisce la distanza fra (x1, y1) e (x2, y2)",
         "return sqrt((x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2));", lambda r: tuple(float(r.randint(-10, 10)) for _ in range(4))),
        ("sconto", "Prezzo scontato", "scontato", [("double", "p"), ("double", "s")], "restituisce il prezzo p scontato della percentuale s", "return p * (100 - s) / 100;", lambda r: (float(r.randint(5, 500)), float(r.choice([10, 20, 25, 50])))),
    ]:
        pre = "#include <math.h>\n\n" if L == "c" else "#include <cmath>\nusing namespace std;\n\n"
        F(R, L, f"dbl-{id}", title, 5, "facile", f"Scrivi <code>{firma(L, nome, 'double', params)}</code> che {desc}. Il test la stampa con due decimali.", nome, "double", params, corpo, casi_r(S(id), gen), prefisso=pre if "sqrt" in corpo else "")

    # ---------------------------------------------------------------- 4: quanti numeri in un intervallo hanno una proprietà
    for pid, pc, pd in PRED:
        c = pc.replace("x", "i")
        F(R, L, f"int-conta-{pid}", f"Quanti {pd} fra a e b", 4, "facile", f"Scrivi <code>{firma(L, 'conta', 'int', [('int', 'a'), ('int', 'b')])}</code> che restituisce quanti numeri fra a e b (estremi inclusi) sono {pd}; 0 se a &gt; b.",
          "conta", "int", [("int", "a"), ("int", "b")], f"int n = 0;\nfor (int i = a; i <= b; i++) {{\n    if ({c}) {{\n        n++;\n    }}\n}}\nreturn n;",
          casi_r(S("ic" + pid), lambda r, i: (lambda a: (a, a + [r.randint(0, 40), r.randint(0, 3), -r.randint(1, 5)][i % 3]))(r.randint(-8, 12))))
        F(R, L, f"int-somma-{pid}", f"Somma dei {pd} fra a e b", 4, "facile", f"Scrivi <code>{firma(L, 'somma', 'int', [('int', 'a'), ('int', 'b')])}</code> che restituisce la somma dei numeri fra a e b (estremi inclusi) che sono {pd}.",
          "somma", "int", [("int", "a"), ("int", "b")], f"int s = 0;\nfor (int i = a; i <= b; i++) {{\n    if ({c}) {{\n        s += i;\n    }}\n}}\nreturn s;",
          casi_r(S("is" + pid), lambda r, i: (lambda a: (a, a + [r.randint(5, 40), r.randint(0, 3), r.randint(10, 20)][i % 3]))(r.randint(-20, 30))))

    # ---------------------------------------------------------------- 6: array (in C con la lunghezza, in C++ un vector)
    def arr_gen(pid=None, lo=-20, hi=50, nmin=1, nmax=8):
        """Con una proprietà: i casi si alternano fra "ce n'è almeno uno", "nessuno" e "a caso"."""
        def g(r, i):
            xs = [r.randint(lo, hi) for _ in range(r.randint(nmin, nmax))]
            if pid:
                si = [x for x in range(lo, hi + 1) if PYPRED[pid](x)]
                no = [x for x in range(lo, hi + 1) if not PYPRED[pid](x)]
                if i % 3 == 0:
                    xs[r.randrange(len(xs))] = r.choice(si)
                elif i % 3 == 1:
                    xs = [r.choice(no) for _ in xs]
            return (xs,)
        return g

    def ciclo(corpo_c):
        """Lo stesso corpo nei due linguaggi: in C++ n è la lunghezza del vector."""
        return {"c": corpo_c, "cpp": "int n = (int) a.size();\n" + corpo_c}
    desc_arr = "l'array <code>a</code> di <code>n</code> interi" if L == "c" else "il vector <code>a</code>"
    for pid, pc, pd in PRED:
        c = pc.replace("x", "a[i]")
        for op, title, ret, corpo, desc, diff in [
            ("conta", f"Quanti {pd}", "int", f"int c = 0;\nfor (int i = 0; i < n; i++) {{\n    if ({c}) {{\n        c++;\n    }}\n}}\nreturn c;", f"quanti elementi sono {pd}", "facile"),
            ("somma", f"Somma dei {pd}", "int", f"int s = 0;\nfor (int i = 0; i < n; i++) {{\n    if ({c}) {{\n        s += a[i];\n    }}\n}}\nreturn s;", f"la somma degli elementi {pd}", "facile"),
            ("primo", f"Il primo {pd}", "int", f"for (int i = 0; i < n; i++) {{\n    if ({c}) {{\n        return i;\n    }}\n}}\nreturn -1;", f"l'indice del primo elemento {pd}, oppure -1 se non ce ne sono", "facile"),
            ("ultimo", f"L'ultimo {pd}", "int", f"for (int i = n - 1; i >= 0; i--) {{\n    if ({c}) {{\n        return i;\n    }}\n}}\nreturn -1;", f"l'indice dell'ultimo elemento {pd}, oppure -1", "medio"),
            ("tutti", f"Tutti {pd}?", "bool", f"for (int i = 0; i < n; i++) {{\n    if (!({c})) {{\n        return false;\n    }}\n}}\nreturn true;", f"<code>true</code> se tutti gli elementi sono {pd}", "medio"),
            ("almeno", f"Almeno un {pd}?", "bool", f"for (int i = 0; i < n; i++) {{\n    if ({c}) {{\n        return true;\n    }}\n}}\nreturn false;", f"<code>true</code> se almeno un elemento è {pd}", "facile"),
        ]:
            nome = f"{op}_{pid}"
            g = arr_gen(pid)
            if op == "tutti":
                # metà dei casi con tutti gli elementi giusti, metà come gli altri
                g = (lambda pid: lambda r, i: ([r.choice([x for x in range(-20, 51) if PYPRED[pid](x)]) for _ in range(r.randint(1, 6))],) if i % 2 == 0 else arr_gen(pid)(r, i))(pid)
            F(R, L, f"arr-{op}-{pid}", title, 6, diff, f"Scrivi <code>{firma(L, nome, ret, [('arr', 'a')])}</code> che restituisce {desc} in {desc_arr}.", nome, ret, [("arr", "a")], ciclo(corpo), casi_r(S(op + pid), g))
    for id, title, nome, ret, extra, corpo, desc, gen, diff in [
        ("somma", "Somma", "somma", "int", [], "int s = 0;\nfor (int i = 0; i < n; i++) {\n    s += a[i];\n}\nreturn s;", "la somma degli elementi", arr_gen(), "facile"),
        ("media", "Media", "media", "double", [], "double s = 0;\nfor (int i = 0; i < n; i++) {\n    s += a[i];\n}\nreturn s / n;", "la media (almeno un elemento)", arr_gen(), "facile"),
        ("massimo", "Massimo", "massimo", "int", [], "int m = a[0];\nfor (int i = 1; i < n; i++) {\n    if (a[i] > m) {\n        m = a[i];\n    }\n}\nreturn m;", "il valore più grande (almeno un elemento)", arr_gen(), "facile"),
        ("minimo", "Minimo", "minimo", "int", [], "int m = a[0];\nfor (int i = 1; i < n; i++) {\n    if (a[i] < m) {\n        m = a[i];\n    }\n}\nreturn m;", "il valore più piccolo (almeno un elemento)", arr_gen(), "facile"),
        ("pos-max", "Posizione del massimo", "pos_max", "int", [], "int p = 0;\nfor (int i = 1; i < n; i++) {\n    if (a[i] > a[p]) {\n        p = i;\n    }\n}\nreturn p;", "l'indice della prima comparsa del massimo", arr_gen(None, 0, 9), "facile"),
        ("ordinato", "È ordinato?", "ordinato", "bool", [], "for (int i = 1; i < n; i++) {\n    if (a[i] < a[i - 1]) {\n        return false;\n    }\n}\nreturn true;", "<code>true</code> se gli elementi sono in ordine crescente (non decrescente)",
         lambda r: (sorted(r.randint(0, 20) for _ in range(r.randint(1, 7))) if r.random() < 0.5 else [r.randint(0, 20) for _ in range(r.randint(2, 7))],), "facile"),
        ("prodotto", "Prodotto", "prodotto", "long", [], "long long p = 1;\nfor (int i = 0; i < n; i++) {\n    p *= a[i];\n}\nreturn p;", "il prodotto degli elementi", arr_gen(None, -5, 9), "facile"),
        ("distinti", "Quanti diversi", "distinti", "int", [], "int c = 0;\nfor (int i = 0; i < n; i++) {\n    int nuovo = 1;\n    for (int j = 0; j < i; j++) {\n        if (a[j] == a[i]) {\n            nuovo = 0;\n        }\n    }\n    c += nuovo;\n}\nreturn c;",
         "quanti valori diversi contiene", arr_gen(None, 0, 6, 1, 10), "medio"),
        ("pari-indici", "Somma agli indici pari", "somma_indici_pari", "int", [], "int s = 0;\nfor (int i = 0; i < n; i += 2) {\n    s += a[i];\n}\nreturn s;", "la somma degli elementi in posizione pari (0, 2, 4…)", arr_gen(), "facile"),
        ("conta-x", "Quante volte x", "conta", "int", [("int", "x")], "int c = 0;\nfor (int i = 0; i < n; i++) {\n    if (a[i] == x) {\n        c++;\n    }\n}\nreturn c;", "quante volte compare x",
         lambda r: (lambda xs: (xs, r.choice(xs + [99])))([r.randint(0, 6) for _ in range(r.randint(1, 9))]), "facile"),
        ("cerca", "Ricerca lineare", "cerca", "int", [("int", "x")], "for (int i = 0; i < n; i++) {\n    if (a[i] == x) {\n        return i;\n    }\n}\nreturn -1;", "l'indice della prima comparsa di x, oppure -1",
         lambda r: (lambda xs: (xs, r.choice(xs + [99])))([r.randint(0, 30) for _ in range(r.randint(1, 9))]), "facile"),
        ("maggiori", "Quanti maggiori di x", "maggiori", "int", [("int", "x")], "int c = 0;\nfor (int i = 0; i < n; i++) {\n    if (a[i] > x) {\n        c++;\n    }\n}\nreturn c;", "quanti elementi sono maggiori di x",
         lambda r: ([r.randint(-10, 30) for _ in range(r.randint(1, 9))], r.randint(-5, 25)), "facile"),
    ]:
        params = [("arr", "a")] + extra
        F(R, L, f"arr-{id}", title, 6, diff, f"Scrivi <code>{firma(L, nome, ret, params)}</code> che restituisce {desc} in {desc_arr}.", nome, ret, params, ciclo(corpo), casi_r(S("a" + id), gen))
    for id, title, nome, corpo, desc, gen, diff in [
        ("inverti", "Inverti sul posto", "inverti", "for (int i = 0; i < n / 2; i++) {\n    int t = a[i];\n    a[i] = a[n - 1 - i];\n    a[n - 1 - i] = t;\n}", "rovescia l'array sul posto (il primo diventa l'ultimo)", arr_gen(), "medio"),
        ("azzera", "Azzera i negativi", "azzera_negativi", "for (int i = 0; i < n; i++) {\n    if (a[i] < 0) {\n        a[i] = 0;\n    }\n}", "sostituisce con 0 ogni elemento negativo", arr_gen(), "facile"),
        ("raddoppia", "Raddoppia", "raddoppia", "for (int i = 0; i < n; i++) {\n    a[i] *= 2;\n}", "raddoppia ogni elemento", arr_gen(), "facile"),
        ("ordina", "Ordina (bubble sort)", "ordina", "for (int i = 0; i < n - 1; i++) {\n    for (int j = 0; j < n - 1 - i; j++) {\n        if (a[j] > a[j + 1]) {\n            int t = a[j];\n            a[j] = a[j + 1];\n            a[j + 1] = t;\n        }\n    }\n}",
         "ordina l'array in modo crescente con il bubble sort", arr_gen(), "medio"),
        ("ruota", "Ruota a destra", "ruota", "if (n == 0) {\n    return;\n}\nint ultimo = a[n - 1];\nfor (int i = n - 1; i > 0; i--) {\n    a[i] = a[i - 1];\n}\na[0] = ultimo;", "sposta ogni elemento di una posizione a destra (l'ultimo diventa il primo)", arr_gen(), "medio"),
        ("prefissi", "Somme progressive", "progressive", "for (int i = 1; i < n; i++) {\n    a[i] += a[i - 1];\n}", "sostituisce ogni elemento con la somma di tutti quelli fino a lui compreso", arr_gen(None, -10, 20), "medio"),
    ]:
        F(R, L, f"arrv-{id}", title, 6, diff, f"Scrivi <code>{firma(L, nome, 'arr', [('arr', 'a')])}</code> che {desc} ({desc_arr}). Il test stampa l'array dopo la chiamata.", nome, "arr", [("arr", "a")],
          {"c": corpo, "cpp": "int n = (int) a.size();\n" + corpo}, casi_r(S("v" + id), gen))

    # ---------------------------------------------------------------- 7: stringhe
    from .programmi_c2 import CLASSI
    loop_c = "for (int i = 0; s[i] != '\\0'; i++) {\n    char c = s[i];\n"
    loop_cpp = "for (int i = 0; i < (int) s.length(); i++) {\n    char c = s[i];\n"
    pre = "#include <ctype.h>\n#include <string.h>\n\n" if L == "c" else "#include <cctype>\n#include <string>\nusing namespace std;\n\n"
    for cid, desc, cond_c, cond_cpp in CLASSI:
        cond = cond_c if L == "c" else cond_cpp
        loop = loop_c if L == "c" else loop_cpp
        for op, title, ret, dentro, fine, d, diff in [
            ("conta", f"Quante {cid}", "int", "    if ({c}) {{\n        n++;\n    }}\n", "return n;", "quante sono", "facile"),
            ("primo", f"La prima delle {cid}", "int", "    if ({c}) {{\n        return i;\n    }}\n", "return -1;", "l'indice della prima, oppure -1 se non ce ne sono: tra", "facile"),
            ("ha", f"Ci sono {cid}?", "bool", "    if ({c}) {{\n        return true;\n    }}\n", "return false;", "<code>true</code> se c'è almeno uno fra", "facile"),
        ]:
            corpo = ("int n = 0;\n" if op == "conta" else "") + loop + dentro.format(c=cond) + "}\n" + fine
            if op != "primo" and L == "c":
                corpo = corpo.replace("for (int i = 0; s[i] != '\\0'; i++) {\n    char c = s[i];", "for (int i = 0; s[i] != '\\0'; i++) {\n    char c = s[i];")
            nome = f"{op}_{cid}"
            F(R, L, f"str-{op}-{cid}", title, 7, diff, f"Scrivi <code>{firma(L, nome, ret, [('str', 's')])}</code> che restituisce {d} {desc} della stringa s.", nome, ret, [("str", "s")], corpo,
              casi_r(S(op + cid), stringa), prefisso=pre)
    tras = [
        ("maiuscolo", "In maiuscolo", "la stringa tutta in maiuscolo", "(char) toupper(c)"),
        ("minuscolo", "In minuscolo", "la stringa tutta in minuscolo", "(char) tolower(c)"),
        ("cesare3", "Cesare +3", "la stringa con ogni lettera spostata di 3 posizioni (z → c), maiuscole e minuscole mantenute",
         "islower(c) ? (char) ((c - 'a' + 3) % 26 + 'a') : isupper(c) ? (char) ((c - 'A' + 3) % 26 + 'A') : c"),
        ("inverti-maiuscole", "Scambia maiuscole e minuscole", "la stringa con le maiuscole diventate minuscole e viceversa", "islower(c) ? (char) toupper(c) : (char) tolower(c)"),
    ]
    for id, title, desc, expr in tras:
        if L == "c":
            corpo = f"int i = 0;\nfor (; s[i] != '\\0'; i++) {{\n    char c = s[i];\n    out[i] = {expr};\n}}\nout[i] = '\\0';"
        else:
            corpo = f"string r = s;\nfor (char &c : r) {{\n    c = {expr};\n}}\nreturn r;"
        F(R, L, f"strt-{id}", title, 7, "facile", f"Scrivi <code>{firma(L, id.replace('-', '_'), 'str', [('str', 's')])}</code> che {'scrive in out' if L == 'c' else 'restituisce'} {desc}.",
          id.replace("-", "_"), "str", [("str", "s")], corpo, casi_r(S("t" + id), lambda r: (r.choice(PAROLE),)), prefisso=pre)
    for id, title, desc, c_corpo, cpp_corpo in [
        ("al-contrario", "Al contrario", "la stringa al contrario", "int n = (int) strlen(s);\nfor (int i = 0; i < n; i++) {\n    out[i] = s[n - 1 - i];\n}\nout[n] = '\\0';", "return string(s.rbegin(), s.rend());"),
        ("senza-spazi", "Senza spazi", "la stringa senza spazi", "int j = 0;\nfor (int i = 0; s[i] != '\\0'; i++) {\n    if (s[i] != ' ') {\n        out[j++] = s[i];\n    }\n}\nout[j] = '\\0';",
         "string r;\nfor (char c : s) {\n    if (c != ' ') {\n        r += c;\n    }\n}\nreturn r;"),
        ("raddoppia", "Lettere doppie", "la stringa con ogni carattere ripetuto due volte (<code>ab</code> → <code>aabb</code>)", "int j = 0;\nfor (int i = 0; s[i] != '\\0'; i++) {\n    out[j++] = s[i];\n    out[j++] = s[i];\n}\nout[j] = '\\0';",
         "string r;\nfor (char c : s) {\n    r += c;\n    r += c;\n}\nreturn r;"),
        ("solo-lettere", "Solo lettere", "solo le lettere della stringa", "int j = 0;\nfor (int i = 0; s[i] != '\\0'; i++) {\n    if (isalpha(s[i])) {\n        out[j++] = s[i];\n    }\n}\nout[j] = '\\0';",
         "string r;\nfor (char c : s) {\n    if (isalpha(c)) {\n        r += c;\n    }\n}\nreturn r;"),
    ]:
        F(R, L, f"strt-{id}", title, 7, "facile" if id != "al-contrario" else "medio", f"Scrivi <code>{firma(L, id.replace('-', '_'), 'str', [('str', 's')])}</code> che {'scrive in out' if L == 'c' else 'restituisce'} {desc}.",
          id.replace("-", "_"), "str", [("str", "s")], {"c": c_corpo, "cpp": cpp_corpo}, casi_r(S("t" + id), lambda r: (r.choice(PAROLE),)), prefisso=pre)
    F(R, L, "str-palindroma", "Palindroma", 7, "medio", f"Scrivi <code>{firma(L, 'palindroma', 'bool', [('str', 's')])}</code> che restituisce <code>true</code> se s si legge uguale al contrario senza badare a maiuscole e minuscole.",
      "palindroma", "bool", [("str", "s")], {"c": "int n = (int) strlen(s);\nfor (int i = 0; i < n / 2; i++) {\n    if (tolower(s[i]) != tolower(s[n - 1 - i])) {\n        return false;\n    }\n}\nreturn true;",
                                            "cpp": "int n = (int) s.length();\nfor (int i = 0; i < n / 2; i++) {\n    if (tolower(s[i]) != tolower(s[n - 1 - i])) {\n        return false;\n    }\n}\nreturn true;"},
      casi_r(S("pal"), lambda r: (r.choice(PAROLE),)), prefisso=pre)
    F(R, L, "str-conta-char", "Quante volte un carattere", 7, "facile", f"Scrivi <code>{firma(L, 'conta_char', 'int', [('str', 's'), ('char', 'x')])}</code> che restituisce quante volte il carattere x compare in s.",
      "conta_char", "int", [("str", "s"), ("char", "x")], {"c": "int n = 0;\nfor (int i = 0; s[i] != '\\0'; i++) {\n    if (s[i] == x) {\n        n++;\n    }\n}\nreturn n;",
                                                            "cpp": "int n = 0;\nfor (char c : s) {\n    if (c == x) {\n        n++;\n    }\n}\nreturn n;"},
      casi_r(S("cc"), lambda r: (r.choice(PAROLE), r.choice("aoerlx"))), prefisso=pre)

    # ---------------------------------------------------------------- 11: ricorsione
    for id, title, nome, ret, params, desc, corpo, gen in [
        ("fatt", "Fattoriale ricorsivo", "fattoriale", "long", [("int", "n")], "restituisce n! in modo <b>ricorsivo</b>", "if (n <= 1) {\n    return 1;\n}\nreturn n * fattoriale(n - 1);", lambda r: (r.randint(0, 20),)),
        ("fib", "Fibonacci ricorsivo", "fib", "int", [("int", "n")], "restituisce fib(n) in modo <b>ricorsivo</b> (fib(0) = 0, fib(1) = 1)", "if (n < 2) {\n    return n;\n}\nreturn fib(n - 1) + fib(n - 2);", lambda r: (r.randint(0, 24),)),
        ("cifre", "Somma delle cifre ricorsiva", "somma_cifre", "int", [("int", "n")], "restituisce la somma delle cifre di n (≥ 0) in modo <b>ricorsivo</b>", "if (n < 10) {\n    return n;\n}\nreturn n % 10 + somma_cifre(n / 10);", lambda r: (r.randint(0, 999999),)),
        ("pot", "Potenza ricorsiva", "potenza", "long", [("int", "b"), ("int", "e")], "restituisce b<sup>e</sup> (e ≥ 0) in modo <b>ricorsivo</b>", "if (e == 0) {\n    return 1;\n}\nreturn b * potenza(b, e - 1);", lambda r: (r.randint(-5, 9), r.randint(0, 12))),
        ("mcd", "MCD ricorsivo", "mcd", "int", [("int", "a"), ("int", "b")], "restituisce il massimo comun divisore in modo <b>ricorsivo</b> (mcd(a, 0) = a)", "if (b == 0) {\n    return a;\n}\nreturn mcd(b, a % b);", lambda r: (r.randint(1, 300), r.randint(1, 300))),
        ("conta", "Conta le cifre ricorsivamente", "conta_cifre", "int", [("int", "n")], "restituisce quante cifre ha n (≥ 0) in modo <b>ricorsivo</b>", "if (n < 10) {\n    return 1;\n}\nreturn 1 + conta_cifre(n / 10);", lambda r: (r.randint(0, 10 ** r.randint(1, 8) - 1),)),
        ("somma-n", "Somma fino a n ricorsiva", "somma_fino", "int", [("int", "n")], "restituisce 1 + 2 + … + n (0 se n è 0) in modo <b>ricorsivo</b>", "if (n == 0) {\n    return 0;\n}\nreturn n + somma_fino(n - 1);", lambda r: (r.randint(0, 300),)),
    ]:
        F(R, L, f"ric-{id}", title, 11, "facile" if id in ("fatt", "somma-n") else "medio", f"Scrivi <code>{firma(L, nome, ret, params)}</code> che {desc}: niente cicli.", nome, ret, params, corpo, casi_r(S("r" + id), gen))
    if L == "c":
        F(R, L, "ric-somma-arr", "Somma di un array ricorsiva", 11, "medio", "Scrivi <code>int somma(int a[], int n)</code> che restituisce la somma dei primi n elementi in modo <b>ricorsivo</b>: la somma di n elementi è a[n-1] più la somma dei primi n-1.",
          "somma", "int", [("arr", "a")], "if (n == 0) {\n    return 0;\n}\nreturn a[n - 1] + somma(a, n - 1);", casi_r(S("rsa"), arr_gen()))
    else:
        # overloading (lezione del video): due funzioni con lo stesso nome; il main di prova le dichiara entrambe
        F(R, L, "overload-area", "Overloading: area", 5, "medio", "Scrivi <b>due</b> funzioni con lo stesso nome (overloading, come nel video): <code>double area(double r)</code> per il cerchio (pi = 3.14159265358979) e <code>double area(double b, double h)</code> per il rettangolo. Il test chiama quella con un solo argomento.",
          "area", "double", [("double", "r")], "return 3.14159265358979 * r * r;", casi_r(S("ov"), lambda r: (float(r.randint(1, 20)),)))
        c = R.tutti[-1]
        c["ref"] += "\ndouble area(double b, double h) {\n    return b * h;\n}\n"
        c["sig"] = "double area(double r) e double area(double b, double h)"

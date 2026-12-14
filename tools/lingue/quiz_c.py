# PYTHONLE — quiz a risposta multipla per C e C++: domande parametriche (espressioni, cicli, indici) con la
# risposta calcolata qui con le regole del C (divisione che tronca verso zero), più una banca di domande di concetto
# ricavate dal video di Bro Code, da CS50 e dal corso C++ di freeCodeCamp.
from .core import rng


def cdiv(a, b):
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def cmod(a, b):
    return a - b * cdiv(a, b)


def _opts(r, giusta, extra):
    out = [giusta] + [x for x in extra if x != giusta]
    while len(out) < 4:
        x = giusta + r.choice([-3, -2, -1, 1, 2, 3, 5])
        if x not in out:
            out.append(x)
    return out[:4]


BANCA_COMUNE = [
    (2, "facile", "Che cosa vale <code>7 / 2</code> se 7 e 2 sono <code>int</code>?", ["3", "3.5", "4", "Errore di compilazione"], "3", "Fra interi la divisione tronca la parte decimale."),
    (2, "facile", "Quale tipo usi per un numero con la virgola?", ["double", "int", "char", "bool"], "double", "<code>double</code> (o <code>float</code>, meno preciso) per i numeri con la virgola."),
    (2, "medio", "Che cosa succede se sommi 1 a un <code>int</code> che vale già il massimo possibile?", ["Overflow: il valore \"gira\" (comportamento non definito)", "Diventa automaticamente un long", "Il programma si ferma con un errore chiaro", "Resta uguale"],
     "Overflow: il valore \"gira\" (comportamento non definito)", "È l'integer overflow di CS50: gli interi hanno un numero fisso di bit e il C non controlla."),
    (2, "medio", "Perché <code>0.1 + 0.2 == 0.3</code> può essere falso?", ["I numeri con la virgola sono rappresentati in binario in modo approssimato", "Perché == non funziona con i double", "Perché 0.3 è un int", "È sempre vero"],
     "I numeri con la virgola sono rappresentati in binario in modo approssimato", "La <i>floating-point imprecision</i> di CS50: per confrontare due double si guarda se la differenza è piccolissima."),
    (3, "facile", "Che cosa stampa un <code>if (x = 5)</code> se x valeva 0?", ["Entra sempre nell'if, perché assegna 5 a x", "Non entra mai", "Errore di compilazione", "Entra solo se x era 5"],
     "Entra sempre nell'if, perché assegna 5 a x", "<code>=</code> assegna (e l'espressione vale 5, cioè vero); per confrontare serve <code>==</code>."),
    (3, "facile", "Che cosa fa <code>break</code> dentro uno <code>switch</code>?", ["Esce dallo switch", "Ricomincia lo switch", "Passa al case successivo", "Termina il programma"], "Esce dallo switch", "Senza break si prosegue nel case successivo."),
    (3, "facile", "Quale operatore significa \"e\" logico?", ["&&", "&", "||", "and="], "&&", "<code>&amp;&amp;</code> è l'and logico; <code>&amp;</code> da solo lavora sui bit."),
    (4, "facile", "Quale ciclo esegue il corpo almeno una volta?", ["do … while", "while", "for", "Nessuno"], "do … while", "Nel do … while la condizione si controlla alla fine."),
    (4, "facile", "Che cosa fa <code>continue</code>?", ["Salta al giro successivo del ciclo", "Esce dal ciclo", "Ripete lo stesso giro", "Termina la funzione"], "Salta al giro successivo del ciclo", "Il resto del corpo viene saltato."),
    (4, "medio", "Perché si chiama <code>srand(time(NULL))</code> una volta all'inizio?", ["Per far partire rand() da un seme diverso a ogni esecuzione", "Per rendere rand() più veloce", "Per limitare i numeri da 0 a 1", "Non serve a niente"],
     "Per far partire rand() da un seme diverso a ogni esecuzione", "Senza seme diverso, rand() dà sempre la stessa sequenza."),
    (5, "facile", "Che cosa restituisce una funzione <code>void</code>?", ["Niente", "0", "Il valore dell'ultima istruzione", "true"], "Niente", "<code>void</code> significa nessun valore di ritorno."),
    (5, "medio", "A che cosa serve il prototipo di una funzione?", ["A dichiararla prima di usarla, se è definita più in basso", "A renderla più veloce", "A farla diventare ricorsiva", "A esportarla in un altro programma"],
     "A dichiararla prima di usarla, se è definita più in basso", "Il compilatore legge dall'alto: deve conoscere la funzione prima della chiamata."),
    (5, "medio", "Una funzione modifica il suo parametro <code>int x</code>. Che cosa succede alla variabile passata?", ["Non cambia: x è una copia", "Cambia anche lei", "Diventa 0", "Errore di compilazione"], "Non cambia: x è una copia", "I parametri passano per valore."),
    (6, "facile", "In un array di 10 elementi, qual è l'indice dell'ultimo?", ["9", "10", "11", "-1"], "9", "Gli indici vanno da 0 a n−1."),
    (6, "medio", "Che cosa succede leggendo <code>a[10]</code> in un array di 10 elementi?", ["Comportamento non definito: si legge memoria fuori dall'array", "Errore di compilazione", "Restituisce 0", "Restituisce l'ultimo elemento"],
     "Comportamento non definito: si legge memoria fuori dall'array", "Il C non controlla i limiti degli array: può uscire un valore a caso o un segmentation fault."),
    (11, "facile", "Che cosa serve sempre a una funzione ricorsiva?", ["Un caso base", "Un ciclo for", "Una variabile globale", "Un puntatore"], "Un caso base", "Senza caso base le chiamate non finiscono mai."),
    (12, "medio", "Su quale tipo di array funziona la ricerca binaria?", ["Su un array ordinato", "Su qualsiasi array", "Solo su array di stringhe", "Solo su array di 2 elementi"], "Su un array ordinato", "Dimezza lo spazio di ricerca confrontando con l'elemento centrale."),
    (12, "medio", "Quanti confronti fa al massimo la ricerca binaria su 1000 elementi?", ["Circa 10", "Circa 500", "1000", "Circa 100"], "Circa 10", "Ogni confronto dimezza: log₂(1000) ≈ 10."),
    (12, "medio", "Che complessità ha il bubble sort nel caso peggiore?", ["O(n²)", "O(n)", "O(log n)", "O(n log n)"], "O(n²)", "Due cicli annidati su n elementi."),
    (12, "difficile", "Che complessità ha il merge sort?", ["O(n log n)", "O(n²)", "O(n)", "O(log n)"], "O(n log n)", "Divide a metà (log n livelli) e a ogni livello fonde n elementi."),
]

BANCA_C = [
    (2, "facile", "Quale specificatore stampa un intero con <code>printf</code>?", ["%d", "%f", "%s", "%c"], "%d", "%d per gli int, %f per i double, %s per le stringhe, %c per i caratteri."),
    (2, "facile", "Che cosa stampa <code>printf(\"%.2f\", 3.14159)</code>?", ["3.14", "3.1", "3.141", "3"], "3.14", "<code>.2</code> indica due decimali."),
    (2, "medio", "Perché in <code>scanf(\"%d\", &amp;n)</code> serve la <code>&amp;</code>?", ["scanf ha bisogno dell'indirizzo di n per scriverci", "Per stampare n", "È facoltativa", "Per convertire n in stringa"], "scanf ha bisogno dell'indirizzo di n per scriverci", "Senza & passeresti il valore (una copia), non la variabile."),
    (2, "facile", "Quale libreria serve per <code>printf</code>?", ["stdio.h", "math.h", "string.h", "stdlib.h"], "stdio.h", "stdio = standard input/output."),
    (2, "facile", "Quale libreria serve per <code>sqrt</code> e <code>pow</code>?", ["math.h", "stdio.h", "ctype.h", "time.h"], "math.h", "E su Linux si aggiunge -lm quando si compila."),
    (2, "facile", "Che cosa indica <code>return 0;</code> alla fine di main?", ["Che il programma è terminato senza errori", "Che stampa 0", "Che ricomincia", "Niente"], "Che il programma è terminato senza errori", "È l'exit status (CS50 lezione 2)."),
    (3, "facile", "In C, quale valore è considerato falso?", ["0", "1", "-1", "Qualsiasi numero negativo"], "0", "Ogni valore diverso da 0 è vero."),
    (3, "facile", "Quale libreria serve per usare <code>bool</code>, <code>true</code> e <code>false</code> in C?", ["stdbool.h", "stdio.h", "bool.h", "Nessuna"], "stdbool.h", "Prima del C23 bool non era una parola chiave."),
    (6, "medio", "Come si ottiene il numero di elementi di <code>int a[8]</code> dove è dichiarato?", ["sizeof a / sizeof a[0]", "length(a)", "a.size()", "strlen(a)"], "sizeof a / sizeof a[0]", "sizeof dà i byte: diviso i byte di un elemento dà il numero di elementi."),
    (6, "medio", "Quando passi un array a una funzione, che cosa riceve la funzione?", ["L'indirizzo del primo elemento", "Una copia dell'array", "La lunghezza dell'array", "Il primo elemento"], "L'indirizzo del primo elemento", "Per questo la funzione può modificarlo e la lunghezza va passata a parte."),
    (7, "facile", "Con quale carattere finisce ogni stringa in C?", ["'\\0'", "'\\n'", "' '", "'.'"], "'\\0'", "Il terminatore nullo: \"ciao\" occupa 5 byte."),
    (7, "medio", "Come si confrontano due stringhe in C?", ["strcmp(a, b) == 0", "a == b", "a.equals(b)", "strlen(a) == strlen(b)"], "strcmp(a, b) == 0", "<code>==</code> confronterebbe gli indirizzi, non il contenuto."),
    (7, "facile", "Quale funzione dà la lunghezza di una stringa?", ["strlen", "sizeof", "length", "strcount"], "strlen", "Conta i caratteri prima di '\\0'."),
    (7, "medio", "Perché per leggere una riga con spazi si usa <code>fgets</code> invece di <code>scanf(\"%s\")</code>?", ["scanf con %s si ferma al primo spazio", "fgets è più veloce", "scanf non legge le stringhe", "Non c'è differenza"], "scanf con %s si ferma al primo spazio", "fgets legge fino al ritorno a capo (che resta nella stringa)."),
    (7, "facile", "Che cosa restituisce <code>toupper('a')</code>?", ["'A'", "'a'", "1", "\"A\""], "'A'", "È in ctype.h, con tolower, isdigit, isalpha…"),
    (8, "facile", "Che cosa contiene un puntatore?", ["Un indirizzo di memoria", "Un valore intero qualsiasi", "Una stringa", "Una funzione"], "Un indirizzo di memoria", "<code>int *p = &amp;x;</code>: p contiene l'indirizzo di x."),
    (8, "facile", "Se <code>p = &amp;x</code>, che cosa è <code>*p</code>?", ["Il valore di x", "L'indirizzo di x", "L'indirizzo di p", "Un errore"], "Il valore di x", "* dereferenzia: va all'indirizzo e prende il valore."),
    (8, "medio", "Che cosa restituisce <code>malloc</code> se non c'è memoria?", ["NULL", "0 byte allocati ma validi", "Termina il programma", "Un puntatore a caso"], "NULL", "Per questo si controlla sempre il risultato."),
    (8, "medio", "Che cosa serve dopo ogni <code>malloc</code>, quando la memoria non serve più?", ["free", "delete", "close", "Niente"], "free", "Altrimenti c'è un memory leak (valgrind lo trova, CS50 lezione 4)."),
    (8, "medio", "Che differenza c'è fra <code>malloc</code> e <code>calloc</code>?", ["calloc azzera la memoria", "malloc azzera la memoria", "calloc è per le stringhe", "Nessuna"], "calloc azzera la memoria", "calloc(n, dim) mette tutti i byte a 0."),
    (8, "difficile", "Che cosa vale <code>a[2]</code> se scritto come aritmetica dei puntatori?", ["*(a + 2)", "*a + 2", "&amp;a + 2", "a + *2"], "*(a + 2)", "a è l'indirizzo del primo elemento: a + 2 è quello del terzo."),
    (9, "facile", "Come si accede al campo <code>voto</code> della struct <code>s</code>?", ["s.voto", "s->voto", "s[voto]", "voto(s)"], "s.voto", "Con un puntatore alla struct si usa <code>p-&gt;voto</code>."),
    (9, "medio", "Se <code>p</code> è un puntatore a una struct, come si accede a un campo?", ["p->campo", "p.campo", "*p.campo", "p[campo]"], "p->campo", "<code>p-&gt;campo</code> è lo stesso di <code>(*p).campo</code>."),
    (9, "facile", "A che cosa serve <code>typedef</code>?", ["A dare un nome nuovo a un tipo", "A definire una funzione", "A creare una variabile globale", "A includere una libreria"], "A dare un nome nuovo a un tipo", "Per esempio <code>typedef struct { … } Punto;</code>."),
    (10, "facile", "Che cosa restituisce <code>fopen</code> se il file non esiste (in lettura)?", ["NULL", "0", "Un file vuoto", "Termina il programma"], "NULL", "Va controllato prima di leggere."),
    (10, "facile", "Quale modalità di <code>fopen</code> crea il file (o lo svuota) per scriverci?", ["\"w\"", "\"r\"", "\"a\"", "\"x\""], "\"w\"", "\"a\" invece aggiunge in fondo senza cancellare."),
    (10, "medio", "Che cosa restituisce <code>fgets</code> alla fine del file?", ["NULL", "Una stringa vuota", "EOF", "-1"], "NULL", "Per questo il ciclo è <code>while (fgets(…) != NULL)</code>."),
]

BANCA_CPP = [
    (2, "facile", "Quale istruzione stampa \"Ciao\" e va a capo?", ["cout << \"Ciao\" << endl;", "print(\"Ciao\");", "cin >> \"Ciao\";", "printf << \"Ciao\";"], "cout << \"Ciao\" << endl;", "<code>endl</code> (o <code>'\\n'</code>) va a capo."),
    (2, "facile", "Con quale operatore si legge da <code>cin</code>?", [">>", "<<", "->", "::"], ">>", "<code>cin &gt;&gt; x;</code> legge, <code>cout &lt;&lt; x;</code> scrive."),
    (2, "facile", "A che cosa serve <code>using namespace std;</code>?", ["A scrivere cout invece di std::cout", "A includere iostream", "A velocizzare il programma", "A dichiarare main"], "A scrivere cout invece di std::cout", "I nomi della libreria standard stanno nel namespace std."),
    (2, "medio", "Che cosa fa <code>const int N = 10;</code>?", ["Dichiara una costante che non si può modificare", "Dichiara una variabile globale", "Crea un array di 10", "Niente"], "Dichiara una costante che non si può modificare", "Assegnarle un nuovo valore è un errore di compilazione."),
    (2, "medio", "Come si stampano i double con due decimali?", ["cout << fixed << setprecision(2) << x;", "cout << x.2;", "cout << round(x, 2);", "cout << %.2f << x;"], "cout << fixed << setprecision(2) << x;", "setprecision è in &lt;iomanip&gt;."),
    (2, "medio", "Come si converte un intero in double in C++ moderno?", ["static_cast<double>(n)", "double(n) non esiste", "n.toDouble()", "(n)double"], "static_cast<double>(n)", "Si può anche scrivere (double) n come in C."),
    (3, "facile", "Che cosa stampa <code>cout &lt;&lt; (3 &gt; 2);</code>?", ["1", "true", "3", "Errore"], "1", "I bool si stampano come 1 e 0, a meno di usare boolalpha."),
    (5, "medio", "Che cos'è l'overloading delle funzioni?", ["Più funzioni con lo stesso nome e parametri diversi", "Una funzione che chiama sé stessa", "Una funzione troppo lunga", "Una funzione con valori predefiniti"], "Più funzioni con lo stesso nome e parametri diversi", "Il compilatore sceglie quella giusta dagli argomenti."),
    (5, "medio", "Che cosa fa la <code>&amp;</code> in <code>void f(int &amp;x)</code>?", ["Passa x per riferimento: f può modificarla", "Prende l'indirizzo di x", "Rende x costante", "È un errore"], "Passa x per riferimento: f può modificarla", "Nella dichiarazione di un parametro, & significa riferimento."),
    (5, "medio", "Perché si scrive <code>const string &amp;s</code> come parametro?", ["Per non copiare la stringa e non poterla modificare", "Per poterla modificare", "Perché string non si può copiare", "Per renderla globale"], "Per non copiare la stringa e non poterla modificare", "È il modo efficiente di passare oggetti grandi in sola lettura."),
    (6, "facile", "Come si aggiunge un elemento in fondo a un vector?", ["v.push_back(x)", "v.add(x)", "v.append(x)", "v[v.size()] = x"], "v.push_back(x)", "La dimensione cresce di 1."),
    (6, "facile", "Come si ottiene il numero di elementi di un vector?", ["v.size()", "sizeof(v)", "len(v)", "v.length"], "v.size()", "Restituisce un intero senza segno (size_t)."),
    (6, "medio", "Che cosa fa <code>sort(v.begin(), v.end())</code>?", ["Ordina il vector in modo crescente", "Lo ordina al contrario", "Lo mescola", "Restituisce una copia ordinata"], "Ordina il vector in modo crescente", "Ordina sul posto; per il decrescente si aggiunge greater&lt;int&gt;()."),
    (6, "facile", "Che cosa fa il ciclo <code>for (int x : v)</code>?", ["Scorre tutti gli elementi di v", "Scorre gli indici di v", "Conta gli elementi", "Svuota v"], "Scorre tutti gli elementi di v", "È il for-each del video; con int &amp;x si possono modificare."),
    (7, "facile", "Come si confrontano due <code>string</code> in C++?", ["a == b", "strcmp(a, b)", "a.equals(b)", "a.compare(b) == true"], "a == b", "string ha gli operatori di confronto."),
    (7, "medio", "Che cosa restituisce <code>s.find(\"x\")</code> se non trova niente?", ["string::npos", "-1 come int", "0", "Una stringa vuota"], "string::npos", "Si controlla con <code>if (s.find(\"x\") != string::npos)</code>."),
    (7, "medio", "Che cosa restituisce <code>string(\"programma\").substr(3, 4)</code>?", ["\"gram\"", "\"gra\"", "\"ogra\"", "\"gramma\""], "\"gram\"", "4 caratteri a partire dalla posizione 3."),
    (7, "medio", "Perché dopo <code>cin &gt;&gt; n;</code> un <code>getline</code> può leggere una riga vuota?", ["Perché nel buffer è rimasto il ritorno a capo", "Perché getline non funziona dopo cin", "Perché n è un int", "Non succede mai"], "Perché nel buffer è rimasto il ritorno a capo", "Si risolve con <code>cin &gt;&gt; ws</code> o <code>cin.ignore()</code>."),
    (8, "facile", "Che valore ha un puntatore che non punta a niente in C++ moderno?", ["nullptr", "NULL è l'unico modo", "0x0 sempre", "void"], "nullptr", "nullptr è il puntatore nullo con il tipo giusto."),
    (8, "medio", "Con che cosa si libera la memoria presa con <code>new int[n]</code>?", ["delete[]", "delete", "free", "Niente"], "delete[]", "Per un singolo oggetto si usa delete senza parentesi."),
    (9, "facile", "Che cos'è un costruttore?", ["Il metodo con il nome della classe che inizializza l'oggetto", "Un metodo che distrugge l'oggetto", "Una variabile della classe", "Una funzione globale"], "Il metodo con il nome della classe che inizializza l'oggetto", "Si esegue automaticamente alla creazione."),
    (9, "facile", "A che cosa serve <code>private</code> in una classe?", ["A rendere gli attributi accessibili solo dai metodi della classe", "A renderli costanti", "A nasconderli al compilatore", "A cancellarli"], "A rendere gli attributi accessibili solo dai metodi della classe", "Dall'esterno si usano i getter e i setter."),
    (9, "medio", "Che differenza c'è fra <code>struct</code> e <code>class</code> in C++?", ["Nella struct i membri sono pubblici per default, nella class privati", "La struct non può avere metodi", "La class non può avere attributi", "Nessuna differenza di alcun tipo"], "Nella struct i membri sono pubblici per default, nella class privati", "Per il resto sono equivalenti."),
    (10, "medio", "Che cosa significa <code>class Cane : public Animale</code>?", ["Cane eredita da Animale", "Animale eredita da Cane", "Cane contiene un Animale", "Cane è un Animale privato"], "Cane eredita da Animale", "Cane ha attributi e metodi di Animale, e ne può aggiungere altri."),
    (10, "difficile", "A che cosa serve <code>virtual</code> su un metodo?", ["A permettere alle classi figlie di ridefinirlo e usarlo tramite la classe base", "A renderlo statico", "A renderlo privato", "A impedirne l'override"], "A permettere alle classi figlie di ridefinirlo e usarlo tramite la classe base", "È il polimorfismo: con override la figlia lo ridefinisce."),
    (10, "facile", "Con quale classe si legge un file in C++?", ["ifstream", "ofstream", "fstream_read", "FILE"], "ifstream", "ofstream scrive; si includono con &lt;fstream&gt;."),
    (11, "medio", "A che cosa serve un template di funzione?", ["A scrivere una funzione una volta per tipi diversi", "A velocizzarla", "A renderla ricorsiva", "A copiarla"], "A scrivere una funzione una volta per tipi diversi", "<code>template &lt;typename T&gt; T massimo(T a, T b)</code>."),
]


def tutti(R, L, varianti=14):
    lang = "C" if L == "c" else "C++"
    ch_banca = BANCA_COMUNE + (BANCA_C if L == "c" else BANCA_CPP)
    for i, (ch, diff, q, opts, ans, exp) in enumerate(ch_banca):
        R.Q(f"q{ch}-b{i}", "Domanda", ch, diff, q, opts, ans, exp)

    def P(id, ch, diff, gen, n=varianti):
        r = rng(L + "quiz" + id)
        fatti = 0
        for i in range(n * 4):
            q, snippet, opts, ans, exp = gen(r)
            prima = len(R.tutti)
            R.Q(f"q{ch}-{id}-{i}", "Quanto vale?", ch, diff, q, opts, ans, exp, snippet)
            fatti += len(R.tutti) > prima
            if fatti >= n:
                break

    def espr(r):
        a, b, c = r.randint(-20, 30), r.randint(1, 9), r.randint(1, 9)
        forma = r.randrange(6)
        if forma == 0:
            v, e = cdiv(a, b) * c, f"{a} / {b} * {c}"
        elif forma == 1:
            v, e = cmod(a, b) + c, f"{a} % {b} + {c}"
        elif forma == 2:
            v, e = a + b * c, f"{a} + {b} * {c}"
        elif forma == 3:
            v, e = cdiv(a, b * c), f"{a} / ({b} * {c})"
        elif forma == 4:
            v, e = cdiv(a + b, c), f"({a} + {b}) / {c}"
        else:
            v, e = a - b - c, f"{a} - {b} - {c}"
        errata = (a / b * c) if forma == 0 else ((a + b) * c if forma == 2 else v + 1)
        return (f"Quanto vale l'espressione <code>{e}</code> in {lang} (tutti int)?", None, _opts(r, v, [int(errata) if errata == int(errata) else v - 1, -v if v else 1]), v,
                f"Fra interi <code>/</code> tronca verso lo zero e <code>%</code> ha il segno del dividendo; <code>*</code>, <code>/</code>, <code>%</code> vengono prima di <code>+</code> e <code>-</code>. Il risultato è {v}.")
    P("espr", 2, "medio", espr, 110)

    def ciclo(r):
        a, b, p = r.randint(0, 10), r.randint(5, 30), r.randint(1, 4)
        op = r.choice(["<", "<="])
        n = len(range(a, b + (1 if op == "<=" else 0), p)) if a < b + (op == "<=") else 0
        return (f"Quante volte viene eseguito il corpo del ciclo <code>for (int i = {a}; i {op.replace('<', '&lt;')} {b}; i += {p})</code>?", None, _opts(r, n, [n + 1, n - 1 if n else 2]), n,
                f"i vale {a}, poi aumenta di {p} finché la condizione è vera: {n} giri.")
    P("ciclo", 4, "medio", ciclo, 80)

    def mentre(r):
        n0 = r.randint(10, 300)
        n, k = n0, 0
        while n > 1:
            n //= 2
            k += 1
        return (f"Quante volte viene eseguito il corpo di <code>while (n &gt; 1) {{ n /= 2; }}</code> se all'inizio <code>n = {n0}</code>?", None, _opts(r, k, [k + 1, n0 // 2]), k,
                f"Ogni giro dimezza n (divisione intera) finché arriva a 1: {k} giri, circa log₂ {n0}.")
    P("while", 4, "medio", mentre, 45)

    def incr(r):
        x = r.randint(0, 9)
        y = x
        y += 1
        tipo = r.randrange(3)
        if tipo == 0:
            return (f"Dopo <code>int x = {x}; int y = x++;</code> quanto vale y?", None, _opts(r, x, [x + 1]), x, "x++ restituisce il valore <b>prima</b> dell'incremento.")
        if tipo == 1:
            return (f"Dopo <code>int x = {x}; int y = ++x;</code> quanto vale y?", None, _opts(r, x + 1, [x]), x + 1, "++x incrementa e poi restituisce il nuovo valore.")
        return (f"Dopo <code>int x = {x}; x += 3; x *= 2;</code> quanto vale x?", None, _opts(r, (x + 3) * 2, [x * 2 + 3]), (x + 3) * 2, "Le assegnazioni composte si eseguono una dopo l'altra.")
    P("incr", 2, "facile", incr, 30)

    def indice(r):
        n = r.randint(3, 50)
        tipo = r.randrange(3)
        if tipo == 0:
            return (f"In un array di {n} elementi, qual è l'indice dell'ultimo?", None, _opts(r, n - 1, [n, n + 1]), n - 1, "Gli indici vanno da 0 a n−1.")
        if tipo == 1:
            k = r.randint(1, n)
            return (f"In un array di {n} elementi, qual è l'indice del {k}° elemento?", None, _opts(r, k - 1, [k, k + 1]), k - 1, "Il primo elemento ha indice 0, quindi il k-esimo ha indice k−1.")
        return (f"Quanti elementi ha l'array dopo <code>int a[{n}];</code>?", None, _opts(r, n, [n - 1, n + 1]), n, "Il numero fra parentesi quadre è la lunghezza.")
    P("indice", 6, "facile", indice, 40)

    if L == "c":
        def stringa(r):
            w = r.choice(["ciao", "mondo", "C", "radar", "programma", "CS50", "Bro Code", "abc"])
            tipo = r.randrange(2)
            if tipo == 0:
                return (f"Quanto vale <code>strlen(\"{w}\")</code>?", None, _opts(r, len(w), [len(w) + 1]), len(w), "strlen non conta il terminatore '\\0'.")
            return (f"Quanti byte occupa l'array <code>char s[] = \"{w}\";</code>?", None, _opts(r, len(w) + 1, [len(w)]), len(w) + 1, "Un byte per carattere più il terminatore '\\0'.")
        P("strlen", 7, "medio", stringa, 30)
    else:
        def stringa(r):
            w = r.choice(["ciao", "mondo", "programma", "computer", "Bro Code", "cplusplus"])
            i, k = r.randint(0, len(w) - 2), r.randint(1, 3)
            sub = w[i:i + k]
            return (f"Che cosa restituisce <code>string(\"{w}\").substr({i}, {k})</code>?", None, list(dict.fromkeys([f'"{sub}"', f'"{w[i:i + k + 1]}"', f'"{w[i + 1:i + k + 1]}"', f'"{w[:k]}"'])), f'"{sub}"',
                    f"substr(inizio, quanti): {k} caratteri a partire dalla posizione {i}.")
        P("substr", 7, "medio", stringa, 30)

    def ricorsione(r):
        n = r.randint(1, 7)
        tipo = r.randrange(2)
        if tipo == 0:
            v = 1
            for i in range(2, n + 1):
                v *= i
            return (f"Con <code>int f(int n) {{ if (n &lt;= 1) return 1; return n * f(n - 1); }}</code>, quanto vale <code>f({n})</code>?", None, _opts(r, v, [v * (n + 1) if n < 7 else v // n, n]), v, f"È il fattoriale: {n}! = {v}.")
        v = sum(range(1, n + 1))
        return (f"Con <code>int f(int n) {{ if (n == 0) return 0; return n + f(n - 1); }}</code>, quanto vale <code>f({n})</code>?", None, _opts(r, v, [v + n + 1, v - 1]), v, f"Somma i numeri da {n} a 1: {v}.")
    P("ric", 11, "medio", ricorsione, 26)

    def logica(r):
        a, b, c = r.randint(-5, 9), r.randint(-5, 9), r.randint(0, 3)
        forme = [(f"a &gt; b &amp;&amp; c", int(a > b and c != 0)), (f"a == b || c", int(a == b or c != 0)), (f"!(a &lt; b)", int(not a < b)),
                 (f"a % 2 == 0 &amp;&amp; b % 2 != 0", int(a % 2 == 0 and b % 2 != 0)), (f"!c || a &gt;= b", int(c == 0 or a >= b))]
        e, v = forme[r.randrange(len(forme))]
        return (f"Con <code>int a = {a}, b = {b}, c = {c};</code> che cosa stampa <code>{'printf(\"%d\", ' + e + ')' if L == 'c' else 'cout &lt;&lt; (' + e + ')'}</code>?", None, ["0", "1", "true", "false"], str(v),
                "Un confronto o un'espressione logica vale 1 (vero) o 0 (falso); un numero diverso da 0 conta come vero. In C++ <code>cout</code> stampa i bool come 1 e 0 se non usi <code>boolalpha</code>.")
    P("logica", 3, "medio", logica, 70)

    def funzione(r):
        k, m = r.randint(1, 5), r.randint(-3, 6)
        x = r.randint(-4, 8)
        forme = [(f"return x * {k} + {m};", x * k + m), (f"if (x &gt; {m}) return x - {k}; return x + {k};", x - k if x > m else x + k),
                 (f"return x % {k + 1} == 0 ? x : {m};", x if cmod(x, k + 1) == 0 else m), (f"int s = 0; for (int i = 0; i &lt; {k}; i++) s += x; return s;", x * k)]
        corpo, v = forme[r.randrange(len(forme))]
        return (f"Con <code>int f(int x) {{ {corpo} }}</code>, quanto vale <code>f({x})</code>?", None, _opts(r, v, [v + k, -v if v else 2]), v, "Basta eseguire il corpo con x uguale all'argomento.")
    P("funz", 5, "facile", funzione, 50)

    def puntatori(r):
        xs = [x * 10 for x in r.sample(range(1, 10), 5)]  # tutti diversi, così le risposte non coincidono
        k = r.randint(0, 2)
        j = r.randint(0, 4 - k)
        if L == "c":
            q = f"Con <code>int a[] = {{{', '.join(map(str, xs))}}}; int *p = a + {k};</code> quanto vale <code>*(p + {j})</code>?"
            exp = f"p punta ad a[{k}], quindi p + {j} punta ad a[{k + j}]."
        else:
            q = f"Con <code>vector&lt;int&gt; a = {{{', '.join(map(str, xs))}}}; int *p = &amp;a[{k}];</code> quanto vale <code>*(p + {j})</code>?"
            exp = f"Gli elementi di un vector sono contigui in memoria: p + {j} punta ad a[{k + j}]."
        v = xs[k + j]
        return (q, None, list(dict.fromkeys([str(v), str(xs[j]), str(xs[min(4, k + j + 1)]), str(v + j)])), str(v), exp)
    P("punt", 8, "medio", puntatori, 40)

    def riferimento(r):
        a, b = r.randint(1, 9), r.randint(1, 9)
        if L == "c":
            q = f"Dopo <code>int x = {a}; int *p = &amp;x; *p = *p + {b}; int y = x;</code> quanto vale y?"
        else:
            q = f"Dopo <code>int x = {a}; int &amp;r = x; r = r + {b}; int y = x;</code> quanto vale y?"
        return (q, None, _opts(r, a + b, [a, b]), a + b, "Si modifica proprio x, attraverso il puntatore (o il riferimento).")
    P("rif", 8, "facile", riferimento, 25)

    def struttura(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(10, 30)
        tipo = "typedef struct { int x, y; } P;" if L == "c" else "struct P { int x, y; };"
        q = f"Con <code>{tipo}</code>, dopo <code>P p = {{{a}, {b}}}; P q = p; q.x = {c};</code> quanto vale <code>p.x + q.x</code>?"
        return (q, None, _opts(r, a + c, [2 * c, 2 * a]), a + c, "Assegnare una struct ne fa una copia: cambiare q.x non cambia p.x.")
    P("struct", 9, "medio", struttura, 30)

    def file_q(r):
        n = r.randint(2, 9)
        righe = [str(r.randint(1, 50)) for _ in range(n)]
        s = sum(map(int, righe))
        q = (f"Il file contiene {n} righe con questi numeri: {', '.join(righe)}. Che cosa stampa un programma che li legge tutti con "
             + ("<code>while (fscanf(f, \"%d\", &amp;x) == 1) s += x;</code> e poi stampa s (partendo da s = 0)?" if L == "c" else "<code>while (f &gt;&gt; x) s += x;</code> e poi stampa s (partendo da s = 0)?"))
        return (q, None, _opts(r, s, [s - int(righe[-1]), s + int(righe[-1])]), s, "Il ciclo legge un numero alla volta finché la lettura riesce: tutti i numeri vengono sommati, compreso l'ultimo.")
    P("file", 10, "medio", file_q, 30)

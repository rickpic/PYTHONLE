# PYTHONLE — i corsi video di C, C++, HTML e JavaScript: il video completo di Bro Code (scaricato in media/<lingua>/),
# diviso in lezioni (dai capitoli del video) e in moduli, con appunti in italiano. Gli appunti usano come fonti
# anche Harvard CS50x (lezioni 1-5 sul C, 8 su HTML, CSS e JavaScript), il corso C++ di freeCodeCamp e MDN per JavaScript.
# Uso:  python3 tools/corsi_lingue.py      → scrive lingue/<lingua>/corso.js
import json, os

ROOT = os.path.join(os.path.dirname(__file__), "..")


def hms(s):
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}"


# ---------------------------------------------------------------------------- C
C = dict(
    video="media/c/corso.mp4", subs="media/c/corso.en.vtt", poster="media/c/poster.jpg", durata=24814,
    titolo='Bro Code, "C Programming Full Course" (6 ore e 54)',
    lezioni=[
        (0, "Introduzione al C", "lezione"), (41, "Installare VS Code", "lezione"), (112, "Cartella del progetto", "lezione"),
        (149, "Il file main.c", "lezione"), (166, "Estensioni utili di VS Code", "lezione"), (251, "Il terminale di VS Code", "lezione"),
        (262, "Il compilatore gcc (Windows)", "lezione"), (311, "Il compilatore clang (Mac)", "lezione"), (346, "gcc su Linux", "lezione"),
        (388, "Scaricare gcc (Windows)", "lezione"), (520, "Impostare il PATH (Windows)", "lezione"), (593, "Il primo programma in C", "lezione"),
        (904, "Variabili e tipi", "lezione"), (2106, "Specificatori di formato (printf)", "lezione"), (2655, "Operatori aritmetici", "lezione"),
        (3040, "Input dell'utente (scanf, fgets)", "lezione"), (4014, "Carrello della spesa", "progetto"), (4538, "Mad Libs", "progetto"),
        (5125, "Funzioni matematiche (math.h)", "lezione"), (5440, "Calcolatrice del cerchio", "progetto"), (5804, "Interesse composto", "progetto"),
        (6268, "if, else if, else", "lezione"), (6925, "Convertitore di peso", "progetto"), (7356, "Convertitore di temperatura", "progetto"),
        (7827, "switch", "lezione"), (8314, "if annidati", "lezione"), (8795, "Calcolatrice", "progetto"), (9263, "Operatori logici", "lezione"),
        (9709, "Funzioni", "lezione"), (10305, "return", "lezione"), (10805, "Visibilità delle variabili (scope)", "lezione"),
        (11126, "Prototipi di funzione", "lezione"), (11431, "Ciclo while", "lezione"), (12117, "Ciclo for", "lezione"),
        (12476, "break e continue", "lezione"), (12616, "Cicli annidati", "lezione"), (13200, "Numeri casuali", "lezione"),
        (13561, "Indovina il numero", "progetto"), (14010, "Sasso, carta, forbici", "progetto"), (14740, "Programma della banca", "progetto"),
        (15671, "Array", "lezione"), (16337, "Array e input dell'utente", "lezione"), (16676, "Array 2D", "lezione"),
        (17163, "Array di stringhe", "lezione"), (17924, "Gioco a quiz", "progetto"), (18830, "Operatore ternario", "lezione"),
        (19318, "typedef", "lezione"), (19622, "enum", "lezione"), (20154, "struct", "lezione"), (20888, "Array di struct", "lezione"),
        (21288, "Puntatori", "lezione"), (21775, "Scrivere un file", "lezione"), (22130, "Leggere un file", "lezione"),
        (22514, "malloc", "lezione"), (23086, "calloc", "lezione"), (23493, "realloc", "lezione"), (24203, "Orologio digitale", "progetto"),
    ],
    moduli=[
        ("Primi passi: compilare ed eseguire", [2], range(0, 12), """
<ul>
<li>Il C è <b>compilato</b>: il compilatore (gcc o clang) trasforma <code>main.c</code> in un eseguibile, poi lo esegui. Sul sito lo fa clang sul tuo Mac quando premi <b>Esegui</b>.</li>
<li>Ogni programma parte da <code>int main(void)</code>; <code>return 0;</code> dice al sistema che è andato tutto bene (l'<i>exit status</i>, CS50 lezione 2).</li>
<li><code>#include &lt;stdio.h&gt;</code> porta <code>printf</code> e <code>scanf</code>: senza, il compilatore non conosce quelle funzioni.</li>
<li>Gli errori di compilazione vanno letti dal <b>primo</b>: spesso gli altri sono conseguenze (un <code>;</code> mancante ne genera tanti).</li>
</ul>
<pre>#include &lt;stdio.h&gt;

int main(void) {
    printf("Ciao, mondo!\\n");
    return 0;
}</pre>"""),
        ("Variabili, printf e scanf", [2], range(12, 21), """
<ul>
<li>Ogni variabile ha un <b>tipo</b> fisso: <code>int</code>, <code>float</code>/<code>double</code>, <code>char</code>, <code>bool</code> (con <code>stdbool.h</code>).</li>
<li><code>printf</code> usa gli specificatori: <code>%d</code> interi, <code>%f</code> e <code>%.2f</code> decimali, <code>%c</code> carattere, <code>%s</code> stringa, <code>%5d</code> larghezza minima.</li>
<li><code>scanf("%d", &amp;n)</code> vuole l'<b>indirizzo</b> della variabile (<code>&amp;</code>); per le stringhe con spazi meglio <code>fgets</code>.</li>
<li>Divisione tra interi: <code>7 / 2</code> vale <b>3</b> (troncamento, CS50 lezione 1). Per avere 3.5 serve un <code>double</code>: <code>7 / 2.0</code> o <code>(double) a / b</code>.</li>
<li>Gli interi hanno un limite (<i>integer overflow</i>): un <code>int</code> arriva a circa 2 miliardi. E <code>0.1 + 0.2</code> non è esattamente 0.3 (<i>floating-point imprecision</i>).</li>
<li><code>math.h</code>: <code>sqrt</code>, <code>pow</code>, <code>round</code>, <code>ceil</code>, <code>floor</code>, <code>fabs</code>.</li>
</ul>
<pre>int quanti;
double prezzo;
printf("Prezzo: ");  scanf("%lf", &amp;prezzo);
printf("Quanti: ");  scanf("%d", &amp;quanti);
printf("Totale: %.2f\\n", prezzo * quanti);</pre>"""),
        ("Decisioni", [3], range(21, 28), """
<ul>
<li><code>if (cond) { … } else if (…) { … } else { … }</code>: in C la condizione è un numero, <b>0 è falso</b> e tutto il resto è vero.</li>
<li>Attenzione a <code>=</code> (assegna) e <code>==</code> (confronta): <code>if (x = 5)</code> è sempre vero. clang ti avvisa.</li>
<li>Operatori logici: <code>&amp;&amp;</code> (e), <code>||</code> (o), <code>!</code> (non), valutati in cortocircuito.</li>
<li><code>switch</code> confronta un intero (o un <code>char</code>) con dei <code>case</code>: senza <code>break</code> si prosegue nel caso successivo.</li>
<li>CS50 (lezione 1) insiste sul <b>design</b>: meglio una catena di <code>else if</code> che tanti <code>if</code> separati che controllano condizioni che si escludono.</li>
</ul>"""),
        ("Funzioni", [5], range(28, 32), """
<ul>
<li>Una funzione ha un tipo di ritorno, un nome e i parametri con il loro tipo: <code>int quadrato(int n) { return n * n; }</code>. <code>void</code> se non restituisce niente.</li>
<li>Va <b>dichiarata prima dell'uso</b>: o la scrivi sopra <code>main</code>, o metti in alto il <b>prototipo</b> <code>int quadrato(int n);</code>.</li>
<li>I parametri sono <b>copie</b> (passaggio per valore): modificarli non cambia le variabili di chi chiama. Per modificarle servono i puntatori.</li>
<li>Le variabili dichiarate dentro una funzione (o un blocco <code>{ }</code>) esistono solo lì: è lo <i>scope</i>.</li>
<li>Negli esercizi "Funzione" scrivi solo la funzione: il <code>main</code> di prova lo aggiungono i test.</li>
</ul>"""),
        ("Cicli e numeri casuali", [4], range(32, 40), """
<ul>
<li><code>while (cond)</code> ripete finché la condizione è vera; <code>do { … } while (cond);</code> esegue almeno una volta (comodo per validare l'input).</li>
<li><code>for (int i = 0; i &lt; n; i++)</code>: inizio, condizione, passo. CS50 (lezione 1) mostra lo stesso ciclo scritto nei tre modi.</li>
<li><code>break</code> esce dal ciclo, <code>continue</code> salta al giro successivo.</li>
<li>Cicli annidati per le figure (il "Mario" di CS50: una piramide di <code>#</code>).</li>
<li>Numeri casuali: <code>srand(time(NULL));</code> una volta, poi <code>rand() % 6 + 1</code> per un dado (<code>stdlib.h</code> e <code>time.h</code>).</li>
</ul>
<pre>for (int r = 1; r &lt;= n; r++) {
    for (int c = 0; c &lt; r; c++) printf("#");
    printf("\\n");
}</pre>"""),
        ("Array e stringhe", [6, 7], range(40, 45), """
<ul>
<li>Un array ha lunghezza fissa e un solo tipo: <code>int voti[5] = {28, 30, 18, 24, 27};</code>. Indici da 0 a n-1: uscire dai limiti è un errore che il C <b>non</b> controlla.</li>
<li>La lunghezza non si può chiedere all'array: di solito la passi a parte (<code>int somma(int a[], int n)</code>), o la calcoli con <code>sizeof a / sizeof a[0]</code> dove è dichiarato.</li>
<li>Una <b>stringa</b> è un array di <code>char</code> che finisce con il carattere <code>'\\0'</code> (CS50 lezione 2): <code>"ciao"</code> occupa 5 byte.</li>
<li><code>string.h</code>: <code>strlen</code>, <code>strcpy</code>, <code>strcat</code>, <code>strcmp</code> (0 se uguali: non usare <code>==</code> sulle stringhe). <code>ctype.h</code>: <code>toupper</code>, <code>isdigit</code>, <code>isalpha</code>.</li>
<li>Array 2D: <code>int m[3][4];</code>, si scorrono con due cicli annidati.</li>
<li>Il cifrario di Cesare di CS50: sposta ogni lettera di k posizioni, con <code>(c - 'a' + k) % 26 + 'a'</code>.</li>
</ul>"""),
        ("Tipi: ternario, typedef, enum, struct", [9], range(45, 50), """
<ul>
<li>Ternario: <code>max = a &gt; b ? a : b;</code></li>
<li><code>typedef</code> dà un nome nuovo a un tipo; <code>enum</code> definisce costanti con nome (<code>enum giorno { LUN, MAR, … };</code>).</li>
<li><code>struct</code> raggruppa campi di tipi diversi: <code>struct studente { char nome[20]; int voto; };</code>, si accede con il punto <code>s.voto</code>.</li>
<li>Un array di struct è la "tabella" del C: CS50 (lezione 3) costruisce così la rubrica <code>phonebook.c</code>.</li>
</ul>
<pre>typedef struct {
    char nome[20];
    int voto;
} Studente;

Studente classe[3] = {{"Ada", 30}, {"Bob", 24}, {"Eva", 28}};</pre>"""),
        ("Puntatori, file e memoria", [8, 10], range(50, 57), """
<ul>
<li>Un puntatore contiene un <b>indirizzo</b>: <code>int *p = &amp;x;</code> e <code>*p</code> è il valore puntato (CS50 lezione 4).</li>
<li>Per far modificare una variabile a una funzione le passi l'indirizzo: <code>void scambia(int *a, int *b)</code>. È il classico <i>swap</i> di CS50.</li>
<li>Il nome di un array è l'indirizzo del suo primo elemento: <code>a[i]</code> è lo stesso di <code>*(a + i)</code>.</li>
<li>Memoria dinamica: <code>malloc(n * sizeof(int))</code> restituisce un puntatore (o <code>NULL</code> se fallisce), <code>calloc</code> la azzera, <code>realloc</code> la ridimensiona. Ogni <code>malloc</code> vuole il suo <code>free</code>.</li>
<li>File: <code>FILE *f = fopen("dati.txt", "r");</code> controlla sempre che non sia <code>NULL</code>; leggi con <code>fgets</code> o <code>fscanf</code>, scrivi con <code>fprintf</code>, chiudi con <code>fclose</code>.</li>
</ul>
<pre>FILE *f = fopen(nome, "r");
if (f == NULL) {
    printf("File non trovato\\n");
    return 1;
}
char riga[256];
while (fgets(riga, sizeof riga, f) != NULL) { … }
fclose(f);</pre>"""),
        ("Ricorsione", [11], [], """
<p>Il video di Bro Code non ha una lezione sulla ricorsione: questi appunti vengono da CS50 (lezione 3, <i>recursion.c</i>).</p>
<ul>
<li>Una funzione ricorsiva chiama sé stessa su un problema più piccolo e ha sempre un <b>caso base</b> che si risolve senza ricorsione.</li>
<li>Esempi classici: fattoriale, potenza, somma delle cifre, la piramide di Mario stampata ricorsivamente, la ricerca binaria.</li>
<li>Senza caso base (o se la chiamata non si avvicina al caso base) il programma esaurisce lo stack e si ferma con un <i>segmentation fault</i>.</li>
</ul>
<pre>int fattoriale(int n) {
    if (n &lt;= 1) return 1;       // caso base
    return n * fattoriale(n - 1);
}</pre>"""),
        ("Algoritmi: ricerca e ordinamento", [12], [], """
<p>Dalla lezione 3 di CS50 (<i>Algorithms</i>).</p>
<ul>
<li><b>Ricerca lineare</b>: guarda gli elementi uno per uno, O(n). <b>Ricerca binaria</b>: su un array ordinato dimezza ogni volta, O(log n).</li>
<li><b>Selection sort</b>: trova il minimo e lo mette al suo posto; <b>bubble sort</b>: scambia le coppie vicine fuori ordine. Entrambi O(n²).</li>
<li><b>Merge sort</b>: divide a metà, ordina ricorsivamente e fonde: O(n log n).</li>
<li>In C la libreria ha <code>qsort</code>, che vuole una funzione di confronto.</li>
</ul>"""),
        ("Strutture dati", [13], [], """
<p>Dalla lezione 5 di CS50 (<i>Data Structures</i>): utili per le sfide extra.</p>
<ul>
<li><b>Pila</b> (stack, LIFO) e <b>coda</b> (queue, FIFO), anche realizzate con un array.</li>
<li><b>Lista concatenata</b>: nodi <code>struct nodo { int n; struct nodo *next; };</code> creati con <code>malloc</code>; si scorre con <code>for (nodo *p = lista; p != NULL; p = p-&gt;next)</code>.</li>
<li><b>Alberi</b> binari di ricerca, <b>tabelle hash</b> e <b>trie</b>: il compromesso tra memoria e velocità.</li>
</ul>"""),
        ("Approfondimento: bit, tipi e macro", [2, 5], [], """
<p>Appunti scritti leggendo K. N. King, <i>C Programming: A Modern Approach</i> (capitoli 7, 10, 14 e 20).</p>
<ul>
<li>Operatori sui bit: <code>&amp;</code> per spegnere e leggere, <code>|</code> per accendere, <code>^</code> per invertire, <code>~</code> per negare, <code>&lt;&lt;</code> e <code>&gt;&gt;</code> per spostare. Usali con gli <code>unsigned</code>.</li>
<li>Attenzione alla precedenza: <code>x &amp; 1 == 0</code> significa <code>x &amp; (1 == 0)</code>. Metti sempre le parentesi.</li>
<li>Se confronti un <code>int</code> con un <code>unsigned</code>, l'int diventa unsigned: -1 risulta il numero più grande. <code>limits.h</code> ha <code>INT_MAX</code> e simili; superarlo con un int è comportamento indefinito.</li>
<li>Le macro sostituiscono testo prima della compilazione. Metti le parentesi attorno a ogni parametro e a tutta la macro: <code>#define Q(x) ((x) * (x))</code>. Evita argomenti come <code>i++</code>, che verrebbero valutati più volte.</li>
<li><code>static</code> dentro una funzione fa durare la variabile per tutto il programma; fuori limita il nome a quel file. <code>extern</code> dichiara qualcosa definito altrove. Ogni <code>.h</code> ha la sua guardia <code>#ifndef</code>.</li>
<li><code>stdarg.h</code>: <code>va_list</code>, <code>va_start</code>, <code>va_arg</code>, <code>va_end</code> per funzioni come <code>printf</code>.</li>
</ul>
<pre>#define MAX(a, b) ((a) &gt; (b) ? (a) : (b))

unsigned accendi(unsigned x, int k) {
    return x | (1u &lt;&lt; k);
}</pre>"""),
        ("Approfondimento: puntatori, memoria e strutture dati", [8, 9], [], """
<p>Appunti scritti leggendo King (capitoli 11, 12, 17 e 16).</p>
<ul>
<li><code>p + 1</code> avanza di un elemento, non di un byte. <code>a[i]</code> è <code>*(a + i)</code>. Un array passato a una funzione diventa un puntatore: <code>sizeof</code> non dice più la sua lunghezza.</li>
<li><code>const int *p</code>: non cambi il valore. <code>int *const p</code>: non cambi l'indirizzo.</li>
<li>Controlla sempre il risultato di <code>malloc</code>. Per <code>realloc</code> usa un puntatore d'appoggio: se fallisce, quello vecchio resta valido. A ogni <code>malloc</code> corrisponde una <code>free</code>, e dopo non usare più il puntatore.</li>
<li>Un puntatore a funzione si dichiara <code>int (*f)(int)</code>: è così che <code>qsort</code> riceve il confronto.</li>
<li>Una lista collegata ha nodi con <code>struct nodo *succ</code>: inserire in testa è O(1), raggiungere l'elemento i è O(n).</li>
<li>Una <code>union</code> tiene i campi nello stesso spazio: abbinala a un <code>enum</code> che ricorda quale campo è valido. Una struct può occupare più della somma dei campi, per l'allineamento.</li>
</ul>
<pre>int *a = malloc(n * sizeof *a);
if (a == NULL) {
    return 1;
}
free(a);</pre>"""),
        ("Approfondimento: string.h, file e stdlib", [7, 10, 12], [], """
<p>Appunti scritti leggendo King (capitoli 13, 22, 23 e 26).</p>
<ul>
<li>Le stringhe finiscono al primo <code>\\0</code>; <code>strlen</code> non lo conta, <code>sizeof</code> di un array sì. Confronta con <code>strcmp</code>: <code>==</code> confronta gli indirizzi.</li>
<li><code>strncpy</code> può non mettere il terminatore. <code>snprintf</code> riceve la dimensione ed è il modo sicuro di comporre una stringa. Per leggere una riga c'è <code>fgets</code>, mai <code>gets</code>.</li>
<li><code>strtok</code> modifica la stringa: non usarla su una letterale. <code>strchr</code> e <code>strstr</code> restituiscono un puntatore, o <code>NULL</code>.</li>
<li>Controlla sempre <code>fopen</code>. Il ciclo di lettura guarda il valore di ritorno di <code>fscanf</code> o <code>fgets</code>; <code>feof</code> diventa vero solo dopo una lettura fallita.</li>
<li>File binari: modi <code>"rb"</code> e <code>"wb"</code>, <code>fread</code>, <code>fwrite</code>, <code>fseek</code>.</li>
<li><code>qsort</code> e <code>bsearch</code> ricevono una funzione di confronto. Scrivi <code>(x &gt; y) - (x &lt; y)</code>: <code>x - y</code> può andare in overflow.</li>
</ul>
<pre>char s[50];
snprintf(s, sizeof s, "%s-%03d", "file", 7);</pre>"""),
    ],
)

# ---------------------------------------------------------------------------- C++
CPP = dict(
    video="media/cpp/corso.mp4", subs="media/cpp/corso.en.vtt", poster="media/cpp/poster.jpg", durata=21600,
    titolo='Bro Code, "C++ Full Course" (6 ore)',
    lezioni=[
        (0, "Introduzione e installazione", "lezione"), (810, "Variabili e tipi di base", "lezione"), (1454, "const", "lezione"),
        (1657, "Namespace", "lezione"), (1933, "typedef e alias di tipo", "lezione"), (2259, "Operatori aritmetici", "lezione"),
        (2598, "Conversione di tipo", "lezione"), (2825, "Input dell'utente (cin, getline)", "lezione"), (3155, "Funzioni matematiche", "lezione"),
        (3363, "Calcolatrice dell'ipotenusa", "progetto"), (3524, "if", "lezione"), (3820, "switch", "lezione"),
        (4169, "Calcolatrice da console", "progetto"), (4453, "Operatore ternario", "lezione"), (4733, "Operatori logici", "lezione"),
        (5035, "Conversione di temperatura", "progetto"), (5357, "Metodi utili delle stringhe", "lezione"), (5751, "Ciclo while", "lezione"),
        (5936, "Ciclo do while", "lezione"), (6135, "Ciclo for", "lezione"), (6353, "break e continue", "lezione"),
        (6454, "Cicli annidati", "lezione"), (6711, "Numeri casuali", "lezione"), (6925, "Eventi casuali", "lezione"),
        (7145, "Indovina il numero", "progetto"), (7390, "Funzioni", "lezione"), (7833, "return", "lezione"),
        (8202, "Overloading delle funzioni", "lezione"), (8389, "Visibilità delle variabili (scope)", "lezione"),
        (8651, "Programma della banca", "progetto"), (9484, "Sasso, carta, forbici", "progetto"), (10271, "Array", "lezione"),
        (10600, "sizeof", "lezione"), (10894, "Scorrere un array", "lezione"), (11140, "Ciclo for-each", "lezione"),
        (11316, "Passare un array a una funzione", "lezione"), (11587, "Cercare in un array", "lezione"), (12043, "Ordinare un array", "lezione"),
        (12397, "fill()", "lezione"), (12679, "Riempire un array con l'input", "lezione"), (13097, "Array multidimensionali", "lezione"),
        (13557, "Gioco a quiz", "progetto"), (14262, "Indirizzi di memoria", "lezione"), (14431, "Passaggio per valore e per riferimento", "lezione"),
        (14687, "Parametri const", "lezione"), (14874, "Validatore di carte di credito", "progetto"), (15476, "Puntatori", "lezione"),
        (15792, "Puntatori nulli", "lezione"), (16037, "Tris", "progetto"), (17186, "Memoria dinamica (new, delete)", "lezione"),
        (17535, "Ricorsione", "lezione"), (17915, "Template di funzione", "lezione"), (18229, "struct", "lezione"),
        (18529, "Passare una struct come argomento", "lezione"), (18857, "enum", "lezione"), (19118, "Programmazione a oggetti", "lezione"),
        (19772, "Costruttori", "lezione"), (20306, "Overloading dei costruttori", "lezione"), (20571, "Getter e setter", "lezione"),
        (20939, "Ereditarietà", "lezione"),
    ],
    moduli=[
        ("Primi passi: tipi, cin e cout", [2], range(0, 10), """
<ul>
<li><code>#include &lt;iostream&gt;</code> e poi <code>std::cout &lt;&lt; "Ciao" &lt;&lt; '\\n';</code> per stampare, <code>std::cin &gt;&gt; x;</code> per leggere. Con <code>using namespace std;</code> si può scrivere solo <code>cout</code> e <code>cin</code>.</li>
<li>Tipi: <code>int</code>, <code>double</code>, <code>char</code>, <code>bool</code>, <code>std::string</code>. <code>const</code> per i valori che non cambiano.</li>
<li><code>cin &gt;&gt; s</code> legge una parola; per una riga intera <code>getline(cin, s)</code> (attenzione al <code>'\\n'</code> lasciato da un <code>cin &gt;&gt;</code> precedente: <code>cin &gt;&gt; ws</code>).</li>
<li>Come in C, <code>7 / 2</code> fra interi vale 3: per i decimali <code>static_cast&lt;double&gt;(a) / b</code>.</li>
<li>Decimali fissi: <code>#include &lt;iomanip&gt;</code> e <code>cout &lt;&lt; fixed &lt;&lt; setprecision(2) &lt;&lt; x;</code>. Funzioni matematiche in <code>&lt;cmath&gt;</code>: <code>sqrt</code>, <code>pow</code>, <code>round</code>, <code>abs</code>, <code>hypot</code>.</li>
</ul>
<pre>#include &lt;iostream&gt;
using namespace std;

int main() {
    string nome;
    cout &lt;&lt; "Come ti chiami? ";
    cin &gt;&gt; nome;
    cout &lt;&lt; "Ciao, " &lt;&lt; nome &lt;&lt; "!\\n";
}</pre>"""),
        ("Decisioni", [3], range(10, 16), """
<ul>
<li><code>if / else if / else</code>, <code>switch</code> sugli interi e sui <code>char</code> (con <code>break</code>), il ternario <code>a &gt; b ? a : b</code>.</li>
<li>Operatori logici <code>&amp;&amp; || !</code> (oppure le parole <code>and or not</code>).</li>
<li><code>bool</code> stampato con <code>cout</code> dà 1 o 0: per vedere <code>true</code>/<code>false</code> usa <code>cout &lt;&lt; boolalpha</code>.</li>
</ul>"""),
        ("Stringhe", [7], range(16, 17), """
<ul>
<li><code>std::string</code> si confronta con <code>==</code> e <code>&lt;</code>, si concatena con <code>+</code>, si scorre come un array: <code>s[i]</code>, <code>s.length()</code>.</li>
<li>Metodi: <code>empty()</code>, <code>clear()</code>, <code>append()</code>, <code>at()</code>, <code>insert()</code>, <code>find()</code> (restituisce <code>string::npos</code> se non trova), <code>erase()</code>, <code>substr(inizio, quanti)</code>.</li>
<li><code>toupper</code>/<code>tolower</code>, <code>isdigit</code>, <code>isalpha</code> sono in <code>&lt;cctype&gt;</code> e lavorano su un carattere alla volta.</li>
</ul>"""),
        ("Cicli e numeri casuali", [4], range(17, 25), """
<ul>
<li><code>while</code>, <code>do … while</code> (almeno una volta), <code>for</code>, e il <b>for-each</b> <code>for (int x : v)</code>.</li>
<li><code>break</code> e <code>continue</code>; cicli annidati per figure e tabelle.</li>
<li>Numeri casuali come in C: <code>srand(time(0));</code> e <code>rand() % 6 + 1</code> (in C++ moderno c'è anche <code>&lt;random&gt;</code>).</li>
</ul>"""),
        ("Funzioni", [5], range(25, 31), """
<ul>
<li>Come in C: tipo di ritorno, nome, parametri; il prototipo se la funzione è scritta dopo <code>main</code>.</li>
<li><b>Overloading</b>: più funzioni con lo stesso nome e parametri diversi (<code>area(double r)</code> e <code>area(double b, double h)</code>).</li>
<li>Parametri con valore predefinito: <code>void saluta(string n = "mondo")</code>.</li>
<li>Passaggio per <b>riferimento</b> con <code>&amp;</code>: <code>void raddoppia(int &amp;x) { x *= 2; }</code> modifica la variabile di chi chiama, senza puntatori.</li>
</ul>"""),
        ("Array, vector e algoritmi", [6, 12], range(31, 42), """
<ul>
<li>Gli array classici hanno lunghezza fissa; <code>sizeof(a) / sizeof(a[0])</code> dà il numero di elementi solo dove l'array è dichiarato.</li>
<li>In C++ si usa quasi sempre <b><code>std::vector</code></b> (<code>#include &lt;vector&gt;</code>): <code>vector&lt;int&gt; v = {3, 1, 2}; v.push_back(5); v.size();</code>. Il corso di freeCodeCamp lo usa per tutti gli esempi con le liste.</li>
<li><code>&lt;algorithm&gt;</code>: <code>sort(v.begin(), v.end())</code>, <code>find</code>, <code>count</code>, <code>max_element</code>, <code>reverse</code>, <code>fill</code>. <code>accumulate</code> è in <code>&lt;numeric&gt;</code>.</li>
<li>Bro Code scrive il bubble sort a mano: è un ottimo esercizio, ma nel codice vero si usa <code>sort</code>.</li>
<li>Array 2D: <code>int m[3][3]</code>, oppure <code>vector&lt;vector&lt;int&gt;&gt;</code>.</li>
</ul>"""),
        ("Memoria: riferimenti e puntatori", [8], range(42, 50), """
<ul>
<li><code>&amp;x</code> è l'indirizzo di <code>x</code>; un puntatore <code>int *p = &amp;x;</code> e <code>*p</code> per il valore.</li>
<li>Per valore la funzione riceve una copia; per riferimento (<code>int &amp;x</code>) lavora sull'originale. <code>const string &amp;s</code> evita la copia senza permettere modifiche.</li>
<li><code>nullptr</code> è il puntatore nullo: controlla prima di usare <code>*p</code>.</li>
<li><code>new</code> e <code>delete</code> (<code>new int[n]</code> e <code>delete[]</code>) per la memoria dinamica; con <code>vector</code> di solito non servono.</li>
</ul>"""),
        ("Ricorsione e template", [11], range(50, 52), """
<ul>
<li>Ricorsione: caso base più chiamata su un problema più piccolo (fattoriale, Fibonacci, somma delle cifre).</li>
<li>Un <b>template</b> scrive la funzione una volta per tutti i tipi: <code>template &lt;typename T&gt; T massimo(T a, T b) { return a &gt; b ? a : b; }</code>.</li>
</ul>"""),
        ("struct ed enum", [9], range(52, 55), """
<ul>
<li><code>struct Studente { string nome; int voto; };</code>, poi <code>Studente s{"Ada", 30};</code> e <code>s.voto</code>.</li>
<li>Passare una struct per riferimento (<code>Studente &amp;s</code>) per modificarla, per <code>const &amp;</code> per leggerla senza copiarla.</li>
<li><code>enum</code> per insiemi di costanti con nome (giorni, colori, stati di un gioco).</li>
</ul>"""),
        ("Classi e oggetti", [9, 10], range(55, 60), """
<ul>
<li>Una <b>classe</b> unisce dati (attributi) e funzioni (metodi). <code>private</code> nasconde gli attributi; <code>public</code> espone i metodi.</li>
<li>Il <b>costruttore</b> ha il nome della classe e inizializza l'oggetto; si può sovraccaricare.</li>
<li><b>Getter</b> e <b>setter</b> controllano l'accesso agli attributi privati (il setter può rifiutare valori non validi).</li>
<li><b>Ereditarietà</b>: <code>class Cane : public Animale</code> eredita attributi e metodi; con <code>virtual</code> e <code>override</code> la classe figlia ridefinisce un metodo.</li>
</ul>
<pre>class Conto {
    double saldo = 0;
public:
    void versa(double x) { if (x &gt; 0) saldo += x; }
    double getSaldo() const { return saldo; }
};</pre>"""),
        ("La libreria standard", [13], [], """
<p>Il video si ferma all'ereditarietà: questi appunti vengono dal corso C++ di freeCodeCamp e servono per le sfide extra.</p>
<ul>
<li><code>map&lt;string, int&gt;</code> (dizionario ordinato), <code>set</code>, <code>pair</code>, <code>stack</code>, <code>queue</code>.</li>
<li><code>stringstream</code> (<code>&lt;sstream&gt;</code>) per dividere una riga in parole.</li>
<li>File: <code>ifstream in("dati.txt"); while (getline(in, riga)) { … }</code> e <code>ofstream</code> per scrivere.</li>
</ul>"""),
        ("Approfondimento: il C++ moderno", [2, 5, 8], [], """
<p>Appunti scritti leggendo Scott Meyers, <i>Effective Modern C++</i>.</p>
<ul>
<li><code>auto</code> toglie <code>const</code> e riferimenti: <code>auto x = r</code> è una copia, <code>auto&amp; x = r</code> no. Con le graffe si vietano le conversioni che perdono dati, ma <code>vector&lt;int&gt; v{3, 1}</code> contiene due elementi, mentre <code>v(3, 1)</code> ne contiene tre.</li>
<li>Preferisci <code>nullptr</code> a 0 e NULL, <code>using</code> a typedef, <code>enum class</code> a enum, <code>= delete</code> ai metodi privati non definiti, <code>override</code> sempre, e <code>constexpr</code> dove puoi.</li>
<li><b>Smart pointer</b>: <code>unique_ptr</code> per un solo proprietario (è la scelta normale), <code>shared_ptr</code> se la proprietà è davvero condivisa, <code>weak_ptr</code> per osservare e rompere i cicli. Crea con <code>make_unique</code> e <code>make_shared</code>, non con <code>new</code>.</li>
<li><code>std::move</code> non sposta niente: converte. Lo spostamento lo fa il costruttore chiamato dopo. Un oggetto spostato è valido, ma non sai che valore abbia. <code>std::forward</code> si usa con <code>T&amp;&amp;</code> quando T è dedotto.</li>
<li><b>Lambda</b>: evita <code>[&amp;]</code> e <code>[=]</code>, indica ogni cattura. Con <code>[x = move(y)]</code> sposti un oggetto dentro la lambda. Preferisci le lambda a <code>std::bind</code>.</li>
<li>Rendi <code>noexcept</code> gli spostamenti: <code>vector</code> li usa solo così quando cresce. Un <code>std::thread</code> va chiuso con <code>join</code> prima di distruggerlo; per i thread usa <code>atomic</code> o <code>mutex</code>, non <code>volatile</code>.</li>
</ul>
<pre>auto p = make_unique&lt;int&gt;(5);
auto q = move(p);   // ora p è nullptr
auto per = [k = 2](int x) { return x * k; };</pre>"""),
        ("Approfondimento: classi corrette", [9, 10], [], """
<p>Appunti scritti leggendo Scott Meyers, <i>Effective C++</i> e <i>More Effective C++</i>.</p>
<ul>
<li>Inizializza i membri nella lista dopo i due punti, nell'ordine in cui sono dichiarati. Metti <code>const</code> su tutto ciò che non cambia, metodi compresi. Rendi <code>explicit</code> i costruttori a un argomento.</li>
<li><b>Regola dello zero</b>: se usi <code>string</code>, <code>vector</code> e smart pointer non devi scrivere distruttore né copie. <b>Regola dei cinque</b>: se ne scrivi uno, pensa a tutti e cinque.</li>
<li><code>operator=</code> deve reggere <code>a = a</code> e restituire <code>*this</code>. <code>operator+</code> restituisce per valore: non restituire mai un riferimento a una variabile locale.</li>
<li>Una classe base con metodi virtuali ha un <b>distruttore virtuale</b>. Non chiamare metodi virtuali nel costruttore o nel distruttore: non arrivano alla derivata.</li>
<li>Passa gli oggetti per <code>const&amp;</code>: per valore si copia, e con le classi derivate si taglia l'oggetto (<i>slicing</i>).</li>
<li>L'ereditarietà pubblica significa «è un». Se è «ha un», usa un membro. I distruttori non devono lanciare eccezioni. Lancia per valore, cattura per <code>const&amp;</code>.</li>
<li><b>RAII</b>: una risorsa sta dentro un oggetto, e il distruttore la libera anche in caso di eccezione.</li>
</ul>
<pre>class Base {
public:
    virtual ~Base() = default;
    virtual int f() const = 0;
};</pre>"""),
        ("Approfondimento: contenitori e algoritmi STL", [6, 11, 12], [], """
<p>Appunti scritti leggendo Scott Meyers, <i>Effective STL</i>.</p>
<ul>
<li>Di norma usa <code>vector</code>. <code>map</code> e <code>set</code> sono ordinati, O(log n); <code>unordered_map</code> e <code>unordered_set</code> sono O(1) in media, senza ordine. <code>deque</code>, <code>list</code>, <code>stack</code>, <code>queue</code> e <code>priority_queue</code> per i casi particolari.</li>
<li><code>reserve</code> evita le riallocazioni. Ogni riallocazione invalida iteratori e riferimenti. <code>clear</code> non libera la capacità. <code>vector&lt;bool&gt;</code> non contiene veri bool.</li>
<li><code>m[k]</code> crea la voce se manca: per cercare usa <code>find</code> o <code>count</code>.</li>
<li><code>remove</code> non accorcia: serve l'idioma <code>v.erase(remove(v.begin(), v.end(), x), v.end())</code>.</li>
<li>Preferisci gli algoritmi ai cicli: <code>sort</code>, <code>stable_sort</code>, <code>nth_element</code>, <code>find_if</code>, <code>count_if</code>, <code>transform</code>, <code>accumulate</code>, <code>lower_bound</code>. Con <code>accumulate</code>, il tipo del valore iniziale decide il calcolo.</li>
<li>Il confronto di <code>sort</code> deve essere stretto: con elementi uguali restituisce <code>false</code>, quindi mai <code>&lt;=</code>.</li>
<li>Il codice dei template sta nel file di intestazione, perché il compilatore deve vederlo per generarlo.</li>
</ul>
<pre>sort(v.begin(), v.end(), [](int a, int b) { return a &gt; b; });
int tot = accumulate(v.begin(), v.end(), 0);</pre>"""),
    ],
)

# ---------------------------------------------------------------------------- HTML e CSS
HTML = dict(
    video="media/html/corso.mp4", subs="media/html/corso.en.vtt", poster="media/html/poster.jpg", durata=14562,
    titolo='Bro Code, "HTML & CSS Full Course" (4 ore)',
    lezioni=[
        (0, "Introduzione all'HTML", "lezione"), (116, "Installare VS Code", "lezione"), (158, "Cartella del progetto", "lezione"),
        (177, "index.html", "lezione"), (196, "Estensione Live Server", "lezione"), (215, "Le basi dell'HTML", "lezione"),
        (667, "Link", "lezione"), (915, "Immagini", "lezione"), (1293, "Audio", "lezione"), (1609, "Video", "lezione"),
        (1880, "Favicon", "lezione"), (2059, "Formattare il testo", "lezione"), (2290, "span e div", "lezione"), (2577, "Liste", "lezione"),
        (2971, "Tabelle", "lezione"), (3253, "Bottoni", "lezione"), (3568, "Form", "lezione"), (4642, "header e footer", "lezione"),
        (4990, "Introduzione al CSS", "lezione"), (5470, "Colori", "lezione"), (5722, "Font", "lezione"), (6162, "Bordi", "lezione"),
        (6429, "Ombre", "lezione"), (6627, "Margini", "lezione"), (6941, "float", "lezione"), (7208, "overflow", "lezione"),
        (7411, "La proprietà display", "lezione"), (7663, "Altezza e larghezza", "lezione"), (8077, "position", "lezione"),
        (8460, "Immagini di sfondo", "lezione"), (8655, "Combinatori", "lezione"), (8952, "Pseudo-classi", "lezione"),
        (9410, "Pseudo-elementi", "lezione"), (9766, "Paginazione", "progetto"), (10304, "Menu a tendina", "progetto"),
        (10699, "Barra di navigazione", "progetto"), (11086, "Layout di un sito", "progetto"), (11653, "Galleria di immagini", "progetto"),
        (11990, "Icone", "lezione"), (12503, "Flexbox", "lezione"), (13103, "Trasformazioni", "lezione"), (13643, "Animazioni", "lezione"),
    ],
    moduli=[
        ("Primi passi: la struttura della pagina", [2], range(0, 6), """
<ul>
<li>Una pagina HTML è un albero di <b>elementi</b>: un tag di apertura, il contenuto e il tag di chiusura (<code>&lt;p&gt;…&lt;/p&gt;</code>). Alcuni non hanno chiusura: <code>&lt;br&gt;</code>, <code>&lt;img&gt;</code>, <code>&lt;input&gt;</code>.</li>
<li>Lo scheletro: <code>&lt;!DOCTYPE html&gt;</code>, <code>&lt;html lang="it"&gt;</code>, <code>&lt;head&gt;</code> (titolo, <code>&lt;meta charset="utf-8"&gt;</code>, stili) e <code>&lt;body&gt;</code> (quello che si vede).</li>
<li>Titoli da <code>&lt;h1&gt;</code> a <code>&lt;h6&gt;</code> (uno solo <code>h1</code> per pagina), paragrafi <code>&lt;p&gt;</code>, commenti <code>&lt;!-- … --&gt;</code>.</li>
<li>CS50 (lezione 8) mostra la pagina come un <b>albero</b> (il DOM): è lo stesso albero che i test del sito controllano.</li>
</ul>
<pre>&lt;!DOCTYPE html&gt;
&lt;html lang="it"&gt;
  &lt;head&gt;
    &lt;meta charset="utf-8"&gt;
    &lt;title&gt;La mia pagina&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;h1&gt;Ciao!&lt;/h1&gt;
    &lt;p&gt;Il mio primo paragrafo.&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre>"""),
        ("Link, immagini e media", [3], range(6, 11), """
<ul>
<li>Link: <code>&lt;a href="https://…"&gt;testo&lt;/a&gt;</code>; <code>target="_blank"</code> apre una nuova scheda; <code>href="#sezione"</code> salta a un <code>id</code> della pagina; <code>mailto:</code> per le email.</li>
<li>Immagini: <code>&lt;img src="foto.jpg" alt="descrizione"&gt;</code>. L'<code>alt</code> è obbligatorio: lo legge chi non vede l'immagine.</li>
<li><code>&lt;audio controls&gt;</code> e <code>&lt;video controls&gt;</code> con uno o più <code>&lt;source&gt;</code>.</li>
<li>Percorsi relativi (<code>img/foto.jpg</code>) e assoluti (<code>https://…</code>).</li>
</ul>"""),
        ("Testo, span e div", [2, 6], range(11, 13), """
<ul>
<li>Formattazione con significato: <code>&lt;strong&gt;</code> (importante), <code>&lt;em&gt;</code> (enfasi), <code>&lt;mark&gt;</code>, <code>&lt;sub&gt;</code>, <code>&lt;sup&gt;</code>, <code>&lt;code&gt;</code>.</li>
<li><code>&lt;span&gt;</code> è un contenitore <b>in linea</b> (dentro una frase), <code>&lt;div&gt;</code> un contenitore <b>a blocco</b> (va a capo e prende tutta la larghezza). Da soli non cambiano l'aspetto: servono per il CSS.</li>
<li><code>class</code> (anche su più elementi) e <code>id</code> (unico nella pagina) danno un nome agli elementi.</li>
</ul>"""),
        ("Liste e tabelle", [4], range(13, 15), """
<ul>
<li><code>&lt;ul&gt;</code> lista puntata, <code>&lt;ol&gt;</code> numerata (<code>start</code>, <code>type</code>, <code>reversed</code>), ogni voce in <code>&lt;li&gt;</code>; <code>&lt;dl&gt;</code> con <code>&lt;dt&gt;</code> e <code>&lt;dd&gt;</code> per le definizioni.</li>
<li>Tabelle: <code>&lt;table&gt;</code>, righe <code>&lt;tr&gt;</code>, intestazioni <code>&lt;th&gt;</code>, celle <code>&lt;td&gt;</code>; meglio con <code>&lt;thead&gt;</code> e <code>&lt;tbody&gt;</code>. <code>colspan</code> e <code>rowspan</code> uniscono celle.</li>
</ul>"""),
        ("Bottoni e form", [5], range(15, 17), """
<ul>
<li><code>&lt;form action="…" method="post"&gt;</code> raccoglie i campi; ogni campo ha un <code>name</code>.</li>
<li><code>&lt;label for="email"&gt;</code> collegata a <code>&lt;input id="email" type="email"&gt;</code>: cliccando l'etichetta si va nel campo.</li>
<li>Tipi di input: <code>text</code>, <code>email</code>, <code>password</code>, <code>number</code> (con <code>min</code>, <code>max</code>), <code>date</code>, <code>checkbox</code>, <code>radio</code> (stesso <code>name</code> per il gruppo), <code>submit</code>.</li>
<li>Poi <code>&lt;select&gt;</code> con <code>&lt;option&gt;</code>, <code>&lt;textarea&gt;</code>, e gli attributi <code>required</code>, <code>placeholder</code>, <code>maxlength</code>, <code>pattern</code>.</li>
</ul>"""),
        ("La struttura semantica", [6], range(17, 18), """
<ul>
<li>Tag che dicono che cosa contengono: <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, <code>&lt;footer&gt;</code>.</li>
<li>Si vedono come dei <code>div</code>, ma aiutano i lettori di schermo e i motori di ricerca.</li>
</ul>"""),
        ("CSS: selettori, colori e font", [7, 8], range(18, 21), """
<ul>
<li>Tre modi: attributo <code>style</code>, tag <code>&lt;style&gt;</code> nella <code>head</code> (quello che usano gli esercizi), file esterno con <code>&lt;link rel="stylesheet"&gt;</code>.</li>
<li>Una regola: <code>selettore { proprietà: valore; }</code>. Selettori: tag (<code>p</code>), classe (<code>.nota</code>), id (<code>#titolo</code>), più selettori separati da virgola.</li>
<li>Quando due regole si contraddicono vince la più <b>specifica</b> (id &gt; classe &gt; tag), a parità l'ultima scritta.</li>
<li>Colori: nomi (<code>red</code>), esadecimali (<code>#ff0000</code>), <code>rgb(255, 0, 0)</code>, <code>hsl()</code>.</li>
<li>Testo: <code>font-family</code> con un'alternativa generica (<code>Arial, sans-serif</code>), <code>font-size</code>, <code>font-weight</code>, <code>font-style</code>, <code>text-align</code>, <code>text-decoration</code>, <code>line-height</code>.</li>
</ul>"""),
        ("Il box model", [9], range(21, 24), """
<ul>
<li>Ogni elemento è una scatola: <b>contenuto</b>, <code>padding</code> (spazio interno), <code>border</code>, <code>margin</code> (spazio esterno).</li>
<li><code>border: 2px solid black;</code>, <code>border-radius</code> per gli angoli arrotondati, <code>box-shadow</code> e <code>text-shadow</code> per le ombre.</li>
<li>Quattro valori vanno in senso orario dall'alto: <code>margin: 10px 20px 10px 20px;</code>; due valori: verticale e orizzontale. <code>margin: 0 auto</code> centra un blocco con una larghezza.</li>
<li><code>box-sizing: border-box</code> fa contare padding e bordo dentro <code>width</code>.</li>
</ul>"""),
        ("Display, dimensioni e posizione", [10], range(24, 30), """
<ul>
<li><code>display</code>: <code>block</code>, <code>inline</code>, <code>inline-block</code>, <code>none</code> (nasconde), <code>flex</code>, <code>grid</code>.</li>
<li><code>width</code>/<code>height</code> in <code>px</code>, <code>%</code>, <code>em</code>, <code>rem</code>, <code>vw</code>/<code>vh</code>; <code>max-width</code> per non uscire dallo schermo.</li>
<li><code>position</code>: <code>static</code> (normale), <code>relative</code> (spostato rispetto a dove sarebbe), <code>absolute</code> (rispetto al primo antenato posizionato), <code>fixed</code> (rispetto alla finestra), <code>sticky</code>. Con <code>top</code>, <code>left</code>, <code>z-index</code>.</li>
<li><code>overflow: hidden | scroll | auto</code> per il contenuto che non ci sta; <code>float</code> per far scorrere il testo intorno a un'immagine.</li>
<li><code>background-image</code>, <code>background-size: cover</code>, <code>background-position</code>.</li>
</ul>"""),
        ("Selettori avanzati e pseudo-classi", [7, 12], range(30, 33), """
<ul>
<li>Combinatori: discendente (<code>nav a</code>), figlio diretto (<code>ul &gt; li</code>), fratello adiacente (<code>h2 + p</code>), fratelli successivi (<code>h2 ~ p</code>).</li>
<li>Pseudo-classi: <code>:hover</code>, <code>:active</code>, <code>:focus</code>, <code>:visited</code>, <code>:first-child</code>, <code>:last-child</code>, <code>:nth-child(2n)</code> (righe alterne).</li>
<li>Pseudo-elementi: <code>::before</code> e <code>::after</code> (con <code>content</code>), <code>::first-letter</code>, <code>::first-line</code>, <code>::selection</code>.</li>
</ul>"""),
        ("Componenti di un sito", [13], range(33, 39), """
<ul>
<li>Paginazione, menu a tendina, barra di navigazione, layout con header, nav, main, aside e footer, galleria di immagini: i progetti di Bro Code mettono insieme tutto quello visto prima.</li>
<li>Le icone si inseriscono come font di icone (Font Awesome) o come SVG.</li>
<li>CS50 (lezione 8) usa Bootstrap per avere componenti già pronti; negli esercizi del sito il CSS lo scrivi tu.</li>
</ul>"""),
        ("Flexbox", [11], range(39, 40), """
<ul>
<li>Sul contenitore: <code>display: flex</code>. Gli elementi figli si dispongono in riga (<code>flex-direction: row</code>) o in colonna (<code>column</code>).</li>
<li><code>justify-content</code> allinea sull'asse principale (<code>center</code>, <code>space-between</code>, <code>space-around</code>, <code>flex-end</code>), <code>align-items</code> sull'altro asse.</li>
<li><code>flex-wrap: wrap</code> per andare a capo, <code>gap</code> per lo spazio fra gli elementi, <code>flex: 1</code> sui figli per dividersi lo spazio.</li>
</ul>"""),
        ("Trasformazioni e animazioni", [12], range(40, 42), """
<ul>
<li><code>transform: translate(…) rotate(45deg) scale(1.2)</code> sposta, ruota e ingrandisce senza cambiare il layout.</li>
<li><code>transition: transform 0.3s ease</code> anima il passaggio tra due stati (per esempio al <code>:hover</code>).</li>
<li><code>@keyframes nome { from { … } to { … } }</code> e <code>animation: nome 2s infinite</code> per le animazioni vere e proprie.</li>
</ul>"""),
        ("Approfondimento: HTML accessibile", [2, 5, 6], [], """
<p>Appunti scritti seguendo MDN Web Docs: <a href="https://developer.mozilla.org/en-US/docs/Web/HTML" target="_blank" rel="noopener">HTML</a> e la sezione Accessibility di Learn web development.</p>
<ul>
<li>Scegli l'elemento per il significato, non per l'aspetto: un <code>button</code> funziona da tastiera, un <code>div</code> no. Prima regola di ARIA: se c'è un elemento adatto, usa quello.</li>
<li>Titoli in ordine, senza saltare livelli. Una regione <code>main</code> per pagina, <code>nav</code> con <code>aria-label</code> se ce n'è più di uno, e un link per saltare il menu.</li>
<li>Ogni campo ha un <code>label</code> collegato; le scelte collegate stanno in <code>fieldset</code> con <code>legend</code>. <code>placeholder</code> non sostituisce il label.</li>
<li><code>alt</code> descrive l'immagine; se è decorativa, <code>alt=""</code>. Le tabelle usano <code>caption</code> e <code>th scope</code>.</li>
<li>Elementi utili: <code>details</code> e <code>summary</code>, <code>dialog</code>, <code>figure</code>, <code>time</code>, <code>mark</code>, <code>abbr</code>, <code>dl</code>, <code>progress</code>, <code>meter</code>, <code>datalist</code>, <code>template</code>.</li>
<li>Immagini responsive: <code>srcset</code> e <code>sizes</code> fanno scegliere al browser, <code>picture</code> impone il caso. <code>loading="lazy"</code> rimanda il caricamento. <code>meta viewport</code> è necessario sui telefoni.</li>
<li>La validazione con <code>required</code>, <code>pattern</code>, <code>min</code>, <code>max</code> aiuta chi compila, ma il server deve ricontrollare.</li>
</ul>
<pre>&lt;details&gt;
  &lt;summary&gt;Risposta&lt;/summary&gt;
  &lt;p&gt;Il testo nascosto.&lt;/p&gt;
&lt;/details&gt;</pre>"""),
        ("Approfondimento: grid, variabili e responsive", [7, 9, 10, 11, 12], [], """
<p>Appunti scritti seguendo MDN Web Docs: <a href="https://developer.mozilla.org/en-US/docs/Web/CSS" target="_blank" rel="noopener">CSS</a> e la sezione CSS layout di Learn web development.</p>
<ul>
<li><b>Grid</b> lavora su righe e colonne, Flexbox su una dimensione. <code>fr</code> è una frazione dello spazio libero; <code>repeat(auto-fit, minmax(200px, 1fr))</code> crea una griglia responsive senza media query. <code>grid-column: span 2</code> e <code>grid-template-areas</code> posizionano gli elementi.</li>
<li><b>Variabili</b>: <code>--tema: red</code> in <code>:root</code>, poi <code>var(--tema, blue)</code>. Si ereditano e si possono ridefinire in un punto dell'albero.</li>
<li><b>Mobile first</b>: lo stile di base è per gli schermi piccoli, e con <code>@media (min-width: …)</code> si aggiunge. Il punto di rottura lo decide il contenuto, non un modello di telefono.</li>
<li>Unità: <code>rem</code> dipende dal font di <code>html</code>, <code>em</code> dall'elemento, <code>vw</code> e <code>vh</code> dalla finestra. <code>calc()</code> mescola le unità, <code>clamp(min, ideale, max)</code> fissa i limiti.</li>
<li><code>position: sticky</code> resta nel flusso fino alla soglia. <code>z-index</code> vale sugli elementi posizionati e sui figli di flex e grid.</li>
<li>Anima <code>transform</code> e <code>opacity</code>, che non ricalcolano il layout. Rispetta <code>prefers-reduced-motion</code>, non togliere l'indicatore del fuoco, e tieni un contrasto di almeno 4,5:1.</li>
</ul>
<pre>.griglia {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}</pre>"""),
    ],
)


# ---------------------------------------------------------------------------- JavaScript
JS = dict(
    video="media/js/corso.mp4", subs="media/js/corso.en.vtt", poster="media/js/poster.jpg", durata=43200,
    titolo='Bro Code, "JavaScript Full Course" (12 ore)',
    lezioni=[
        (0, "Introduzione a JavaScript", "lezione"), (752, "Variabili", "lezione"), (1520, "Operatori aritmetici", "lezione"),
        (2027, "Input dell'utente", "lezione"), (2349, "Conversione di tipo", "lezione"), (2688, "Costanti", "lezione"),
        (3150, "Contatore", "progetto"), (3706, "L'oggetto Math", "lezione"), (4043, "Numeri casuali", "progetto"),
        (4559, "if", "lezione"), (5516, "La proprietà checked", "lezione"), (6123, "Operatore ternario", "lezione"),
        (6529, "switch", "lezione"), (6933, "Metodi delle stringhe", "lezione"), (7415, "Tagliare le stringhe (slice)", "lezione"),
        (7896, "Metodi in catena", "lezione"), (8223, "Operatori logici", "lezione"), (8564, "Uguaglianza stretta", "lezione"),
        (8801, "Ciclo while", "lezione"), (9293, "Ciclo for", "lezione"), (9637, "Indovina il numero", "progetto"),
        (10171, "Funzioni", "lezione"), (10904, "Visibilità delle variabili (scope)", "lezione"), (11230, "Convertitore di temperatura", "progetto"),
        (12208, "Array", "lezione"), (12693, "Operatore spread", "lezione"), (12987, "Parametri rest", "lezione"),
        (13472, "Lancio dei dadi", "progetto"), (14324, "Generatore di password", "progetto"), (15049, "Callback", "lezione"),
        (15485, "forEach()", "lezione"), (15967, "map()", "lezione"), (16388, "filter()", "lezione"), (16777, "reduce()", "lezione"),
        (17107, "Espressioni di funzione", "lezione"), (17559, "Funzioni freccia", "lezione"), (18040, "Oggetti", "lezione"),
        (18460, "Che cos'è this", "lezione"), (18727, "Costruttori", "lezione"), (19058, "Classi", "lezione"), (19427, "static", "lezione"),
        (19910, "Ereditarietà", "lezione"), (20333, "super", "lezione"), (20894, "Getter e setter", "lezione"), (21688, "Destrutturazione", "lezione"),
        (22208, "Oggetti annidati", "lezione"), (22761, "Array di oggetti", "lezione"), (23361, "Ordinare (sort)", "lezione"),
        (23763, "Mescolare un array", "lezione"), (24008, "Date", "lezione"), (24489, "Closure", "lezione"), (25147, "setTimeout()", "lezione"),
        (25520, "Orologio digitale", "progetto"), (26167, "Cronometro", "progetto"), (27252, "Moduli ES6", "lezione"),
        (27617, "Codice asincrono", "lezione"), (27904, "Gestione degli errori", "lezione"), (28446, "Calcolatrice", "progetto"),
        (29366, "Che cos'è il DOM", "lezione"), (29666, "Selettori di elementi", "lezione"), (30724, "Navigare il DOM", "lezione"),
        (31651, "Aggiungere e cambiare l'HTML", "lezione"), (32583, "Eventi del mouse", "lezione"), (33213, "Eventi della tastiera", "lezione"),
        (33889, "Nascondere e mostrare", "lezione"), (34200, "NodeList", "lezione"), (35001, "classList", "lezione"),
        (35960, "Sasso, carta, forbici", "progetto"), (37094, "Galleria di immagini", "progetto"), (38043, "Callback hell", "lezione"),
        (38390, "Promise", "lezione"), (39144, "async e await", "lezione"), (39420, "File JSON", "lezione"), (40027, "Dati da un'API (fetch)", "lezione"),
        (40882, "App del meteo", "progetto"),
    ],
    moduli=[
        ("Primi passi: variabili e input", [1], [0, 1, 3, 4, 5], """
<ul>
<li>JavaScript nasce per il browser: ogni pagina può eseguire script (MDN, <i>JavaScript first steps</i>). Qui il tuo codice gira in una zona separata del sito, e <code>console.log()</code> scrive nel terminale.</li>
<li><code>let</code> dichiara una variabile che può cambiare, <code>const</code> una che non si riassegna. Evita <code>var</code>: ha regole di visibilità più vecchie e confuse.</li>
<li><code>prompt()</code> restituisce <b>sempre una stringa</b> (o <code>null</code> se si annulla). Per fare i conti serve <code>Number()</code>: <code>"3" + 4</code> fa <code>"34"</code>.</li>
<li><code>Number("ciao")</code> dà <code>NaN</code>. Controlla con <code>Number.isNaN(x)</code>: <code>NaN === NaN</code> è falso.</li>
<li>I <i>template literal</i>, fra apici inversi, inseriscono i valori nel testo: <code>`Ciao ${nome}`</code>.</li>
</ul>
<pre>const nome = prompt("Come ti chiami?");
const anni = Number(prompt("Quanti anni hai?"));
console.log(`${nome} tra dieci anni avrà ${anni + 10} anni`);</pre>"""),
        ("Operatori, Math e numeri casuali", [2], [2, 6, 7, 8], """
<ul>
<li>Operatori: <code>+ - * /</code>, il resto <code>%</code>, la potenza <code>**</code>. A differenza del C, <code>7 / 2</code> vale <b>3.5</b>: per la parte intera usa <code>Math.floor</code> o <code>Math.trunc</code>.</li>
<li><code>x++</code> vale x prima dell'incremento, <code>++x</code> dopo. <code>x += 3</code> è <code>x = x + 3</code>.</li>
<li><code>Math</code>: <code>round</code>, <code>floor</code>, <code>ceil</code>, <code>trunc</code>, <code>abs</code>, <code>sqrt</code>, <code>pow</code>, <code>max</code>, <code>min</code>, <code>PI</code>.</li>
<li>I numeri sono a virgola mobile: <code>0.1 + 0.2</code> non fa esattamente 0.3. Per mostrare i decimali c'è <code>x.toFixed(2)</code>, che restituisce una <b>stringa</b>.</li>
<li>Numero casuale fra min e max, estremi compresi: <code>Math.floor(Math.random() * (max - min + 1)) + min</code>.</li>
</ul>
<pre>const secondi = Number(prompt("Secondi:"));
const minuti = Math.floor(secondi / 60);
console.log(`${minuti} min e ${secondi % 60} s`);</pre>"""),
        ("Decisioni", [3], [9, 10, 11, 12, 16, 17], """
<ul>
<li><code>if</code>, <code>else if</code>, <code>else</code>: si esegue solo il primo ramo vero.</li>
<li>Usa sempre <code>===</code> e <code>!==</code>: confrontano anche il tipo. <code>"5" == 5</code> è vero, <code>"5" === 5</code> è falso.</li>
<li>Valori "falsy": <code>false</code>, <code>0</code>, <code>""</code>, <code>null</code>, <code>undefined</code>, <code>NaN</code>. Tutto il resto, anche <code>[]</code> e <code>"0"</code>, conta come vero.</li>
<li><code>&amp;&amp;</code>, <code>||</code>, <code>!</code> si fermano appena conoscono il risultato e restituiscono uno degli operandi. Con <code>??</code> scegli un valore predefinito solo se l'altro è <code>null</code> o <code>undefined</code>.</li>
<li>Il ternario: <code>const tipo = eta &gt;= 18 ? "adulto" : "minore";</code>. In <code>switch</code> il confronto è stretto e senza <code>break</code> si prosegue nel caso dopo.</li>
<li>Nelle pagine, <code>casella.checked</code> dice se una checkbox è spuntata.</li>
</ul>
<pre>const voto = Number(prompt("Voto:"));
if (voto &gt;= 9) console.log("ottimo");
else if (voto &gt;= 6) console.log("sufficiente");
else console.log("insufficiente");</pre>"""),
        ("Stringhe", [4], [13, 14, 15], """
<ul>
<li>Le stringhe non si modificano: ogni metodo ne restituisce una nuova. <code>s.toUpperCase();</code> da solo non cambia <code>s</code>.</li>
<li>Metodi utili: <code>length</code>, <code>charAt</code>, <code>indexOf</code>, <code>lastIndexOf</code>, <code>includes</code>, <code>startsWith</code>, <code>endsWith</code>, <code>trim</code>, <code>repeat</code>, <code>padStart</code>, <code>replaceAll</code>, <code>split</code>.</li>
<li><code>s.slice(a, b)</code> va da a a b escluso; con un numero negativo si conta dalla fine: <code>s.slice(-3)</code>.</li>
<li>I metodi si concatenano: ognuno lavora sul risultato del precedente.</li>
</ul>
<pre>const nome = prompt("Nome:").trim();
const bello = nome.charAt(0).toUpperCase() + nome.slice(1).toLowerCase();
console.log(bello);</pre>"""),
        ("Cicli", [5], [18, 19, 20], """
<ul>
<li><code>while (cond)</code> ripete finché la condizione è vera; <code>do { } while (cond)</code> esegue almeno una volta.</li>
<li><code>for (let i = 0; i &lt; n; i++)</code>: partenza, condizione controllata prima di ogni giro, passo alla fine.</li>
<li><code>break</code> esce dal ciclo, <code>continue</code> passa al giro dopo.</li>
<li><code>for...of</code> scorre i valori di array e stringhe; <code>for...in</code> scorre le chiavi di un oggetto.</li>
</ul>
<pre>const n = Number(prompt("Quanti?"));
let somma = 0;
for (let i = 1; i &lt;= n; i++) somma += i;
console.log(somma);</pre>"""),
        ("Funzioni e scope", [6], [21, 22, 23], """
<ul>
<li>Una funzione si dichiara con <code>function nome(a, b) { return ...; }</code>. Senza <code>return</code> restituisce <code>undefined</code>.</li>
<li>Stampare e restituire sono cose diverse: chi chiama può riusare solo ciò che esce con <code>return</code>.</li>
<li>I parametri possono avere un valore predefinito: <code>function saluta(nome = "ospite")</code>.</li>
<li><code>let</code> e <code>const</code> vivono nel blocco <code>{ }</code> in cui sono dichiarate. Una variabile locale con lo stesso nome nasconde quella esterna.</li>
<li>Le dichiarazioni <code>function</code> si possono chiamare anche prima della riga in cui sono scritte (<i>hoisting</i>).</li>
</ul>
<pre>function toFahrenheit(c) {
    return c * 9 / 5 + 32;
}
console.log(toFahrenheit(20));</pre>"""),
        ("Array", [7], [24, 25, 26, 27, 28], """
<ul>
<li>Un array è una lista ordinata: <code>a[0]</code> è il primo, <code>a.length</code> quanti sono, <code>a[a.length - 1]</code> o <code>a.at(-1)</code> l'ultimo.</li>
<li>Modificano l'array: <code>push</code>, <code>pop</code>, <code>unshift</code>, <code>shift</code>, <code>splice</code>, <code>sort</code>, <code>reverse</code>. Ne creano uno nuovo: <code>slice</code>, <code>concat</code>, <code>map</code>, <code>filter</code>.</li>
<li>Lo <b>spread</b> <code>...a</code> apre l'array: <code>Math.max(...a)</code>, <code>[...a, ...b]</code>. I parametri <b>rest</b> <code>function f(...xs)</code> raccolgono gli argomenti in un array.</li>
<li><code>const</code> non vieta di cambiare il contenuto: vieta solo di riassegnare la variabile.</li>
<li>Copiare con <code>b = a</code> non copia: i due nomi indicano lo stesso array. Per una copia: <code>[...a]</code>.</li>
</ul>
<pre>const voti = [7, 9, 6];
voti.push(8);
console.log(Math.max(...voti), voti.length);</pre>"""),
        ("Callback, forEach, map, filter, reduce", [8], [29, 30, 31, 32, 33, 34, 35], """
<ul>
<li>Le funzioni sono valori: si salvano in variabili e si passano ad altre funzioni. Una funzione passata così si chiama <b>callback</b>.</li>
<li>Funzione freccia: <code>const doppio = x =&gt; x * 2;</code>. Con le graffe serve <code>return</code>.</li>
<li><code>forEach</code> fa qualcosa per ogni elemento e non restituisce nulla; <code>map</code> trasforma; <code>filter</code> tiene chi passa il test; <code>reduce</code> riduce tutto a un valore.</li>
<li>Passa sempre il valore iniziale a <code>reduce</code>: <code>a.reduce((tot, x) =&gt; tot + x, 0)</code>.</li>
<li>Altri utili: <code>find</code>, <code>findIndex</code>, <code>some</code>, <code>every</code>, <code>includes</code>.</li>
</ul>
<pre>const prezzi = [10, 25, 40];
const scontati = prezzi.filter(p =&gt; p &gt; 15).map(p =&gt; p * 0.9);
console.log(scontati.reduce((t, p) =&gt; t + p, 0));</pre>"""),
        ("Oggetti e classi", [9], [36, 37, 38, 39, 40, 41, 42, 43], """
<ul>
<li>Un oggetto raccoglie coppie chiave e valore: <code>p.nome</code>, oppure <code>p[chiave]</code> se la chiave è in una variabile.</li>
<li>Dentro un metodo, <code>this</code> è l'oggetto su cui è chiamato. Le funzioni freccia non hanno un <code>this</code> proprio: non usarle come metodi.</li>
<li><code>class</code> con <code>constructor</code> crea oggetti dello stesso tipo, con <code>new</code>. <code>static</code> appartiene alla classe, non ai singoli oggetti.</li>
<li><code>extends</code> eredita. In una sottoclasse il costruttore deve chiamare <code>super(...)</code> prima di usare <code>this</code>.</li>
<li><code>get</code> e <code>set</code> fanno sembrare una proprietà ciò che in realtà è un metodo, utile per controllare i valori.</li>
</ul>
<pre>class Conto {
    constructor(saldo) { this.saldo = saldo; }
    versa(x) { this.saldo += x; return this; }
}
console.log(new Conto(10).versa(5).saldo);</pre>"""),
        ("Destrutturazione, ordinamento e date", [10], [44, 45, 46, 47, 48, 49], """
<ul>
<li>La destrutturazione estrae più valori insieme: <code>const [a, b] = lista;</code>, <code>const { nome, eta = 18 } = persona;</code>. Scambio: <code>[a, b] = [b, a];</code>.</li>
<li><b>Attenzione:</b> <code>sort()</code> senza argomenti ordina come <b>testo</b>, e <code>[10, 9].sort()</code> resta <code>[10, 9]</code>. Per i numeri: <code>a.sort((x, y) =&gt; x - y)</code>. Per il testo: <code>localeCompare</code>.</li>
<li><code>sort</code> modifica l'array; se non vuoi, ordina una copia: <code>[...a].sort(...)</code>.</li>
<li>Mescolare bene si fa con l'algoritmo di Fisher-Yates, non con <code>sort(() =&gt; Math.random() - 0.5)</code>.</li>
<li>In <code>new Date(2025, 0, 31)</code> i mesi partono da <b>0</b>: gennaio è 0, dicembre è 11.</li>
</ul>
<pre>const persone = [{ nome: "Ada", eta: 36 }, { nome: "Teo", eta: 20 }];
const giovani = [...persone].sort((a, b) =&gt; a.eta - b.eta);
console.log(giovani[0].nome);</pre>"""),
        ("Closure, timer, moduli ed errori", [10], [50, 51, 52, 53, 54, 55, 56, 57], """
<ul>
<li>Una <b>closure</b> è una funzione che ricorda le variabili del posto in cui è nata: così si ottiene uno stato privato.</li>
<li><code>setTimeout(f, ms)</code> esegue dopo un'attesa, <code>setInterval(f, ms)</code> ripete. Si fermano con <code>clearTimeout</code> e <code>clearInterval</code>.</li>
<li>Il codice asincrono non blocca il resto: anche con 0 ms, <code>setTimeout</code> parte <b>dopo</b> tutto il codice normale.</li>
<li><code>try { } catch (e) { } finally { }</code> gestisce gli errori; <code>throw new Error("messaggio")</code> ne crea uno. <code>e.message</code> è il testo.</li>
<li>I moduli dividono il codice in file con <code>export</code> e <code>import</code>. Qui il codice sta in un solo file, quindi li vedi solo nel video e nei quiz.</li>
</ul>
<pre>function contatore() {
    let n = 0;
    return () =&gt; ++n;
}
const c = contatore();
c();
console.log(c()); // 2</pre>"""),
        ("Il DOM e gli eventi", [11], [58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68], """
<ul>
<li>Il DOM è la pagina vista come albero di oggetti (MDN, <i>Introduction to the DOM</i>; CS50x, lezione 8). Negli esercizi la pagina è già pronta in <code>index.html</code> e scrivi solo lo script.</li>
<li>Selezionare: <code>document.getElementById</code>, <code>querySelector</code>, <code>querySelectorAll</code>. L'ultima dà una NodeList: ha <code>forEach</code>, ma per <code>map</code> e <code>filter</code> serve <code>[...lista]</code>.</li>
<li>Cambiare: <code>textContent</code> per il testo, <code>style.color</code> per lo stile, <code>classList.add/remove/toggle/contains</code> per le classi. Evita <code>innerHTML</code> con testo scritto dall'utente.</li>
<li>Creare: <code>document.createElement("li")</code>, poi <code>lista.append(voce)</code>; <code>voce.remove()</code> lo toglie.</li>
<li>Eventi: <code>el.addEventListener("click", e =&gt; { ... })</code>; anche <code>mouseover</code>, <code>mouseout</code>, <code>keydown</code>, <code>input</code>, <code>change</code>. <code>e.key</code> è il tasto premuto, <code>e.target</code> l'elemento colpito.</li>
</ul>
<pre>const bottone = document.getElementById("piu");
let n = 0;
bottone.addEventListener("click", () =&gt; {
    n++;
    document.getElementById("conta").textContent = n;
});</pre>"""),
        ("Promise, async e fetch", [12], [69, 70, 71, 72, 73, 74], """
<ul>
<li>Una <b>Promise</b> è un risultato che arriverà: <code>new Promise((resolve, reject) =&gt; ...)</code>, poi <code>.then</code>, <code>.catch</code>, <code>.finally</code>.</li>
<li>Prima dei timer partono sempre le promesse già pronte: <code>then</code> viene prima di un <code>setTimeout</code> da 0 ms.</li>
<li><code>async</code> fa restituire una Promise alla funzione; <code>await</code> aspetta il risultato. Gli errori si gestiscono con <code>try/catch</code>.</li>
<li><code>JSON.stringify</code> trasforma un oggetto in testo, <code>JSON.parse</code> fa il contrario.</li>
<li><code>fetch(url)</code> fallisce solo se manca la rete: un 404 arriva normalmente. Controlla <code>r.ok</code>, poi leggi <code>await r.json()</code>.</li>
<li>Negli esercizi <code>fetch</code> è finto: gli indirizzi indicati nella consegna rispondono con dati fissi.</li>
</ul>
<pre>async function meteo(citta) {
    const r = await fetch(`/meteo/${citta}`);
    if (!r.ok) throw new Error("città sconosciuta");
    return (await r.json()).gradi;
}</pre>"""),
        ("Approfondimento: collezioni, oggetti e iteratori", [7, 8, 9], [], """
<p>Appunti scritti seguendo la <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide" target="_blank" rel="noopener">guida a JavaScript di MDN</a>.</p>
<ul>
<li><code>Map</code>: chiavi di qualsiasi tipo, <code>size</code>, ordine di inserimento. <code>Set</code>: valori senza doppioni. <code>WeakMap</code> non impedisce di liberare le chiavi, e non si può scorrere.</li>
<li><code>u?.a?.b</code> si ferma se trova <code>null</code> o <code>undefined</code>. <code>??</code> sceglie un valore solo in quei due casi. <code>??=</code>, <code>||=</code> e <code>&amp;&amp;=</code> assegnano solo se serve.</li>
<li><code>Object.entries</code> e <code>Object.fromEntries</code> trasformano un oggetto. Lo spread copia un livello, <code>structuredClone</code> tutto, tranne le funzioni. <code>Object.freeze</code> blocca solo il primo livello.</li>
<li>Non modificano l'array: <code>toSorted</code>, <code>toReversed</code>, <code>at</code>, <code>flat</code>, <code>flatMap</code>. <code>Array.from({ length: n }, f)</code> ne crea uno.</li>
<li>Una funzione <code>function*</code> si ferma a ogni <code>yield</code>. Un oggetto con <code>[Symbol.iterator]</code> si può usare in <code>for...of</code> e con lo spread.</li>
<li><code>this</code> dipende da come chiami la funzione; <code>call</code>, <code>apply</code> e <code>bind</code> lo impostano; le frecce non ne hanno uno proprio.</li>
</ul>
<pre>function* pari(n) {
    for (let i = 0; i &lt;= n; i += 2) yield i;
}
console.log([...pari(6)]);</pre>"""),
        ("Approfondimento: espressioni regolari", [4], [], """
<p>Appunti scritti seguendo <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions" target="_blank" rel="noopener">Regular expressions di MDN</a>.</p>
<ul>
<li>Si scrivono fra barre: <code>/\\d+/g</code>. <code>\\d</code> cifra, <code>\\w</code> lettera o cifra, <code>\\s</code> spazio, <code>^</code> inizio, <code>$</code> fine, <code>+</code> una o più volte, <code>{2}</code> esattamente due, <code>[a-z]</code> uno dell'elenco.</li>
<li>Flag: <code>g</code> tutte le comparse, <code>i</code> senza maiuscole, <code>m</code> multilinea.</li>
<li><code>test</code> dà un booleano; <code>match</code> un array, o <code>null</code> se non trova; <code>matchAll</code> le trova con i gruppi; <code>replace</code> sostituisce, con <code>$1</code> per i gruppi.</li>
<li>Con il flag <code>g</code>, <code>test</code> ricorda dove è arrivato, in <code>lastIndex</code>: ripetendolo può cambiare risultato.</li>
<li>I gruppi con il nome si leggono da <code>groups</code>: <code>/(?&lt;ore&gt;\\d+)/</code>.</li>
</ul>
<pre>"2025-03-09".replace(/(\\d{4})-(\\d{2})-(\\d{2})/, "$3/$2/$1"); // "09/03/2025"</pre>"""),
        ("Approfondimento: eventi e ciclo degli eventi", [11, 12], [], """
<p>Appunti scritti seguendo <a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling" target="_blank" rel="noopener">Event bubbling</a> e la guida alle Promise di MDN.</p>
<ul>
<li>Un evento parte dal bersaglio e risale i genitori (<i>bubbling</i>): <code>stopPropagation</code> lo ferma. <code>preventDefault</code> blocca invece l'azione del browser, come l'invio di un form.</li>
<li><b>Delega</b>: un solo gestore sul genitore, con <code>e.target.matches("button")</code> e <code>closest("li")</code>. Funziona anche per gli elementi aggiunti dopo.</li>
<li><code>e.target</code> è dove è nato l'evento, <code>e.currentTarget</code> chi ha il gestore. <code>dataset</code> legge gli attributi <code>data-*</code>.</li>
<li>Usa <code>textContent</code> per il testo dell'utente: <code>innerHTML</code> può eseguire codice. Uno script con <code>defer</code> parte dopo la costruzione della pagina.</li>
<li><b>Ciclo degli eventi</b>: prima il codice normale, poi tutte le microtask (<code>then</code>, <code>queueMicrotask</code>), poi un timer alla volta.</li>
<li><code>Promise.all</code> rifiuta al primo errore, <code>allSettled</code> aspetta tutte, <code>any</code> prende la prima che riesce, <code>race</code> la prima che finisce.</li>
</ul>
<pre>lista.addEventListener("click", e =&gt; {
    if (e.target.matches("button")) e.target.closest("li").remove();
});</pre>"""),
    ],
)


def scrivi(lingua, cfg):
    lez = cfg["lezioni"]
    keys = [hms(s) for s, _, _ in lez]
    out = [f"// PYTHONLE — il corso video di {lingua.upper()}: {cfg['titolo']}, diviso in lezioni e moduli.",
           "// Generato da tools/corsi_lingue.py — non modificare a mano.",
           "const VIDEO = " + json.dumps({"src": cfg["video"], "subs": cfg["subs"], "poster": cfg["poster"], "durata": cfg["durata"]}) + ";",
           "", "// [inizio, titolo, tipo] in ordine di tempo; ogni lezione finisce dove inizia la successiva",
           "const LEZIONI = ["]
    out += [f"  {json.dumps([k, t, tipo], ensure_ascii=False)}," for k, (_, t, tipo) in zip(keys, lez)]
    out += ["];", "", "const MODULI = ["]
    for i, (titolo, ch, idx, app) in enumerate(cfg["moduli"]):
        mod = {"id": f"m{i}", "titolo": titolo, "ch": ch, "lezioni": [keys[j] for j in idx], "appunti": app.strip()}
        out.append("  " + json.dumps(mod, ensure_ascii=False) + ",")
    out += ["];", "",
            'const hms = s => { const [h, m, x] = s.split(":").map(Number); return h * 3600 + m * 60 + x; };',
            'const fmtH = t => { t = Math.max(0, Math.floor(t)); return `${Math.floor(t / 3600)}:${String(Math.floor(t / 60) % 60).padStart(2, "0")}:${String(t % 60).padStart(2, "0")}`; };',
            "LEZIONI.forEach((l, i) => { l.start = hms(l[0]); l.end = i + 1 < LEZIONI.length ? hms(LEZIONI[i + 1][0]) : VIDEO.durata; });",
            "const LEZ = Object.fromEntries(LEZIONI.map(l => [l[0], l]));", ""]
    # tutte le lezioni stanno in un modulo, una volta sola
    usate = [j for _, _, idx, _ in cfg["moduli"] for j in idx]
    assert sorted(usate) == list(range(len(lez))), (lingua, sorted(set(range(len(lez))) - set(usate)))
    d = os.path.join(ROOT, "lingue", lingua)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "corso.js"), "w") as f:
        f.write("\n".join(out))
    print(lingua, len(lez), "lezioni,", len(cfg["moduli"]), "moduli")


if __name__ == "__main__":
    for nome, cfg in (("c", C), ("cpp", CPP), ("html", HTML), ("js", JS)):
        scrivi(nome, cfg)

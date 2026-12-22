// PYTHONLE — il corso video (Bro Code, "Python Full Course", 12 ore) organizzato a moduli,
// sul modello delle settimane di CS50P (Harvard): lezione video, appunti, problem set.
// Gli orari delle lezioni sono stati ricavati dai sottotitoli del video.
// Il video è diviso in un file per lezione (tools/dividi_video.py): il lettore li unisce, così il browser non carica 2,3 GB.
const VIDEO = { src: "media/corso.mp4", subs: "media/corso.it.vtt", durata: 43200,
  parti: { dir: "media/parti/", inizi: [0.0, 349.167, 970.117, 1275.483, 1958.117, 2280.1, 3106.317, 3606.4, 3951.233, 4199.8, 4438.283, 4887.067, 5223.083, 5709.4, 5948.233, 6395.3, 6720.067, 7133.733, 7588.833, 8249.017, 8583.217, 9488.567, 9925.933, 10434.267, 11008.017, 11493.4, 11986.517, 12256.283, 12757.9, 13326.8, 13932.55, 14570.433, 14936.55, 15340.2, 16233.533, 16629.15, 17160.483, 17777.233, 18133.267, 18533.267, 18862.433, 19416.433, 20315.85, 21530.133, 22046.667, 23551.233, 24291.083, 24786.917, 25203.583, 25686.917, 26474.0, 26958.867, 27215.45, 27573.267, 27980.067, 28794.033, 29256.25, 29701.6, 30050.267, 30464.567, 31296.633, 31716.083, 32089.7, 32701.783, 33225.767, 33739.1, 37315.383, 37968.05, 38918.55, 39969.217] } };

// [inizio, titolo, tipo] in ordine di tempo; ogni lezione finisce dove inizia la successiva
const LEZIONI = [
  ["0:00:00", "Introduzione e installazione (Python, VS Code)", "lezione"],
  ["0:05:49", "Variabili e tipi di dato", "lezione"],
  ["0:16:07", "Conversione di tipo (type casting)", "lezione"],
  ["0:21:14", "Input dell'utente", "lezione"],
  ["0:32:35", "Mad Libs", "progetto"],
  ["0:37:56", "Operatori aritmetici e funzioni matematiche", "lezione"],
  ["0:51:45", "if, elif, else", "lezione"],
  ["1:00:05", "Calcolatrice", "progetto"],
  ["1:05:51", "Convertitore di peso", "progetto"],
  ["1:09:59", "Convertitore di temperatura", "progetto"],
  ["1:13:57", "Operatori logici: and, or, not", "lezione"],
  ["1:21:27", "Espressioni condizionali", "lezione"],
  ["1:27:03", "Metodi delle stringhe", "lezione"],
  ["1:35:09", "Validare l'input", "esercizio"],
  ["1:39:07", "Indici e slicing delle stringhe", "lezione"],
  ["1:46:34", "Format specifiers", "lezione"],
  ["1:51:56", "Ciclo while", "lezione"],
  ["1:58:52", "Interesse composto", "progetto"],
  ["2:06:28", "Ciclo for", "lezione"],
  ["2:17:28", "Cicli annidati", "lezione"],
  ["2:23:02", "Liste, insiemi e tuple", "lezione"],
  ["2:38:07", "Carrello della spesa", "progetto"],
  ["2:45:23", "Liste 2D (tabelle)", "lezione"],
  ["2:53:53", "Quiz game", "progetto"],
  ["3:03:27", "Dizionari", "lezione"],
  ["3:11:32", "Bancone del cinema", "progetto"],
  ["3:19:45", "Numeri casuali (modulo random)", "lezione"],
  ["3:24:16", "Indovina il numero", "progetto"],
  ["3:32:37", "Sasso, carta, forbici", "progetto"],
  ["3:42:06", "Lancio dei dadi", "progetto"],
  ["3:52:11", "Funzioni", "lezione"],
  ["4:02:49", "Argomenti di default", "lezione"],
  ["4:08:56", "Argomenti con nome (keyword)", "lezione"],
  ["4:15:39", "Argomenti variabili: *args e **kwargs", "lezione"],
  ["4:30:33", "Iterabili", "lezione"],
  ["4:37:05", "Operatori in e not in", "lezione"],
  ["4:46:00", "List comprehension", "lezione"],
  ["4:56:16", "match / case", "lezione"],
  ["5:02:12", "Moduli", "lezione"],
  ["5:08:51", "Scope delle variabili", "lezione"],
  ["5:14:22", "if __name__ == '__main__'", "lezione"],
  ["5:23:35", "Programma bancario", "progetto"],
  ["5:38:32", "Slot machine", "progetto"],
  ["5:58:46", "Cifrario a sostituzione", "progetto"],
  ["6:07:26", "Impiccato", "progetto"],
  ["6:32:31", "Classi e oggetti", "lezione"],
  ["6:44:47", "Variabili di classe", "lezione"],
  ["6:53:06", "Ereditarietà", "lezione"],
  ["7:00:00", "Ereditarietà multipla e multilivello", "lezione"],
  ["7:08:04", "super()", "lezione"],
  ["7:21:10", "Polimorfismo e classi astratte", "lezione"],
  ["7:29:15", "Duck typing", "lezione"],
  ["7:33:34", "Metodi statici", "lezione"],
  ["7:39:31", "Metodi di classe", "lezione"],
  ["7:46:18", "Metodi magici (dunder)", "lezione"],
  ["7:59:51", "Il decoratore @property", "lezione"],
  ["8:07:35", "Decoratori", "lezione"],
  ["8:14:58", "Gestione delle eccezioni", "lezione"],
  ["8:20:47", "Controllare se un file esiste", "lezione"],
  ["8:27:44", "Scrivere file (txt, json, csv)", "lezione"],
  ["8:41:33", "Leggere file (txt, json, csv)", "lezione"],
  ["8:48:32", "Date e ore", "lezione"],
  ["8:54:47", "Sveglia", "progetto"],
  ["9:05:00", "Multithreading", "lezione"],
  ["9:13:45", "Usare un'API", "lezione"],
  ["9:22:19", "Interfacce grafiche con PyQt5", "lezione"],
  ["10:21:55", "Stili CSS in PyQt5", "lezione"],
  ["10:32:48", "Orologio digitale", "progetto"],
  ["10:48:38", "Cronometro", "progetto"],
  ["11:06:07", "App meteo (progetto finale)", "progetto"],
];

// Moduli (come le "settimane" di CS50P): lezioni del video, capitoli del libro, appunti
const MODULI = [
  { id: "m0", titolo: "Primi passi: variabili, input e numeri", ch: [2],
    lezioni: ["0:00:00", "0:05:49", "0:16:07", "0:21:14", "0:32:35", "0:37:56"],
    appunti: `
<ul>
<li>Una <b>variabile</b> è un nome che si riferisce a un valore: <code>eta = 21</code>. I tipi di base sono <code>str</code>, <code>int</code>, <code>float</code>, <code>bool</code>.</li>
<li><code>type(x)</code> dice il tipo; <code>int("42")</code>, <code>float("3.5")</code>, <code>str(7)</code>, <code>bool(0)</code> convertono (<i>type casting</i>).</li>
<li><code>input()</code> restituisce <b>sempre una stringa</b>: per fare i conti serve <code>int(input(...))</code>.</li>
<li>Operatori: <code>+ - * /</code> (la divisione dà sempre un float), <code>//</code> divisione intera, <code>%</code> resto, <code>**</code> potenza. <code>round</code>, <code>abs</code>, <code>max</code>, <code>min</code>, il modulo <code>math</code>.</li>
<li>Attenzione: <code>-7 // 2</code> vale <code>-4</code> (arrotonda verso il basso) e <code>0.1 + 0.2 != 0.3</code>.</li>
</ul>
<pre>prezzo = float(input("Prezzo: "))
quanti = int(input("Quanti: "))
print(f"Totale: {prezzo * quanti:.2f} €")</pre>
<p class="muted">Sul sito non c'è <code>input()</code> negli esercizi: i dati arrivano come <b>parametri</b> della funzione e il risultato si restituisce con <b>return</b>, come nelle prove di laboratorio.</p>` },
  { id: "m1", titolo: "Stringhe", ch: [2],
    lezioni: ["1:27:03", "1:35:09", "1:39:07", "1:46:34"],
    appunti: `
<ul>
<li>Indici da 0: <code>s[0]</code> il primo carattere, <code>s[-1]</code> l'ultimo. <b>Slicing</b> <code>s[inizio:fine:passo]</code>, con <code>fine</code> escluso: <code>s[::-1]</code> è la stringa al contrario.</li>
<li>Le stringhe sono <b>immutabili</b>: i metodi restituiscono stringhe nuove. <code>upper lower strip split join replace find count startswith isdigit isalpha</code>.</li>
<li><code>s.find(x)</code> restituisce -1 se non trova; <code>s.index(x)</code> invece solleva <code>ValueError</code>.</li>
<li><i>f-string</i> e format specifiers: <code>f"{x:.2f}"</code> due decimali, <code>f"{n:05d}"</code> zeri davanti, <code>f"{s:&gt;10}"</code> allineato a destra.</li>
</ul>
<pre>parola = "Colosseo"
print(parola[1:4], parola[::-1], parola.count("o"))   # olo oessoloC 3</pre>` },
  { id: "m2", titolo: "Condizioni", ch: [3],
    lezioni: ["0:51:45", "1:00:05", "1:05:51", "1:09:59", "1:13:57", "1:21:27", "4:56:16"],
    appunti: `
<ul>
<li><code>if</code> / <code>elif</code> / <code>else</code>: viene eseguito <b>solo il primo</b> ramo vero. Due <code>if</code> separati invece vengono controllati entrambi.</li>
<li>Confronti <code>== != &lt; &lt;= &gt; &gt;=</code>, anche concatenati: <code>0 &lt;= voto &lt;= 30</code>.</li>
<li><code>and</code>, <code>or</code>, <code>not</code> si fermano appena il risultato è deciso (cortocircuito) e restituiscono uno degli operandi: <code>0 or "ciao"</code> vale <code>"ciao"</code>.</li>
<li>Espressione condizionale su una riga: <code>x if condizione else y</code>.</li>
<li><code>match</code> / <code>case</code> confronta un valore con dei modelli; <code>case _:</code> è il caso "tutto il resto".</li>
</ul>
<pre>def giudizio(voto):
    if voto &lt; 18:
        return "insufficiente"
    elif voto &lt; 28:
        return "buono"
    return "ottimo"</pre>` },
  { id: "m3", titolo: "Cicli", ch: [4],
    lezioni: ["1:51:56", "1:58:52", "2:06:28", "2:17:28", "3:19:45", "3:24:16", "3:32:37"],
    appunti: `
<ul>
<li><code>while condizione:</code> ripete finché la condizione è vera: qualcosa nel corpo deve farla diventare falsa.</li>
<li><code>for x in sequenza:</code> scorre gli elementi; <code>range(inizio, fine, passo)</code> si ferma <b>prima</b> di <code>fine</code>.</li>
<li><code>break</code> esce dal ciclo, <code>continue</code> passa al giro successivo. L'<code>else</code> di un ciclo gira solo se non c'è stato <code>break</code>.</li>
<li>Schemi tipici: accumulatore (<code>somma += x</code>), contatore, massimo trovato finora, ricerca con uscita anticipata.</li>
<li>Il modulo <code>random</code>: <code>randint(a, b)</code> include entrambi gli estremi; <code>choice</code>, <code>shuffle</code>.</li>
</ul>
<pre>def somma_cifre(n):
    s = 0
    while n &gt; 0:
        s += n % 10
        n //= 10
    return s</pre>` },
  { id: "m4", titolo: "Liste, tuple e tabelle", ch: [6],
    lezioni: ["2:23:02", "2:38:07", "2:45:23", "2:53:53", "3:42:06", "4:30:33", "4:37:05", "4:46:00"],
    appunti: `
<ul>
<li>Liste (modificabili): <code>append insert pop remove sort reverse index count</code>. <code>sort()</code> e <code>append()</code> restituiscono <code>None</code>!</li>
<li><code>b = a</code> <b>non copia</b>: sono due nomi per la stessa lista. Copia con <code>a[:]</code> o <code>list(a)</code>.</li>
<li>Tuple: come le liste ma <b>immutabili</b>; <code>(5,)</code> è una tupla di un elemento. Spacchettamento: <code>a, b = b, a</code>.</li>
<li>Tabelle: liste di liste, <code>m[riga][colonna]</code>. Crea con <code>[[0] * c for _ in range(r)]</code>, mai <code>[[0] * c] * r</code> (righe condivise).</li>
<li><i>List comprehension</i>: <code>[x * x for x in l if x % 2 == 0]</code>. <code>in</code> / <code>not in</code> controllano l'appartenenza.</li>
<li>Non togliere elementi da una lista mentre la scorri con <code>for</code>: costruiscine una nuova.</li>
</ul>
<pre>def trasposta(m):
    return [[m[i][j] for i in range(len(m))] for j in range(len(m[0]))]</pre>` },
  { id: "m5", titolo: "Dizionari e insiemi", ch: [8],
    lezioni: ["3:03:27", "3:11:32"],
    appunti: `
<ul>
<li>Dizionario: coppie <b>chiave → valore</b>, si accede per chiave (non per posizione): <code>d[k]</code> dà <code>KeyError</code> se manca, <code>d.get(k, default)</code> no.</li>
<li><code>keys() values() items()</code>, <code>k in d</code> controlla le <b>chiavi</b>. Le chiavi devono essere immutabili (niente liste).</li>
<li>Contare: <code>d[x] = d.get(x, 0) + 1</code>. Raggruppare: <code>d.setdefault(k, []).append(x)</code>.</li>
<li>Insiemi: elementi unici e senza ordine (niente indici!). <code>add</code>, <code>|</code> unione, <code>&amp;</code> intersezione, <code>-</code> differenza, <code>^</code> differenza simmetrica, <code>&lt;=</code> sottoinsieme.</li>
<li><code>in</code> su un insieme o un dizionario costa O(1), su una lista O(n).</li>
</ul>
<pre>def frequenze(testo):
    d = {}
    for p in testo.lower().split():
        d[p] = d.get(p, 0) + 1
    return d</pre>
<p class="muted">Nel video gli insiemi sono spiegati nella lezione «Liste, insiemi e tuple» (2:23:02).</p>` },
  { id: "m6", titolo: "Funzioni", ch: [5],
    lezioni: ["3:52:11", "4:02:49", "4:08:56", "4:15:39", "5:02:12", "5:08:51", "5:14:22"],
    appunti: `
<ul>
<li><code>def nome(parametri):</code> … <code>return valore</code>. Senza <code>return</code> la funzione restituisce <code>None</code>. <b>print non è return</b>.</li>
<li>Parametri con default <code>def f(x, n=2)</code>, argomenti con nome <code>f(n=3, x=1)</code>, <code>*args</code> (tupla) e <code>**kwargs</code> (dizionario).</li>
<li>Default mutabili (<code>l=[]</code>) sono condivisi tra le chiamate: usa <code>None</code>.</li>
<li>Scope: le variabili assegnate dentro una funzione sono locali. <code>global</code>/<code>nonlocal</code> vanno usati con parsimonia.</li>
<li>Le funzioni sono valori: si passano ad altre funzioni (<code>sorted(l, key=len)</code>), si restituiscono, si scrivono con <code>lambda x: x * 2</code>.</li>
</ul>
<pre>def ex2():
    f = lambda c1, c2, c3, k: max(c1, c2, c3) &gt;= k
    g = lambda l: [s.upper() for s in l]
    return f, g</pre>
<p class="muted">Le lambda e le funzioni che restituiscono funzioni non hanno una lezione dedicata nel video, ma sono molto frequenti nelle prove: allenati con le «Coppie di lambda».</p>` },
  { id: "m7", titolo: "Progetti di ripasso", ch: [2, 3, 4, 5, 6, 8],
    lezioni: ["5:23:35", "5:38:32", "5:58:46", "6:07:26"],
    appunti: `
<p>Quattro programmi completi che mettono insieme tutto quello visto finora: funzioni, cicli, liste, dizionari, <code>random</code>. È il momento giusto per provare le sfide di livello <b>boss</b> dei capitoli 2–8: sono lunghe come un esercizio delle prove di laboratorio.</p>
<p>Consiglio di metodo: prima scrivi la firma e un paio di casi d'esempio, poi risolvi il caso semplice, prova con <b>▶ Esegui</b> e dal terminale, e solo alla fine pensa ai casi particolari (lista vuota, un solo elemento, valori ripetuti).</p>` },
  { id: "m8", titolo: "Oggetti e classi", ch: [9],
    lezioni: ["6:32:31", "6:44:47", "7:33:34", "7:39:31", "7:46:18", "7:59:51", "8:07:35"],
    appunti: `
<ul>
<li>Una <b>classe</b> descrive un tipo di oggetto; <code>__init__(self, …)</code> inizializza gli attributi dell'istanza (<code>self.x = x</code>).</li>
<li>Ogni metodo riceve <code>self</code> come primo parametro: <code>obj.m(3)</code> equivale a <code>Classe.m(obj, 3)</code>.</li>
<li>Attributi di classe (condivisi da tutte le istanze) contro attributi d'istanza.</li>
<li>Metodi magici: <code>__str__</code> (per <code>print</code>), <code>__repr__</code>, <code>__eq__</code>, <code>__lt__</code> (così funzionano <code>==</code>, <code>&lt;</code>, <code>sorted</code>), <code>__add__</code>, <code>__len__</code>.</li>
<li>Senza <code>__eq__</code>, due oggetti diversi non sono mai <code>==</code> anche se hanno gli stessi attributi.</li>
</ul>
<pre>class Conto:
    def __init__(self, saldo=0):
        self.saldo = saldo
    def deposita(self, x):
        self.saldo += x
    def __str__(self):
        return f"Conto con {self.saldo} €"</pre>` },
  { id: "m9", titolo: "Ereditarietà e polimorfismo", ch: [10],
    lezioni: ["6:53:06", "7:00:00", "7:08:04", "7:21:10", "7:29:15"],
    appunti: `
<ul>
<li><code>class Figlia(Madre):</code> eredita attributi e metodi; può <b>ridefinirne</b> alcuni (override).</li>
<li><code>super().__init__(…)</code> chiama il costruttore della superclasse: se lo dimentichi, gli attributi della madre non esistono.</li>
<li>Polimorfismo: lo stesso metodo (<code>area()</code>) si comporta diversamente a seconda della classe dell'oggetto. Dentro la superclasse, <code>self.metodo()</code> chiama la versione della sottoclasse.</li>
<li><code>isinstance(obj, Classe)</code> è vero anche per le istanze delle sottoclassi.</li>
</ul>
<pre>class Forma:
    def area(self):
        return 0

class Quadrato(Forma):
    def __init__(self, l):
        self.l = l
    def area(self):
        return self.l ** 2</pre>` },
  { id: "m10", titolo: "Eccezioni e file", ch: [7],
    lezioni: ["8:14:58", "8:20:47", "8:27:44", "8:41:33"],
    appunti: `
<ul>
<li><code>try</code> / <code>except Tipo</code> / <code>else</code> (se non ci sono errori) / <code>finally</code> (sempre). <code>raise ValueError("messaggio")</code> per segnalare un errore.</li>
<li>Eccezioni tipiche: <code>ValueError</code>, <code>TypeError</code>, <code>IndexError</code>, <code>KeyError</code>, <code>ZeroDivisionError</code>, <code>FileNotFoundError</code>.</li>
<li><code>with open(nome) as f:</code> chiude il file da solo. Modalità <code>'r'</code> lettura, <code>'w'</code> scrittura (cancella il contenuto!), <code>'a'</code> aggiunge in fondo.</li>
<li><code>f.read()</code> tutto il testo, <code>f.readlines()</code> righe <b>con</b> <code>'\\n'</code>, <code>f.read().splitlines()</code> righe senza. <code>split()</code> separa le parole.</li>
<li><code>f.write(s)</code> non aggiunge l'a capo: scrivilo tu.</li>
</ul>
<pre>def somma_file(nome):
    s = 0
    with open(nome) as f:
        for riga in f:
            try:
                s += int(riga)
            except ValueError:
                pass
    return s</pre>` },
  { id: "m11", titolo: "Ricorsione", ch: [11], lezioni: [],
    appunti: `
<p><b>Il video non tratta la ricorsione</b>: per questo modulo segui il capitolo 11 del libro di Horstmann.</p>
<ul>
<li>Una funzione ricorsiva ha un <b>caso base</b> (risposta immediata) e un <b>passo ricorsivo</b> che si richiama su un problema più piccolo.</li>
<li>Senza caso base raggiungibile: <code>RecursionError</code>.</li>
<li>Schemi: su numeri (<code>n-1</code>, <code>n//10</code>), su stringhe e liste (<code>s[1:]</code>), su strutture annidate (se è una lista, ricorri sugli elementi).</li>
<li>La ricorsione doppia ingenua (Fibonacci) ricalcola tante volte gli stessi valori.</li>
</ul>
<pre>def somma_cifre(n):
    if n &lt; 10:
        return n
    return n % 10 + somma_cifre(n // 10)</pre>` },
  { id: "m12", titolo: "Ordinamento, ricerca e complessità", ch: [12], lezioni: [],
    appunti: `
<p><b>Il video non tratta questi argomenti</b>: segui il capitolo 12 del libro.</p>
<ul>
<li>Ordinamento per selezione e per inserimento: O(n²). Merge sort: O(n log n) sempre.</li>
<li>Ricerca lineare O(n); ricerca <b>binaria</b> O(log n), ma solo su liste ordinate.</li>
<li><code>sorted(l, key=…, reverse=…)</code> restituisce una lista nuova ed è stabile; <code>l.sort()</code> ordina sul posto.</li>
<li>Complessità: cicli annidati su n → O(n²); dimezzare a ogni passo → O(log n); <code>in</code> su lista O(n), su insieme O(1).</li>
</ul>` },
  { id: "m13", titolo: "Oltre il programma: date, thread, API, interfacce grafiche", ch: [],
    lezioni: ["8:48:32", "8:54:47", "9:05:00", "9:13:45", "9:22:19", "10:21:55", "10:32:48", "10:48:38", "11:06:07"],
    appunti: `<p>L'ultima parte del video (da 8:48) tratta argomenti utili per progetti personali ma <b>non</b> necessari per gli esercizi del sito: date e ore, multithreading, richieste a un'API web, interfacce grafiche con PyQt5. Guardala quando hai finito il resto.</p>` },
  { id: "m14", titolo: "Approfondimento: formato ed espressioni regolari", ch: [2], lezioni: [],
    appunti: `
<p>Appunti scritti leggendo Deitel (capitolo 8) e il tutorial di Python.</p>
<ul>
<li>Dentro una f-string, dopo i due punti: riempimento e allineamento (<code>&lt;</code>, <code>&gt;</code>, <code>^</code>), larghezza, separatore, decimali, tipo. <code>f"{x:*&gt;10.2f}"</code> riempie di asterischi a sinistra.</li>
<li>Tipi utili: <code>d</code> intero, <code>f</code> decimali, <code>e</code> notazione scientifica, <code>%</code> percentuale, <code>b</code>, <code>o</code>, <code>x</code> per le basi. <code>{n:,}</code> mette il separatore delle migliaia.</li>
<li><code>partition</code> divide in tre pezzi e non fallisce mai; <code>find</code> dà -1 se non trova, mentre <code>index</code> solleva un errore.</li>
<li>I decimali in binario sono spesso approssimati: <code>round(2.675, 2)</code> dà 2.67. Non confrontare i float con <code>==</code>: usa <code>math.isclose</code>.</li>
<li><code>re</code>: <code>fullmatch</code> controlla tutta la stringa, <code>search</code> cerca in un punto qualsiasi, <code>findall</code> le trova tutte, <code>sub</code> sostituisce. Scrivi i modelli come stringhe grezze: <code>r"\\d+"</code>.</li>
<li>Nei modelli: <code>\\d</code> cifra, <code>\\w</code> lettera o cifra, <code>\\s</code> spazio, <code>+</code> una o più volte, <code>*</code> zero o più, <code>{5}</code> esattamente cinque, <code>( )</code> gruppo.</li>
</ul>
<pre>import re
re.sub(r"(\\d{4})-(\\d{2})-(\\d{2})", r"\\3/\\2/\\1", "2025-03-09")  # '09/03/2025'
print(f"{'pane':&lt;10}{1.5:&gt;8.2f}")                              # pane          1.50</pre>` },
  { id: "m15", titolo: "Approfondimento: funzioni, closure e generatori", ch: [5], lezioni: [],
    appunti: `
<p>Appunti scritti leggendo il tutorial di Python, Downey (capitoli 6 e 12) e Deitel (capitolo 4).</p>
<ul>
<li><code>def f(a, b=2, *resto, solo_nome=0, **altri)</code>: <code>*resto</code> raccoglie gli argomenti di posizione in una tupla, <code>**altri</code> quelli con il nome in un dizionario; ciò che viene dopo <code>*</code> si passa solo per nome.</li>
<li>Una chiamata può fare il contrario: <code>f(*lista, **diz)</code> apre una sequenza e un dizionario in argomenti.</li>
<li><b>Il default si crea una volta sola</b>, quando viene definita la funzione. Per questo si scrive <code>lista=None</code> e la lista si crea dentro.</li>
<li><b>Funzione pura</b>: non cambia niente e dipende solo dagli argomenti. <b>Modificatore</b>: cambia un oggetto ricevuto. Di solito un modificatore restituisce <code>None</code>, come <code>list.sort</code>.</li>
<li>Una <b>closure</b> ricorda le variabili del posto in cui è nata; per riassegnarle serve <code>nonlocal</code>. Le closure leggono il valore quando vengono chiamate, non quando vengono create.</li>
<li>Con <code>yield</code> la funzione diventa un generatore: si ferma a ogni valore e riparte al <code>next</code> successivo. Non occupa memoria per tutta la sequenza, e si percorre una volta sola.</li>
<li>Un <b>decoratore</b> riceve una funzione e ne restituisce un'altra: <code>@conta</code> equivale a <code>f = conta(f)</code>.</li>
<li>La memoizzazione salva i risultati già calcolati: <code>functools.lru_cache</code> la fa da solo.</li>
</ul>
<pre>def pari_fino(n):
    for i in range(0, n + 1, 2):
        yield i

print(sum(pari_fino(10)))  # 30</pre>` },
  { id: "m16", titolo: "Approfondimento: alias, copie, csv, json e pickle", ch: [6, 7], lezioni: [],
    appunti: `
<p>Appunti scritti leggendo Downey (capitoli 10 e 14), Deitel (capitoli 5 e 9) e il tutorial di Python.</p>
<ul>
<li><code>b = a</code> non copia: i due nomi sono <b>alias</b> dello stesso oggetto. Con una lista, una modifica si vede da tutti e due; con stringhe e numeri il problema non c'è, perché sono immutabili.</li>
<li>Una funzione riceve un riferimento: se modifica la lista, chi l'ha chiamata lo vede. Se la riassegna, cambia solo il suo nome locale.</li>
<li><code>list(a)</code>, <code>a[:]</code> e <code>copy.copy(a)</code> copiano un solo livello: le liste interne restano condivise. <code>copy.deepcopy</code> copia tutto. Per lo stesso motivo <code>[[0]] * 3</code> ripete tre volte la stessa lista.</li>
<li><code>collections.deque</code> per le code: <code>popleft</code> è O(1), <code>list.pop(0)</code> è O(n). Una lista va bene come pila, con <code>append</code> e <code>pop</code>.</li>
<li><code>csv.DictReader</code> legge ogni riga come dizionario, con le chiavi dalla prima riga; i valori restano stringhe.</li>
<li><code>json</code> è testo leggibile anche da altri linguaggi; <code>pickle</code> è binario e salva quasi tutti gli oggetti Python. <b>Non aprire con pickle file di cui non ti fidi</b>: possono eseguire codice.</li>
<li><code>try / except / else / finally</code>: l'<code>else</code> si esegue se non ci sono stati errori, <code>finally</code> sempre, anche dopo un <code>return</code>.</li>
</ul>
<pre>import copy
m = [[1, 2], [3]]
a = list(m)
b = copy.deepcopy(m)
m[0].append(9)
print(a[0], b[0])  # [1, 2, 9] [1, 2]</pre>` },
  { id: "m17", titolo: "Approfondimento: classi a fondo", ch: [9, 10], lezioni: [],
    appunti: `
<p>Appunti scritti leggendo Deitel (capitolo 10), Downey (capitoli 15-18), Horstmann e Necaise (capitoli 9 e 10).</p>
<ul>
<li><code>@property</code> fa leggere un metodo come un attributo; con <code>@x.setter</code> controlli anche l'assegnazione. Così puoi iniziare con un attributo semplice e aggiungere i controlli dopo, senza cambiare chi usa la classe.</li>
<li>Metodi speciali: <code>__str__</code> per <code>print</code>, <code>__repr__</code> per il debug, <code>__eq__</code> e <code>__lt__</code> per i confronti, <code>__add__</code> per <code>+</code>, <code>__len__</code>, <code>__getitem__</code>, <code>__contains__</code>, <code>__iter__</code> e <code>__next__</code> per comportarsi come una sequenza.</li>
<li><code>@classmethod</code> riceve la classe: si usa per i costruttori alternativi. <code>@staticmethod</code> non riceve niente: è una funzione messa nella classe per ordine.</li>
<li>Un attributo di classe è condiviso. Assegnarlo da un'istanza non lo cambia: crea un attributo di quell'istanza che lo nasconde.</li>
<li><code>@dataclass</code> scrive <code>__init__</code>, <code>__repr__</code> ed <code>__eq__</code>; <code>namedtuple</code> è una tupla con i campi che hanno un nome.</li>
<li><b>Polimorfismo</b>: <code>self</code> è l'oggetto vero, quindi anche un metodo ereditato chiama la versione della sottoclasse. Con il <i>duck typing</i> conta che il metodo esista, non la classe.</li>
<li>Eredita se A <b>è un</b> B; se A <b>ha un</b> B, metti un B dentro A (composizione).</li>
</ul>
<pre>class Conto:
    def __init__(self, saldo):
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo</pre>` },
  { id: "m18", titolo: "Approfondimento: capire e correggere gli errori", ch: [], lezioni: [],
    appunti: `
<p>Appunti scritti leggendo Downey (appendice sul debug e sezioni «Debug» di ogni capitolo) e Deitel (capitolo 11, sulla notazione O).</p>
<ul>
<li><b>Errore di sintassi</b>: il programma non parte. Python indica dove se n'è accorto, ma lo sbaglio può stare nella riga prima, per esempio una parentesi non chiusa.</li>
<li><b>Errore di runtime</b>: il programma si ferma. Leggi il traceback dal basso: l'ultima riga dice che cosa è successo, sopra c'è la catena delle chiamate.</li>
<li><b>Errore di semantica</b>: il programma gira e sbaglia il risultato. È il più difficile: parti dal caso più piccolo che sbaglia.</li>
<li>Come procedere: controlla valori e tipi con <code>print(f"{x=}")</code>; riduci l'input; cambia una cosa alla volta; scrivi un <code>assert</code> per ciò che deve essere sempre vero.</li>
<li>Sviluppa a piccoli passi: scrivi una funzione vuota, poi una riga alla volta, facendo girare il codice ogni volta.</li>
<li>Costi da ricordare: <code>l[i]</code> e <code>l.append</code> O(1); <code>x in lista</code>, <code>l.insert(0, x)</code> e <code>l.pop(0)</code> O(n); <code>x in insieme</code> e <code>d[k]</code> O(1) in media; <code>sorted</code> O(n log n).</li>
</ul>
<pre>def media(l):
    assert l, "lista vuota"
    return sum(l) / len(l)</pre>` },
];

const hms = s => { const [h, m, x] = s.split(":").map(Number); return h * 3600 + m * 60 + x; };
const fmtH = t => { t = Math.max(0, Math.floor(t)); return `${Math.floor(t / 3600)}:${String(Math.floor(t / 60) % 60).padStart(2, "0")}:${String(t % 60).padStart(2, "0")}`; };
LEZIONI.forEach((l, i) => { l.start = hms(l[0]); l.end = i + 1 < LEZIONI.length ? hms(LEZIONI[i + 1][0]) : VIDEO.durata; });
const LEZ = Object.fromEntries(LEZIONI.map(l => [l[0], l]));

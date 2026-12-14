# PYTHONLE — documentazione tecnica

Sfide di programmazione a tempo, con corso video, allenamento e prove. Cinque siti in uno, che si scelgono dal menu del logo in alto a sinistra:

| Sito | Linguaggio | Colore | Corso video | Fonti degli appunti |
|---|---|---|---|---|
| **Pythonle** | Python | Volt | Bro Code, *Python Full Course* | Horstmann e Necaise, Deitel, Downey, tutorial di Python, CS50P |
| **Chillle** | C | nero | Bro Code, *C Programming Full Course* | K. N. King, Harvard CS50x, lezioni 1–5 |
| **Cplusle** | C++ | blu | Bro Code, *C++ Full Course* | Scott Meyers, il corso C++ di freeCodeCamp |
| **Htmle** | HTML e CSS | rosso | Bro Code, *HTML & CSS Full Course* | MDN Web Docs, Harvard CS50x, lezione 8 |
| **Javale** | JavaScript | arancione, bianco e nero | Bro Code, *JavaScript Full Course* | MDN Web Docs, Harvard CS50x, lezione 8 |

Ogni sito ha i suoi esercizi (circa 1700), il suo corso e i suoi progressi: nel browser i dati degli altri linguaggi sono salvati con il prefisso del linguaggio. I video sono in `media/<lingua>/corso.mp4`, con i sottotitoli inglesi, e funzionano senza internet.

## Avvio

Il modo più semplice è l'icona **PYTHONLE** nel Dock (`~/Applications/PYTHONLE.app`). L'app esegue `avvia.sh`, che accende il server se non è già attivo e apre il sito nel browser. Se sposti questa cartella, l'app va aggiornata.

A mano:

```bash
cd ~/Desktop/PYTHONLE && python3 serve.py
```

Poi apri http://localhost:8778 (oppure `?lang=c`, `?lang=cpp`, `?lang=html`, `?lang=js` per aprire direttamente un altro sito). `serve.py` è un piccolo server che disattiva la cache, così il browser vede sempre i file aggiornati. La prima volta serve internet: Pyodide (Python nel browser) e l'editor Monaco vengono scaricati da CDN.

## Cosa c'è

- **Oggi**: saluto gigante con il fatto del giorno e due azioni, una riga di quattro numeri, la sfida del giorno su un campo Volt, anelli di avanzamento, prossima lezione, settimana e capitoli.
- **Allenamento**: 1620 sfide, filtrabili per capitolo, livello (facile, medio, difficile, boss), tipo e stato. In ogni esercizio di codice si scrive tutto da zero. I tipi:

  | Tipo | Quante | Cosa si fa |
  |---|---|---|
  | programma | 525 | un programma senza `def`: legge con `input()` (esempi del libro, progetti del video, file come nelle prove del prof) oppure trova i dati in variabili in cima al file, e stampa con `print()` |
  | funzione | 328 | scrivere una funzione che i test chiamano: nei capitoli su funzioni, classi e ricorsione, e dove il testo lo richiede |
  | che cosa stampa | 401 | leggere il codice e scrivere l'output a mano |
  | quiz | 366 | domanda a risposta multipla |

  Molti programmi "con i dati in variabili" sono ricavati dagli esercizi funzione (`tools/senza_def.py`): il corpo della funzione diventa il programma e ogni `return` diventa una `print`. Nei test le assegnazioni dei dati in cima al file vengono sostituite con i valori del test. I capitoli seguono *Concetti di informatica e fondamenti di Python* di Horstmann:

  | Cap. | Argomento |
  |---|---|
  | 2 | Numeri e stringhe |
  | 3 | Decisioni |
  | 4 | Cicli |
  | 5 | Funzioni |
  | 6 | Liste e tabelle |
  | 7 | File ed eccezioni |
  | 8 | Insiemi e dizionari |
  | 9 | Oggetti e classi |
  | 10 | Ereditarietà |
  | 11 | Ricorsione |
  | 12 | Ordinamento e ricerca |

  Ci sono anche le sfide extra.
- **Boss**: prove lunghe ricostruite dalle prove di laboratorio della cartella `Bottoni`, più alcune varianti nuove. I test danno gli stessi risultati di quelli ufficiali.
- **Esami Bottoni** (solo Python, scheda "Bottoni"): i 5 esami di laboratorio originali del prof. Bottoni (gennaio, febbraio, giugno, luglio, settembre 2023) con il testo dell'esame, i file di dati e i test ufficiali (`grade.py` e `testlib.py` eseguiti così come sono), più 38 domande dei quiz d'esame trascritte dalle foto. Niente varianti né esercizi mescolati. Si rigenera con `python3 tools/bottoni.py` (le domande sono in `tools/bottoni_quiz.py`).
- **Cose che il video non spiega**: `tools/novita.py` analizza la soluzione di ogni esercizio e scrive `novita.js`; nella consegna compare un riquadro con la spiegazione (split, sorted con key, lambda, ricorsione…). Questi esercizi non escono nella sfida del giorno e si nascondono con "Solo quello che ho già visto nel corso".
- **Prova a tempo**: un set di esercizi e domande con un tempo limite. Il codice vale in proporzione ai test passati.
- **Corso video**: il video `Corso Python con sottotitoli.mp4` (Bro Code, 12 ore) diviso in moduli sul modello delle settimane di CS50P. Ogni modulo ha le lezioni con l'orario d'inizio, gli appunti in italiano, un problem set e il collegamento ai capitoli del libro. Il sito ricorda fin dove sei arrivato. Il video è diviso in un file per lezione in `media/parti/` (con i sottotitoli di ogni parte), e il sito li mostra come un unico video; i sottotitoli completi sono in `media/corso.it.vtt`. Il video intero non serve al sito: per rifare le parti, mettilo in `media/corso.mp4` ed esegui `python3 tools/dividi_video.py`.
- **Editor**: Monaco (il motore di VS Code) con un tema synthwave.
  - Segnalazioni mentre scrivi, come in VS Code: pyflakes, incluso in `vendor/` con licenza MIT, più un'analisi in stile Pylance (`analisi.py`). Sono sottolineate nel codice e raccolte nel pannello PROBLEMI. L'analisi deduce il tipo delle variabili quando è certo e segnala:
    - operazioni impossibili: `str + int`, `len(5)`, attributi inesistenti come `lista.add`, indici non interi;
    - errori di logica: return al primo giro del ciclo, `while` la cui condizione non cambia mai, parametri sovrascritti con `input()`, ricorsione senza caso base, `x = lista.sort()`, `s.upper()` buttato via;
    - la funzione chiesta dall'esercizio che manca o non restituisce niente.

    `build.py` controlla che le soluzioni di riferimento non abbiano nessuna segnalazione.
  - IntelliSense con Jedi: completamenti dopo il punto, firme delle funzioni e documentazione al passaggio del mouse.
  - Terminale in stile VS Code/IDLE (▶ Esegui o F5, poi `>>>`): traceback con link alle righe e spiegazione dell'errore in italiano. `input()` funziona: la risposta si scrive nel terminale (il programma viene rieseguito da capo con le risposte già date).
- **Test flessibili**: una soluzione giusta scritta in modo diverso viene accettata, con una nota che spiega cosa è stato accettato:
  - un nome simile per la funzione o il metodo (`contaVocali` per `conta_vocali`);
  - una lista al posto di una tupla, `1` al posto di `True`, `'3'` al posto di `3`;
  - spazi in più, un valore non arrotondato, un'eccezione di tipo diverso sollevata con `raise`;
  - il risultato stampato invece che restituito.

  Il codice fuori dalle funzioni (per esempio con `input()`) non blocca i test.

## Interfaccia

Apple × Nike. Dalle pagine "Pro" di Apple vengono il fondo nero, le schede grandi e arrotondate (24px), i bottoni a pillola e il movimento morbido. Da Nike vengono i titoli enormi in maiuscolo condensato (Anton), il contrasto assoluto e un solo colore acceso, il Volt `#d4ff1f`: copre per intero la sfida del giorno e riempie le azioni principali. Rosa, verde, ciano e arancio restano sui dati (anelli, numeri, livelli). È costruito con le skill `awesome-design-md` (DESIGN.md di Apple e Nike), `design-taste-frontend` (regole e inspector per le schermate di app) e `web-design-guidelines`, e provato con `playwright-cli`.

- **Barra e tipografia**: la barra in alto è trasparente in cima alla pagina, diventa vetro sfocato quando si scorre, sparisce scorrendo verso il basso e ricompare appena si torna su (o portando il mouse in cima, o con Tab). Le sezioni stanno in una capsula al centro, con una pillola Volt che scorre sotto quella attiva; nell'editor la barra resta fissa. Sul telefono le sezioni passano in una barra delle schede in basso. Testo in Inter, titoli in Anton, codice in JetBrains Mono.
- **Movimento** (solo `transform` e `opacity`, spento con "riduci movimento"): i titoli salgono da una maschera, le schede entrano dal basso quando arrivano sullo schermo, i numeri contano fino al valore, gli anelli si disegnano, le barre dei capitoli crescono.
- **Tema**: scuro di base; il pulsante in alto passa al chiaro (bianco e nero, bottoni neri) e il sito lo ricorda. `?theme=light` nell'indirizzo lo prova senza salvarlo.
- **Oggi**: saluto con il fatto del giorno, quattro numeri, ogni numero con il suo neon, la sfida del giorno su una lastra con il bordo lime, anelli di avanzamento (codice, quiz, video), prossima lezione, settimana e capitoli, su una griglia di 12 colonne.
- **Editor**: workbench come VS Code con un tema synthwave (rosa, ciano, menta); sul telefono le righe lunghe vanno a capo. I file di dati si aprono in schede in sola lettura e i divisori si trascinano.
- **Indirizzi**: ogni schermata ne ha uno (`#oggi`, `#allenamento`, `#corso`, `#prova`, `#esercizio/<id>`).

L'ultimo controllo con l'inspector: 0 FAIL su Oggi, Allenamento, Corso, Prova ed editor (a 1440, 768 e 390 px). Restano WARN voluti: titoli più grandi del solito per un'app e il campo Volt pieno.

## File

| File | Cosa fa |
|---|---|
| `index.html`, `app.js` | interfaccia, editor, viste, punteggio, progressi, prova a tempo |
| `worker.js` | carica Pyodide in un Web Worker e ferma i cicli infiniti dopo 10 s |
| `harness.py` | esegue il codice sui test (confronto stretto dei tipi, file, eccezioni, spiegazione delle differenze) e il terminale |
| `linter.py` | le segnalazioni in stile VS Code, in italiano |
| `analisi.py` | l'analisi dei tipi e della logica in stile Pylance |
| `corso.js` | lezioni del video con orari, moduli e appunti |
| `metrics.py` | conta i token e calcola i punti stile dall'AST |
| `challenges.js` | tutte le sfide, **generate** da `tools/build.py` |
| `tools/sfide/*.py` | il sorgente delle sfide: un modulo per capitolo, i boss, i quiz, i programmi (`p_programmi_*.py`) e i "che cosa stampa" (`o_output.py`) |
| `tools/senza_def.py` | trasforma gli esercizi funzione in programmi senza `def` |
| `pixel.js`, `style.css` | helper presi dall'arcade e lo stile (con un colore per sito, `data-lang`) |
| `lingue.js` | i quattro siti: nomi, file, editor, motore; carica gli esercizi e il corso del linguaggio scelto |
| `nativo.py` | compila ed esegue C e C++ con clang: test, diagnostica in italiano, terminale interattivo |
| `serve.py` | il server locale; le richieste `/api/…` per C e C++ sono accettate solo dalle pagine del sito (indirizzo, origine e codice segreto controllati) |
| `lingue/<lingua>/challenges.js`, `corso.js` | esercizi e corso di Chillle, Cplusle e Htmle, **generati** da `tools/build_lingue.py` e `tools/corsi_lingue.py` |
| `tools/lingue/` | i generatori: `programmi_c*.py`, `funzioni_c.py`, `output_c.py`, `quiz_c.py` (C e C++ insieme), `html.py` |

## Aggiungere o modificare sfide

Modifica un modulo in `tools/sfide/` e poi esegui:

```bash
python3 tools/build.py
```

Per ogni esercizio, `build.py`:

- esegue la soluzione di riferimento per ricavare i risultati attesi;
- controlla che lo scheletro iniziale non passi i test;
- conta i token del *par*.

Per i quiz, la risposta giusta si ottiene eseguendo davvero il frammento di codice.

### Chillle, Cplusle, Htmle e Javale

```bash
python3 tools/build_lingue.py c cpp html js
```

- **C e C++**: ogni soluzione di riferimento viene compilata con clang (senza avvisi) ed eseguita sui test; l'output atteso si ricava da lì. Negli esercizi "funzione" il main di prova è generato dalla firma e sceglie la chiamata dal numero letto su stdin. Le figure di caratteri si confrontano in modo esatto (contano gli spazi all'inizio delle righe).
- **HTML**: le soluzioni si aprono in Chrome senza finestra e devono passare tutti i controlli (gli stessi che fa il sito: elementi, testi, attributi, stili calcolati); la pagina vuota deve fallirne almeno uno. Per "che cosa mostra" il testo giusto è quello che Chrome mostra davvero.

- **JavaScript**: le soluzioni girano in Node con `js-motore.js`, lo stesso motore del sito, e da lì si ricavano output attesi e risposte dei quiz; quelle sul DOM girano in Chrome senza finestra e lo script vuoto deve fallire almeno un controllo.

I corsi si rigenerano con `python3 tools/corsi_lingue.py`.

# PYTHONLE

Un sito per imparare a programmare e prepararsi all'esame, che gira **sul tuo computer**. Contiene:

- **circa 1800 esercizi Python** divisi per capitolo e livello, più quelli di **C, C++, HTML/CSS e JavaScript** (si cambia linguaggio dal logo in alto a sinistra);
- **Impara**: le spiegazioni di ogni argomento in parole semplici, per chi non ha mai programmato, con esempi già eseguiti. Dentro c'è **Non nel video**: tutte le cose che gli esercizi e gli esami usano ma il corso video non spiega (split, sorted con key, lambda, ricorsione, comprehension, insiemi, collections…);
- **Corso**: il video del corso Python di Bro Code (12 ore) diviso per lezione, con sottotitoli in italiano e appunti;
- **Papillon**: 5 esami di prova di laboratorio, ognuno con i suoi test, e 38 domande di quiz a risposta multipla;
- **Oggi**: una sfida al giorno, scelta tra le cose che hai già visto nel video;
- **Prova**: una simulazione d'esame a tempo.

Il codice che scrivi viene eseguito e corretto sul tuo computer: non viene mandato a nessuno.

## 1. Cosa ti serve

- **Python 3.** Se non ce l'hai, scaricalo da [python.org](https://www.python.org/downloads/) (vedi sotto le istruzioni per il tuo sistema).
- **Internet la prima volta** che apri il sito: scarica Python per il browser e l'editor (circa 30 MB), poi li tiene in memoria.
- Funziona su **Mac** e su **Windows**. Su Windows c'è tutto tranne gli esercizi in C e C++, che hanno bisogno degli strumenti di Apple.

## 2. Scaricare il sito

Qui ci sono due cartelle, una per sistema:

- **`Mac`**: il sito per Mac;
- **`Windows`**: il sito per Windows.

Dentro sono identiche: cambia solo il file di avvio. In alto in questa pagina premi il pulsante verde **Code → Download ZIP**, apri lo zip e **tieni solo la cartella del tuo sistema**. Spostala dove vuoi, per esempio sulla Scrivania (puoi anche rinominarla, per esempio `PYTHONLE`).

(Chi usa git può scrivere `git clone` con l'indirizzo che trova sotto **Code**.)

## 3. Scaricare i video

I video pesano troppo per GitHub, quindi sono su Google Drive:

**➜ [Scarica i video da Google Drive](LINK_DEL_DRIVE)**

Dentro c'è una cartella `media`. Copia il suo contenuto nella cartella `media` della tua cartella (`Mac` o `Windows`), **unendo** le cartelle (non sostituirle: dentro ci sono già i sottotitoli). Alla fine devi avere:

```
PYTHONLE/
  media/
    parti/00.mp4, 01.mp4, … 69.mp4   ← il corso Python, una lezione per file (circa 2,2 GB)
    c/corso.mp4                       ← corso di C
    cpp/corso.mp4                     ← corso di C++
    html/corso.mp4                    ← corso di HTML e CSS
    js/corso.mp4                      ← corso di JavaScript
```

Se ti interessa solo Python, basta la cartella `parti`. Senza video il sito funziona lo stesso: manca solo il Corso.

## 4. Aprire il sito

### Su Mac

1. Controlla di avere Python: apri il Terminale e scrivi `python3 --version`. Se non c'è, installalo da [python.org](https://www.python.org/downloads/).
2. Solo per C e C++: nel Terminale scrivi `xcode-select --install` e conferma.
3. Nella cartella **`Mac`** fai **doppio clic su `Apri PYTHONLE.command`**.
   - La prima volta macOS può bloccarlo ("sviluppatore non identificato"): **clic destro → Apri → Apri**. Dalla volta dopo basta il doppio clic.
4. Si apre una finestra del Terminale e poi il browser su `http://localhost:8778`. **Lascia aperta la finestra del Terminale** mentre usi il sito: è il piccolo server che lo fa funzionare.
5. Per chiudere tutto, chiudi la finestra del Terminale.

### Su Windows

1. Installa Python da [python.org](https://www.python.org/downloads/). Durante l'installazione **spunta la casella "Add python.exe to PATH"**.
2. Nella cartella **`Windows`** fai **doppio clic su `Avvia PYTHONLE.bat`**.
   - Se compare "Windows ha protetto il PC": **Ulteriori informazioni → Esegui comunque**.
3. Si apre una finestra nera (il Prompt dei comandi) e poi il browser su `http://localhost:8778`. **Lasciala aperta** mentre usi il sito.
4. Per chiudere tutto, chiudi la finestra nera.

In alternativa, da un terminale aperto nella cartella del sito: `python3 serve.py` (su Windows `py serve.py`), poi apri `http://localhost:8778`.

## Come funziona la correzione

- **Prova** (l'icona della provetta, o ⌘+Invio) controlla gli esempi; **Invia** controlla anche i test nascosti.
- Il correttore non ti boccia per cose che non contano (maiuscole, spazi, `print` al posto di `return`, insiemi stampati in un altro ordine) e quando c'è un errore vero ti dice esattamente cosa cambiare.
- Se un esercizio usa qualcosa che il video non spiega, nella consegna c'è un riquadro giallo con la spiegazione; in **Impara** trovi tutti gli argomenti in ordine.
- Python gira dentro il browser; C e C++ vengono compilati con clang sul tuo Mac (non su Windows).

I progressi sono salvati nel tuo browser: se cambi browser ricominci da zero.

## Problemi comuni

**Su Mac**
- **Il doppio clic su `Apri PYTHONLE.command` dice che non hai i permessi**: apri il Terminale, scrivi `cd ` (con lo spazio), trascina dentro la cartella `Mac`, premi Invio e poi scrivi `sh "Apri PYTHONLE.command"`.

**Su Windows**
- **"Serve Python 3"** anche se l'hai installato: reinstallalo spuntando "Add python.exe to PATH", oppure usa il programma di installazione per aggiungerlo ("Modify").
- **Si apre il Microsoft Store quando scrivi `python`**: è normale se Python non è installato; installalo da python.org come al punto 1.

**Su tutti e due**
- **"Per compilare serve il server del sito"**: il server è spento. Riapri il file di avvio.
- **"Address already in use"**: il sito è già acceso in un'altra finestra; apri direttamente `http://localhost:8778`.
- **Il link `http://localhost:8778` mandato da qualcuno non funziona**: è normale, il sito non è online. "localhost" vuol dire "il tuo computer": funziona solo dopo averlo acceso dalla tua copia.
- **Il Corso è vuoto o il video non parte**: mancano i video, vedi il punto 3.

---

Per chi vuole modificare il sito o rigenerare gli esercizi: [DOCUMENTAZIONE.md](Mac/DOCUMENTAZIONE.md) (è uguale nelle due cartelle).

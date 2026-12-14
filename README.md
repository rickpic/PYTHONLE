# PYTHONLE

Un sito per imparare a programmare e prepararsi all'esame, che gira **sul tuo computer**. Contiene:

- **circa 1800 esercizi Python** divisi per capitolo e livello, più quelli di **C, C++, HTML/CSS e JavaScript** (si cambia linguaggio dal logo in alto a sinistra);
- **Impara**: le spiegazioni di ogni argomento in parole semplici, per chi non ha mai programmato, con esempi già eseguiti;
- **Corso**: il video del corso Python di Bro Code (12 ore) diviso per lezione, con sottotitoli in italiano e appunti;
- **Bottoni**: i 5 esami di laboratorio originali del prof. Bottoni (2023), controllati con i suoi test ufficiali, e 38 domande dei quiz d'esame;
- **Oggi**: una sfida al giorno, scelta tra le cose che hai già visto nel video;
- **Prova**: una simulazione d'esame a tempo.

Il codice che scrivi viene eseguito e corretto sul tuo computer: non viene mandato a nessuno.

## 1. Cosa ti serve

- **Un Mac.** Su Windows e Linux funziona tutto tranne gli esercizi in C e C++.
- **Python 3.** Per vedere se ce l'hai, apri il Terminale e scrivi `python3 --version`. Se non c'è, scaricalo da [python.org](https://www.python.org/downloads/).
- **Internet la prima volta** che apri il sito: scarica Python per il browser e l'editor (circa 30 MB), poi li tiene in memoria.
- **Solo per C e C++**: gli strumenti di sviluppo di Apple. Nel Terminale scrivi `xcode-select --install` e conferma.

## 2. Scaricare il sito

In alto in questa pagina premi il pulsante verde **Code → Download ZIP**, poi apri lo zip: ottieni la cartella del sito. Spostala dove vuoi, per esempio sulla Scrivania.

(Chi usa git può scrivere `git clone` con l'indirizzo che trova sotto **Code**.)

## 3. Scaricare i video

I video pesano troppo per GitHub, quindi sono su Google Drive:

**➜ [Scarica i video da Google Drive](LINK_DEL_DRIVE)**

Dentro c'è una cartella `media`. Copia il suo contenuto nella cartella `media` del sito, **unendo** le cartelle (non sostituirle: dentro ci sono già i sottotitoli). Alla fine devi avere:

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

1. Fai **doppio clic su `Apri PYTHONLE.command`**.
   - La prima volta macOS può bloccarlo ("sviluppatore non identificato"): **clic destro → Apri → Apri**. Dalla volta dopo basta il doppio clic.
2. Si apre una finestra del Terminale e poi il browser su `http://localhost:8778`. **Lascia aperta la finestra del Terminale** mentre usi il sito: è il piccolo server che lo fa funzionare.
3. Per chiudere tutto, chiudi la finestra del Terminale.

In alternativa, dal Terminale, nella cartella del sito: `python3 serve.py`, poi apri `http://localhost:8778`.

## Come funziona la correzione

- **Prova** (l'icona della provetta, o ⌘+Invio) controlla gli esempi; **Invia** controlla anche i test nascosti.
- Il correttore non ti boccia per cose che non contano (maiuscole, spazi, `print` al posto di `return`, insiemi stampati in un altro ordine) e quando c'è un errore vero ti dice esattamente cosa cambiare.
- Se un esercizio usa qualcosa che il video non spiega, nella consegna c'è un riquadro giallo con la spiegazione; in **Impara** trovi tutti gli argomenti in ordine.
- Python gira dentro il browser; C e C++ vengono compilati con clang sul tuo Mac.

I progressi sono salvati nel tuo browser: se cambi browser ricominci da zero.

## Problemi comuni

- **Il doppio clic su `Apri PYTHONLE.command` dice che non hai i permessi**: apri il Terminale, scrivi `cd ` (con lo spazio), trascina dentro la cartella del sito, premi Invio e poi scrivi `sh "Apri PYTHONLE.command"`.
- **"Per compilare serve il server del sito"**: il server è spento. Riapri `Apri PYTHONLE.command`.
- **"Address already in use"** nel Terminale: il sito è già acceso in un'altra finestra; apri direttamente `http://localhost:8778`.
- **Il link `http://localhost:8778` mandato da qualcuno non funziona**: è normale, il sito non è online. "localhost" vuol dire "il tuo computer": funziona solo dopo averlo acceso dalla tua copia.
- **Il Corso è vuoto o il video non parte**: mancano i video, vedi il punto 3.

---

Per chi vuole modificare il sito o rigenerare gli esercizi: [DOCUMENTAZIONE.md](DOCUMENTAZIONE.md).

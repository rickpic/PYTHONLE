# 0 | Prima di cominciare

## Che cos'è programmare

Un computer è velocissimo ma non capisce niente da solo: fa **esattamente** quello che gli dici, una cosa alla volta, nell'ordine in cui la scrivi. Programmare vuol dire scrivere queste istruzioni in una lingua che il computer sa leggere. Python è una di queste lingue, ed è una delle più semplici da imparare perché assomiglia molto all'inglese.

Un **programma** è un file di testo con dentro le istruzioni. Quando lo esegui, Python le legge dalla prima riga all'ultima e le esegue una per una.

```py
print("Ciao!")
print("Sto imparando Python")
```

> immagina: una ricetta di cucina. Il programma è la ricetta, Python è il cuoco: legge un passo alla volta e lo fa. Se scrivi "aggiungi il sale" prima di "accendi il fuoco", il cuoco lo fa in quell'ordine, anche se è sbagliato.

> libri: Downey cap. 1.2 «Che cos'è un programma?» · Deitel cap. 1.4

## Come si usa questo sito

Ogni argomento ha una spiegazione con degli esempi. Sotto ogni esempio c'è l'**output**, cioè quello che compare sullo schermo quando lo esegui: è stato ottenuto eseguendo davvero il codice, quindi puoi fidarti.

Il modo migliore per imparare è provare: copia un esempio nell'editor di un esercizio, premi **▶ Esegui** e poi cambialo un pochino per vedere cosa succede. Sbagliare è normale e non rompe niente.

> ricorda: non serve imparare tutto a memoria. Serve capire l'idea; i dettagli li ritrovi qui quando ti servono.

I titoli colorati nel menu ti dicono da dove viene un argomento:

- **in giallo**: il video non lo spiega, ma gli esercizi o gli esami lo usano;
- **in blu**: viene dai libri del corso (Horstmann, Deitel, Downey, il tutorial di Python) e nel video non c'è così.

Quando un esercizio usa qualcosa che il video non spiega, nella consegna compare un riquadro giallo con il collegamento all'argomento giusto.

## Leggere i messaggi di errore

Quando Python non riesce a eseguire qualcosa si ferma e scrive un **errore**. Non è una punizione: è un aiuto, ti dice **cosa** non va e **in quale riga**. L'ultima riga del messaggio è quella importante.

```py errore
print("ciao"
```

Qui manca la parentesi chiusa: Python lo chiama `SyntaxError`, cioè "errore di grammatica". Gli errori più comuni all'inizio:

- `SyntaxError`: manca una parentesi, delle virgolette o i due punti `:`.
- `NameError`: usi un nome che Python non conosce (scritto male, o usato prima di crearlo).
- `TypeError`: provi a fare un'operazione con tipi che non vanno insieme, per esempio sommare un numero e un testo.
- `IndentationError`: gli spazi all'inizio della riga sono sbagliati.

## Tre tipi di errore !libro

I libri distinguono tre famiglie di errori, e riconoscerle ti dice subito dove guardare.

- **Errori di sintassi**: il programma non rispetta la grammatica di Python (una parentesi in meno, i due punti dimenticati). Python se ne accorge **prima** di partire e non esegue niente.
- **Errori a tempo di esecuzione** (le *eccezioni*): la grammatica è giusta, ma a un certo punto succede qualcosa di impossibile, come dividere per zero o usare un indice che non esiste. Il programma parte e si ferma su quella riga.
- **Errori di logica** (o *semantici*): il programma gira fino in fondo senza lamentarsi, ma il risultato è sbagliato. Sono i più difficili, perché Python non può sapere cosa volevi.

```py errore
voti = [7, 8]
print(voti[2])
```

```py
def media(a, b):
    return a + b / 2

print(media(6, 8))
```

Il secondo esempio non dà errore ma stampa 10 invece di 7: è un errore di logica. La divisione viene fatta prima della somma, e servirebbero le parentesi: `(a + b) / 2`.

> libri: Downey cap. 1.3 «Che cos'è il debug?» e 2.10 · Deitel cap. 9.8 «Gestione delle eccezioni»

## Fare debug: come trovare un errore !libro

*Debug* vuol dire cercare e correggere gli errori. Non è una cosa da geni: è un metodo, che si impara.

- **Leggi l'ultima riga del messaggio** e il numero di riga. Spesso l'errore vero è sulla riga indicata o su quella **prima**.
- **Prova con un caso piccolo** di cui conosci il risultato a mano. Se con `[1, 2, 3]` il risultato è sbagliato, il problema è nel codice, non nei dati grandi.
- **Stampa i valori intermedi**: aggiungi `print` dentro il ciclo per vedere come cambiano le variabili a ogni giro. Quando il valore stampato smette di essere quello che ti aspetti, hai trovato il punto.
- **Cambia una cosa alla volta** ed esegui di nuovo. Se cambi tre cose insieme non sai quale ha funzionato.
- **Spiega il codice ad alta voce**, riga per riga, come a un amico: spesso l'errore salta fuori mentre lo racconti.

```py
numeri = [4, 9, 2]
massimo = 0
for x in numeri:
    print("guardo", x, "massimo finora", massimo)
    if x > massimo:
        massimo = x
print("risultato:", massimo)
```

> attenzione: partire da `massimo = 0` funziona solo se c'è almeno un numero positivo. Con `[-5, -2]` darebbe 0, che non è nella lista. Le stampe di controllo aiutano a scoprire proprio questi casi: è più sicuro partire da `massimo = numeri[0]`.

> libri: Downey, sezione «Debug» alla fine di ogni capitolo

## Dal problema al programma: algoritmo e pseudocodice !libro

Il blocco davanti a un esercizio di solito non è Python: è non sapere **da dove cominciare**. I libri insegnano a separare le due cose.

- **Capisci il problema con un esempio a mano.** Prendi un caso piccolo e risolvilo su carta. Cosa entra? Cosa deve uscire?
- **Scrivi l'algoritmo in italiano** (*pseudocodice*): i passi, uno per riga, senza preoccuparti della grammatica di Python.
- **Traduci un passo alla volta** e provalo subito.

Per esempio: *"calcola la media dei voti sufficienti"*.

- per ogni voto della lista
- se il voto è almeno 6, aggiungilo alla somma e conta 1
- alla fine, se ho contato almeno un voto, la media è somma diviso conteggio

```py
voti = [5, 7, 8, 4, 6]
somma = 0
conta = 0
for v in voti:
    if v >= 6:
        somma += v
        conta += 1
if conta > 0:
    print("media dei sufficienti:", somma / conta)
else:
    print("nessun voto sufficiente")
```

Ogni riga dello pseudocodice è diventata una o due righe di Python.

> ricorda: quasi tutti gli esercizi sono una combinazione di pochi schemi già visti: accumulare (somma, conteggio, massimo), filtrare (tenere solo alcuni elementi), trasformare (costruire una lista nuova) e cercare (fermarsi quando trovi). Chiediti quale schema serve.

> libri: Deitel cap. 3.2 «Algoritmi», 3.3 «Pseudocodice», 3.10–3.12 «Sviluppo del programma» · Downey cap. 4.8 «Tecnica di sviluppo»

# 2 | Numeri e stringhe

## print: scrivere sullo schermo

`print(...)` scrive sullo schermo quello che metti tra le parentesi. Il testo va tra virgolette (doppie `"` o singole `'`, è uguale); i numeri no. Se metti più cose separate da virgole, `print` le scrive una dopo l'altra con uno spazio in mezzo.

```py
print("Ho", 18, "anni")
print('Anche le virgolette singole vanno bene')
print()
print("Sopra c'è una riga vuota")
```

> attenzione: `print("5 + 3")` scrive il testo *5 + 3*, mentre `print(5 + 3)` fa il conto e scrive *8*. Le virgolette dicono a Python "questo è testo, non toccarlo".

> libri: Deitel cap. 2.4 «Funzione print» · Downey cap. 1.5

## Variabili: dare un nome ai valori

Una **variabile** è un nome che si riferisce a un valore. Si crea con il segno `=`, che in Python **non** vuol dire "uguale" ma "metti questo valore in questo nome". A sinistra c'è il nome, a destra il valore.

```py
nome = "Anna"
eta = 19
print(nome, "ha", eta, "anni")
eta = eta + 1
print("L'anno prossimo ne avrà", eta)
```

La riga `eta = eta + 1` sembra assurda in matematica, ma si legge da destra a sinistra: "prendi il valore attuale di `eta`, aggiungi 1, e mettilo di nuovo in `eta`".

> immagina: un'etichetta attaccata a una scatola. `eta = 19` attacca l'etichetta *eta* alla scatola che contiene 19. Quando scrivi di nuovo `eta = 20`, l'etichetta si sposta su una scatola nuova.

Regole per i nomi: solo lettere, cifre e `_`, non possono iniziare con una cifra, niente spazi né accenti. Maiuscole e minuscole contano: `Eta` ed `eta` sono due variabili diverse. Usa nomi che dicono cosa contengono: `prezzo_totale` è meglio di `x`.

> libri: Downey cap. 2.2 «Variabili» · Deitel cap. 2.2 «Variabili e istruzioni di assegnamento»

## I tipi: numeri interi, decimali, testo e vero/falso

Ogni valore ha un **tipo**, che dice che cosa si può fare con lui. I quattro tipi di base:

- `int`: numeri interi, come `7`, `-3`, `2024`.
- `float`: numeri con la virgola, che in Python si scrive con il **punto**: `3.14`, `0.5`.
- `str` (stringa): testo, sempre tra virgolette: `"ciao"`, `"42"`.
- `bool`: vero o falso, cioè `True` o `False` (con la maiuscola).

```py
print(type(7))
print(type(3.14))
print(type("ciao"))
print(type(True))
print(type("42"))
```

> attenzione: `"42"` tra virgolette è un **testo** che contiene le cifre 4 e 2, non il numero 42. `"42" + 1` dà errore, perché non si può sommare un testo e un numero.

> libri: Downey cap. 2.1 «Valori e tipi» · Deitel cap. 2.8 «Oggetti e tipizzazione dinamica»

## Operazioni con i numeri

Python fa i conti come una calcolatrice. Oltre a `+ - * /` ci sono tre operatori molto usati:

- `//` divisione intera: quante volte ci sta, senza resto.
- `%` resto della divisione (si legge "modulo").
- `**` elevamento a potenza.

```py
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2)
print(7 // 2)
print(7 % 2)
print(2 ** 10)
```

La divisione `/` dà sempre un `float`, anche se il risultato è intero: `6 / 2` vale `3.0`. Il resto `%` serve tantissimo: `n % 2 == 0` vuol dire "n è pari", `n % 10` è l'ultima cifra di `n`.

```py
n = 1234
print("ultima cifra:", n % 10)
print("senza l'ultima cifra:", n // 10)
print("pari?", n % 2 == 0)
```

Le scorciatoie `+=`, `-=`, `*=` cambiano una variabile partendo dal suo valore: `x += 5` è lo stesso di `x = x + 5`.

> libri: Deitel cap. 2.3 «Operazioni aritmetiche» · Downey cap. 5.1 «L'operatore modulo»

## input: chiedere qualcosa a chi usa il programma

`input("domanda")` scrive la domanda, aspetta che l'utente scriva qualcosa e prema Invio, e restituisce quello che ha scritto. Il risultato è **sempre una stringa**, anche se l'utente scrive un numero.

```py input=Luca
nome = input("Come ti chiami? ")
print("Ciao", nome)
```

Per fare i conti bisogna trasformare il testo in numero con `int(...)` o `float(...)`:

```py input=12,5
a = int(input("Primo numero: "))
b = int(input("Secondo numero: "))
print("Somma:", a + b)
```

> attenzione: se dimentichi `int`, `"12" + "5"` non fa 17 ma attacca i due testi: `"125"`. È uno degli errori più frequenti.

> libri: Deitel cap. 2.6 «Acquisire input dall'utente» · Downey cap. 5.11 «Input da tastiera»

## Convertire da un tipo all'altro

Le funzioni `int()`, `float()`, `str()` e `bool()` trasformano un valore in un altro tipo, quando ha senso.

```py
print(int("15") + 1)
print(float("2.5") * 2)
print(str(99) + " palloncini")
print(int(7.9))
print(round(7.9))
```

`int(7.9)` **taglia** la parte decimale (fa 7), mentre `round` arrotonda (fa 8). Se provi a convertire qualcosa che non è un numero, come `int("ciao")`, ottieni un `ValueError`.

> libri: Downey cap. 3.2 «Funzioni di conversione di tipo»

## Stringhe: lavorare con il testo

Le stringhe si possono unire con `+` e ripetere con `*`. `len(s)` dice quanti caratteri ci sono (anche gli spazi contano).

```py
saluto = "Ciao" + " " + "mondo"
print(saluto)
print("ah" * 3)
print(len(saluto))
```

Ogni carattere ha una **posizione** (indice) che parte da **0**. `s[0]` è il primo carattere, `s[-1]` l'ultimo (i numeri negativi contano dalla fine).

```py
s = "Python"
print(s[0], s[1], s[-1], s[-2])
```

> immagina: le caselle di una fila numerate da 0. "Python" occupa le caselle 0, 1, 2, 3, 4, 5: la lettera in posizione 6 non esiste, e chiederla dà `IndexError`.

> libri: Downey cap. 8.1–8.3 · Deitel cap. 8.3 «Concatenare e ripetere stringhe»

## Slicing: prendere un pezzo di stringa

`s[inizio:fine]` prende i caratteri da `inizio` **compreso** a `fine` **escluso**. Se ometti `inizio` parte dall'inizio, se ometti `fine` arriva alla fine. Un terzo numero, il **passo**, salta i caratteri: `s[::2]` ne prende uno sì e uno no, `s[::-1]` rovescia la stringa.

```py
s = "Colosseo"
print(s[0:4])
print(s[4:])
print(s[:3])
print(s[::2])
print(s[::-1])
```

Lo slicing non dà mai errore anche se i numeri vanno oltre la lunghezza: semplicemente si ferma dove finisce la stringa.

> libri: Downey cap. 8.4 «Slicing» · Deitel cap. 5.5 «Porzioni di sequenze»

## I metodi delle stringhe

Un **metodo** è una funzione che appartiene a un valore: si scrive dopo un punto, `s.upper()`. Le stringhe non si possono modificare: i metodi **restituiscono una stringa nuova** e lasciano com'era quella di partenza.

```py
s = "  Ciao Mondo  "
print(s.upper())
print(s.lower())
print(s.strip())
print(s.replace("o", "0"))
print(s.count("o"))
print(s.find("Mondo"))
print("ciao".capitalize())
```

- `upper()` / `lower()`: tutto maiuscolo / minuscolo.
- `strip()`: toglie spazi e a capo all'inizio e alla fine.
- `replace(a, b)`: sostituisce tutte le `a` con `b`.
- `count(x)`: quante volte compare `x`. `find(x)`: dove compare la prima volta (-1 se non c'è).
- `isdigit()`, `isalpha()`: vero se sono tutte cifre / tutte lettere.

> attenzione: scrivere solo `s.upper()` su una riga non cambia `s`. Devi salvare il risultato: `s = s.upper()`.

> libri: Downey cap. 8.8 «Metodi delle stringhe» · Deitel cap. 8.4–8.10

## split(): da una frase a una lista di parole {#split} !video

`testo.split()` taglia una stringa dove ci sono spazi (anche più di uno, o degli a capo) e restituisce la **lista** dei pezzi. Con un argomento, `testo.split(",")`, taglia esattamente in quel punto.

```py
frase = "il  gatto   dorme"
print(frase.split())
print("3,8,,15".split(","))
print("a-b-c".split("-", 1))
riga = "Anna 28 30"
nome, voto1, voto2 = riga.split()
print(nome, int(voto1) + int(voto2))
```

Nota la differenza: `split()` senza argomenti butta via i pezzi vuoti, `split(",")` invece li tiene (`''` tra le due virgole). Il secondo numero dice quanti tagli fare al massimo.

> attenzione: i pezzi sono sempre **stringhe**. Per fare i conti vanno convertiti: `[int(x) for x in testo.split()]`.

> libri: Deitel cap. 8.9 «Suddividere e unire le stringhe» · Downey cap. 10.9 «Liste e stringhe»

## f-string: inserire valori nel testo

Una **f-string** è una stringa con una `f` davanti: dentro le graffe `{ }` puoi mettere variabili o conti, e Python ci scrive il loro valore. È il modo più comodo per comporre frasi.

```py
nome = "Sara"
voti = [8, 7, 9]
print(f"{nome} ha la media di {sum(voti) / len(voti)}")
print(f"{nome} ha la media di {sum(voti) / len(voti):.2f}")
print(f"[{nome:>8}]")
print(f"[{nome:<8}]")
print(f"{1234567:,}")
```

Dopo i due punti si può dire **come** scrivere il valore: `:.2f` vuol dire due cifre decimali, `:>8` allinea a destra in 8 caratteri, `:<8` a sinistra, `:,` separa le migliaia.

> libri: Deitel cap. 8.2 «Formattazione delle stringhe» · tutorial cap. 7.1

## Il modulo math e i numeri casuali

Alcune funzioni sono già pronte ma vanno "importate" con `import`. Il modulo `math` ha funzioni matematiche, `random` i numeri casuali.

```py
import math
print(math.sqrt(16))
print(math.pi)
print(math.floor(3.7), math.ceil(3.2))
print(abs(-5), max(3, 9, 4), min(3, 9, 4), round(3.14159, 2))
```

`abs`, `max`, `min` e `round` invece sono sempre disponibili, senza import. Con `random.randint(1, 6)` ottieni un intero a caso tra 1 e 6 (estremi compresi), come un dado.

```py nonesegue
import random
dado = random.randint(1, 6)
print("È uscito", dado)
```

> libri: Downey cap. 3.3 «Funzioni matematiche» · Deitel cap. 4.4 «Numeri casuali», 4.7 «Funzioni del modulo math»

## I commenti !libro

Tutto quello che sta dopo il simbolo `#`, fino alla fine della riga, è un **commento**: Python lo ignora. Servono a te e a chi legge, per spiegare **perché** fai una cosa (il *cosa* di solito si capisce dal codice).

```py
# prezzo con lo sconto del 20%
prezzo = 50
finale = prezzo * 0.8  # 0.8 = paghi l'80%
print(finale)
```

> ricorda: un buon commento spiega l'intenzione: `# conto solo i voti sufficienti`. Un commento inutile ripete il codice: `x = x + 1  # aggiungo 1 a x`.

> libri: Downey cap. 2.9 «Commenti»

## L'ordine delle operazioni !libro

Come in matematica, Python non fa i conti da sinistra a destra ma segue delle **precedenze**:

- prima le **parentesi**;
- poi l'**elevamento a potenza** `**`;
- poi moltiplicazioni e divisioni (`*`, `/`, `//`, `%`);
- poi addizioni e sottrazioni.

A parità di livello si va da sinistra a destra (tranne `**`, che va da destra).

```py
print(2 + 3 * 4)
print((2 + 3) * 4)
print(2 ** 3 ** 2)
print(-2 ** 2)
print(10 - 4 - 3)
```

> attenzione: `-2 ** 2` vale -4, non 4: prima si fa la potenza, poi il segno meno. Nel dubbio, **metti le parentesi**: non costano niente e rendono il codice più chiaro.

> libri: Downey cap. 2.7 «Ordine delle operazioni» · Deitel cap. 2.3 «Operazioni aritmetiche»

## Nomi vietati: le parole chiave !libro

Alcune parole fanno parte della grammatica di Python e **non** si possono usare come nomi di variabili: `if`, `else`, `for`, `while`, `def`, `class`, `return`, `in`, `and`, `or`, `not`, `True`, `False`, `None`, `import`, `pass`, `break`… Usarle dà `SyntaxError`.

```py
import keyword
print(len(keyword.kwlist), "parole chiave, per esempio:", keyword.kwlist[:6])
```

> attenzione: alcuni nomi **non** sono vietati ma è meglio evitarli, perché coprono una funzione di Python: `list`, `str`, `sum`, `max`, `input`. Se scrivi `sum = 0`, dopo `sum([1, 2])` non funziona più.

> libri: Downey cap. 2.3 «Nomi delle variabili e parole chiave riservate»

## Soldi e decimali: il modulo decimal !video !libro

I numeri `float` sono memorizzati in binario e alcuni decimali non sono esatti: `0.1 + 0.2` dà `0.30000000000000004`. Con i soldi è un problema. Il modulo `decimal` fa i conti come li faresti tu su carta.

```py
from decimal import Decimal

print(0.1 + 0.2)
print(Decimal("0.1") + Decimal("0.2"))
prezzo = Decimal("19.99")
print(prezzo * 3)
print(round(0.1 + 0.2, 2))
```

> attenzione: crea i `Decimal` partendo da una **stringa**, `Decimal("0.1")`. Con `Decimal(0.1)` copi l'errore del float. Negli esercizi di solito basta arrotondare alla fine con `round` o con `:.2f`.

> libri: Deitel cap. 3.14 «Usare il tipo Decimal per valori monetari»

## L'operazione inversa: join {#join} !video

`separatore.join(lista)` incolla gli elementi di una lista di stringhe mettendo il separatore tra uno e l'altro.

```py
parole = ["ciao", "a", "tutti"]
print(" ".join(parole))
print("".join(parole))
print(", ".join(str(n) for n in [1, 2, 3]))
```

> attenzione: `join` funziona solo con stringhe. Con dei numeri dà errore: convertili prima con `str`.

## Altri metodi delle stringhe {#strmet} !video

Oltre a quelli del video ce ne sono altri molto comodi. Come tutti i metodi delle stringhe, **restituiscono un valore nuovo** e non cambiano la stringa originale.

```py
print("Ciao".startswith("Ci"), "foto.jpg".endswith(".jpg"))
print("ABC".isupper(), "abc".islower(), "a1b2".isalnum(), "   ".isspace())
print("Ciao Mondo".swapcase())
print("7".zfill(3), "42".rjust(5, "*"), "42".ljust(5, "*"), "42".center(6, "-"))
print("chiave=valore".partition("="))
print("riga uno\nriga due".splitlines())
print("banana".rfind("a"), "banana".index("n"))
```

- `startswith` / `endswith`: inizia o finisce con…?
- `isupper` / `islower` / `isalnum` / `isspace`: tutte maiuscole, minuscole, lettere o cifre, spazi?
- `zfill`, `rjust`, `ljust`, `center`: allungano la stringa fino a una lunghezza, riempiendo con zeri o con il carattere che scegli.
- `partition`: taglia alla prima occorrenza e restituisce tre pezzi (prima, separatore, dopo).
- `rfind`: come `find` ma cerca dalla fine. `index`: come `find`, ma dà errore se non trova.

## strip(): togliere spazi e a capo ai bordi {#strip} !video

`strip()` toglie spazi, tab e a capo **solo all'inizio e alla fine**, mai in mezzo. `rstrip()` lavora solo a destra, `lstrip()` solo a sinistra. Se gli passi dei caratteri toglie quelli.

```py
s = "   ciao mondo \n"
print("[" + s.strip() + "]")
print("[" + s.rstrip() + "]")
print("...ok!!".strip(".!"))
print("00042".lstrip("0"))
```

È indispensabile quando leggi da un file o da `input()`: ogni riga di un file finisce con `"\n"`, che va tolto prima di confrontarla o convertirla.

## divmod(): quoziente e resto insieme {#divmod} !video

`divmod(a, b)` restituisce la coppia `(a // b, a % b)`. È comodo per le conversioni.

```py
q, r = divmod(17, 5)
print(q, r)
minuti, secondi = divmod(135, 60)
print(f"{minuti} min e {secondi} s")
ore, resto = divmod(10000, 3600)
print(ore, "ore,", resto // 60, "minuti")
```

## ord() e chr(): lettere e numeri {#chrord} !video

Ogni carattere ha un numero, il suo codice. `ord(c)` dà il numero del carattere, `chr(n)` il carattere di quel numero. Le lettere sono in ordine: `a` è 97, `b` 98…

```py
print(ord("a"), ord("b"), ord("A"))
print(chr(97), chr(65))

def cesare(testo, k):
    risultato = ""
    for c in testo:
        if c.islower():
            risultato += chr((ord(c) - ord("a") + k) % 26 + ord("a"))
        else:
            risultato += c
    return risultato

print(cesare("ciao zebra", 3))
```

Il trucco del cifrario di Cesare: `ord(c) - ord("a")` trasforma la lettera in un numero da 0 a 25; aggiungi lo spostamento; `% 26` torna all'inizio dopo la `z`; poi si riconverte.

## re: le espressioni regolari {#re} !video

Un'espressione regolare è un **modello** che descrive dei pezzi di testo: "una o più cifre", "una maiuscola seguita da tre cifre"… Il modulo `re` cerca questi modelli.

```py
import re

print(re.findall(r"\d+", "ho 3 gatti e 12 pesci"))
print(bool(re.fullmatch(r"[A-Z]\d{3}", "A123")), bool(re.fullmatch(r"[A-Z]\d{3}", "a123")))
print(re.sub(r"\s+", " ", "troppi    spazi   qui"))
```

- `\d` è una cifra, `\s` uno spazio, `[A-Z]` una maiuscola; `+` vuol dire "una o più volte", `{3}` "esattamente 3 volte".
- `findall` trova tutti i pezzi, `fullmatch` controlla se **tutta** la stringa rispetta il modello, `sub` sostituisce.

## Altre funzioni di math {#mathextra} !video

```py
import math

print(math.gcd(12, 18), math.lcm(4, 6))
print(math.factorial(5), math.comb(5, 2))
print(math.isqrt(17), math.inf > 10 ** 100)
```

- `gcd` e `lcm`: massimo comune divisore e minimo comune multiplo.
- `factorial`: il fattoriale; `comb(n, k)`: in quanti modi scegliere k elementi su n.
- `isqrt`: la radice quadrata **intera**; `math.inf` è "infinito", utile come valore di partenza per cercare un minimo.

# 3 | Decisioni

## if: fare una cosa solo se…

Con `if` il programma sceglie: esegue un blocco di righe **solo se** una condizione è vera. Dopo la condizione vanno i **due punti** `:`, e le righe che dipendono dall'`if` vanno spostate a destra di 4 spazi (si chiama **indentazione**). È così che Python capisce dove inizia e dove finisce il blocco.

```py input=20
eta = int(input("Quanti anni hai? "))
if eta >= 18:
    print("Sei maggiorenne")
    print("Puoi prendere la patente")
print("Questa riga si esegue sempre")
```

> attenzione: l'indentazione in Python non è decorazione, è grammatica. Se sposti male una riga, cambia il significato del programma o ottieni `IndentationError`.

> libri: Downey cap. 5.4 «Esecuzione condizionale» · Deitel cap. 3.5 «Istruzione if»

## else ed elif: le alternative

`else` (altrimenti) si esegue quando la condizione dell'`if` è falsa. `elif` (abbreviazione di "else if") aggiunge altre condizioni da controllare in ordine: Python prende **la prima vera** e salta tutte le altre.

```py input=7
voto = int(input("Voto: "))
if voto >= 9:
    print("Ottimo")
elif voto >= 7:
    print("Buono")
elif voto >= 6:
    print("Sufficiente")
else:
    print("Insufficiente")
```

Con voto 7 la prima condizione è falsa, la seconda vera: stampa "Buono" e non guarda più le altre. Per questo l'ordine conta: le condizioni più strette vanno prima.

> libri: Downey cap. 5.5–5.7 · Deitel cap. 3.6 «if...else e if...elif...else»

## I confronti

Una condizione è un'espressione che vale `True` o `False`. Gli operatori di confronto:

- `==` uguale (due uguali! uno solo è l'assegnamento), `!=` diverso.
- `<`, `>`, `<=` (minore o uguale), `>=` (maggiore o uguale).
- `in`: "è contenuto in", per esempio `"a" in "casa"`.

```py
x = 5
print(x == 5, x != 5, x > 3, x <= 4)
print("ca" in "casa", "z" in "casa")
print("abc" < "abd")
```

Anche le stringhe si confrontano: in ordine alfabetico, carattere per carattere (ma le maiuscole vengono prima delle minuscole).

> libri: Downey cap. 5.2 «Espressioni booleane» · Deitel cap. 2.7

## and, or, not: combinare le condizioni

- `a and b` è vera solo se **entrambe** sono vere.
- `a or b` è vera se **almeno una** è vera.
- `not a` rovescia: vera se `a` è falsa.

```py
eta = 25
ha_biglietto = True
print(eta >= 18 and ha_biglietto)
print(eta < 14 or eta > 65)
print(not ha_biglietto)
print(18 <= eta <= 30)
```

L'ultima riga mostra una comodità di Python: `18 <= eta <= 30` vuol dire "eta tra 18 e 30", come in matematica.

> libri: Downey cap. 5.3 «Operatori logici» · Deitel cap. 3.16 «Operatori booleani»

## L'espressione condizionale (if su una riga)

Quando devi solo scegliere tra due valori, puoi scrivere `valore_se_vero if condizione else valore_se_falso` in una riga sola.

```py
n = 7
tipo = "pari" if n % 2 == 0 else "dispari"
print(n, "è", tipo)
print("positivo" if n > 0 else "zero o negativo")
```

## match: scegliere tra tanti casi

`match` confronta un valore con una serie di casi; `case _` è "tutto il resto". È un modo ordinato di scrivere tanti `elif ==`.

```py input=2
giorno = int(input("Numero del giorno: "))
match giorno:
    case 1:
        print("Lunedì")
    case 2:
        print("Martedì")
    case 6 | 7:
        print("Fine settimana")
    case _:
        print("Un altro giorno")
```

# 4 | Cicli

## while: ripetere finché…

Un ciclo ripete un blocco di righe. `while condizione:` ripete **finché** la condizione è vera: prima di ogni giro la controlla, e quando diventa falsa esce.

```py
n = 1
while n <= 5:
    print("giro", n)
    n += 1
print("fine")
```

> attenzione: dentro il ciclo qualcosa deve cambiare la condizione, altrimenti il ciclo non finisce mai (ciclo infinito). Se ti dimentichi `n += 1`, `n` resta 1 per sempre.

`while` è perfetto quando non sai in anticipo quanti giri servono, per esempio per chiedere un dato finché è valido:

```py input=-3,abc,8
risposta = input("Un numero positivo: ")
while not (risposta.isdigit() and int(risposta) > 0):
    risposta = input("Non va bene, riprova: ")
print("Grazie, hai scritto", risposta)
```

> libri: Downey cap. 7.3 «L'istruzione while» · Deitel cap. 3.7 «Istruzione while»

## for: ripetere per ogni elemento

`for x in qualcosa:` prende gli elementi uno alla volta e per ognuno esegue il blocco, con `x` che vale l'elemento di quel giro. Funziona con stringhe, liste, intervalli di numeri e molto altro.

```py
for lettera in "ciao":
    print(lettera)
for frutto in ["mela", "pera"]:
    print("Mi piace la", frutto)
```

> libri: Deitel cap. 3.8 «Istruzione for» · Downey cap. 8.3 «Attraversamento con un ciclo for»

## range: contare

`range(n)` produce i numeri da 0 a n-1. `range(a, b)` da a a b-1. `range(a, b, passo)` salta di `passo` (anche negativo, per contare all'indietro).

```py
print(list(range(5)))
print(list(range(2, 7)))
print(list(range(0, 20, 5)))
print(list(range(5, 0, -1)))
totale = 0
for i in range(1, 101):
    totale += i
print("1 + 2 + ... + 100 =", totale)
```

> ricorda: la fine di `range` è sempre **esclusa**, proprio come nello slicing. `range(1, 101)` arriva fino a 100.

> libri: Deitel cap. 3.13 «Funzione integrata range» · tutorial cap. 4.3

## Accumulare: somme, conteggi, massimi

Molti esercizi seguono lo stesso schema: prepari una variabile **prima** del ciclo, la aggiorni **dentro**, la usi **dopo**.

```py
numeri = [4, 9, 2, 7, 9]
somma = 0
conta_dispari = 0
massimo = numeri[0]
for x in numeri:
    somma += x
    if x % 2 == 1:
        conta_dispari += 1
    if x > massimo:
        massimo = x
print("somma", somma, "dispari", conta_dispari, "massimo", massimo)
```

Questo schema (inizializza, aggiorna, usa) è la base di quasi tutti i programmi con i cicli.

> libri: Downey cap. 8.7 «Cicli e contatori» · Deitel cap. 3.10

## break e continue

- `break` esce subito dal ciclo.
- `continue` salta il resto del giro e passa al successivo.

```py
for n in range(1, 10):
    if n % 3 == 0:
        continue
    if n > 7:
        break
    print(n)
```

Un `else` attaccato a un ciclo si esegue solo se il ciclo è finito **senza** `break`: utile per dire "non l'ho trovato".

```py
n = 29
for d in range(2, n):
    if n % d == 0:
        print(n, "non è primo, è divisibile per", d)
        break
else:
    print(n, "è primo")
```

> libri: Deitel cap. 3.15 «Istruzioni break e continue» · tutorial cap. 4.4

## Cicli annidati

Un ciclo dentro un altro: per ogni giro di quello esterno, quello interno fa **tutti** i suoi giri. Serve per tabelle, griglie e coppie di elementi.

```py
for riga in range(1, 4):
    for colonna in range(1, 4):
        print(riga * colonna, end=" ")
    print()
```

`print(..., end=" ")` scrive uno spazio invece di andare a capo; il `print()` vuoto alla fine di ogni riga va a capo.

> libri: Deitel cap. 3.12 «Istruzioni di controllo annidate»

## enumerate(): l'indice e l'elemento insieme {#enumerate} !video

Quando in un ciclo ti servono sia la **posizione** sia l'**elemento**, invece di `for i in range(len(lista))` usa `enumerate`: a ogni giro ti dà la coppia `(posizione, elemento)`.

```py
spesa = ["pane", "latte", "uova"]
for i, cosa in enumerate(spesa):
    print(i, cosa)
for n, cosa in enumerate(spesa, 1):
    print(f"{n}. {cosa}")
print(list(enumerate("ab")))
```

Il secondo argomento dice da che numero partire a contare.

> libri: tutorial cap. 5.6 «Tecniche sui cicli» · Deitel cap. 5.15

## Cicli con sentinella !libro

Una **sentinella** è un valore speciale che vuol dire "ho finito": per esempio leggi numeri finché l'utente non scrive 0. Non sai in anticipo quanti saranno, quindi si usa `while`.

```py input=8,6,9,0
somma = 0
quanti = 0
voto = int(input("Voto (0 per finire): "))
while voto != 0:
    somma += voto
    quanti += 1
    voto = int(input("Voto (0 per finire): "))
if quanti > 0:
    print("Media:", somma / quanti)
```

Lo schema è sempre lo stesso: leggi il primo valore **prima** del ciclo, e alla **fine** di ogni giro leggi il successivo. Così il controllo nella condizione vede sempre l'ultimo valore letto.

> attenzione: la sentinella non va contata. Se metti la lettura all'inizio del ciclo, lo 0 finale entra nei conti e la media viene sbagliata.

> libri: Deitel cap. 3.11 «Ripetizioni controllate da sentinelle» · Downey cap. 7.3 «L'istruzione while», 7.4 «break»

## zip(): scorrere più liste insieme {#zip} !video

`zip(a, b)` accoppia gli elementi nella stessa posizione: il primo con il primo, il secondo con il secondo… Si ferma alla lista **più corta**.

```py
nomi = ["Anna", "Bea", "Carlo"]
voti = [28, 30, 25]
for nome, voto in zip(nomi, voti):
    print(nome, voto)
print(dict(zip(nomi, voti)))
print(list(zip([1, 2, 3], "ab")))
a = [1, 2, 3]
print([x + y for x, y in zip(a, a[1:])])
```

L'ultimo esempio è un classico: `zip(a, a[1:])` dà le coppie di elementi **vicini**, utile per confrontare ogni elemento con il successivo.

## else dopo un ciclo {#loopelse} !video

Un `for` o un `while` possono avere un `else`, che si esegue solo se il ciclo è finito **senza `break`**. Serve per dire "ho cercato dappertutto e non ho trovato".

```py
def primo(n):
    for d in range(2, n):
        if n % d == 0:
            print(n, "è divisibile per", d)
            break
    else:
        print(n, "è primo")

primo(21)
primo(23)
```

> ricorda: senza `else` ti servirebbe una variabile "trovato = False" da controllare dopo il ciclo. L'`else` fa la stessa cosa in modo più corto.

## L'operatore := (tricheco) {#walrus} !video

`:=` assegna un valore e lo usa **nella stessa espressione**. Serve per non scrivere due volte la stessa cosa, per esempio nei cicli che leggono finché non trovano una parola di fine.

```py py input=uno,due,fine
while (riga := input("> ")) != "fine":
    print("hai scritto", riga)
```

```py
numeri = [3, 12, 7, 20]
grandi = [y for x in numeri if (y := x * 2) > 15]
print(grandi)
```

# 6 | Liste, tuple e tabelle

## Le liste

Una **lista** è una sequenza di valori tra parentesi quadre, separati da virgole. Come le stringhe ha indici da 0, `len`, slicing e `in`; ma a differenza delle stringhe **si può modificare**.

```py
spesa = ["latte", "pane", "uova"]
print(spesa[0], spesa[-1], len(spesa))
spesa[1] = "pane integrale"
spesa.append("mele")
print(spesa)
print("uova" in spesa)
```

> immagina: una fila di cassetti numerati da 0. Puoi aprire un cassetto (`spesa[1]`), cambiarne il contenuto, aggiungerne uno in fondo (`append`), toglierne uno.

> libri: Downey cap. 10.1–10.4 · Deitel cap. 5.2 «Liste»

## Aggiungere, togliere, cercare

- `append(x)` aggiunge in fondo, `insert(i, x)` in posizione `i`.
- `remove(x)` toglie il primo `x`; `pop()` toglie e restituisce l'ultimo, `pop(i)` quello in posizione `i`.
- `index(x)` dice dove si trova `x`, `count(x)` quante volte c'è.
- `sort()` ordina la lista, `reverse()` la rovescia.

```py
l = [5, 3, 8]
l.append(1)
l.insert(0, 9)
print(l)
ultimo = l.pop()
print("tolto", ultimo, "resta", l)
l.remove(3)
l.sort()
print(l, "il più grande è", l[-1])
print(sum(l), min(l), max(l))
```

> attenzione: `l.sort()` cambia la lista e restituisce `None`. Scrivere `l = l.sort()` cancella la tua lista! Se vuoi una **copia** ordinata usa `sorted(l)`.

> libri: Downey cap. 10.6 «Metodi delle liste», 10.8 «Cancellare elementi» · Deitel cap. 5.9–5.10

## Costruire liste con i cicli e le list comprehension

Per costruire una lista nuova partendo da un'altra si parte da una lista vuota e si fa `append` nel ciclo. Python ha anche una scorciatoia, la **list comprehension**: `[espressione for x in lista if condizione]`.

```py
numeri = [1, 2, 3, 4, 5, 6]
quadrati = []
for n in numeri:
    quadrati.append(n * n)
print(quadrati)
print([n * n for n in numeri])
print([n for n in numeri if n % 2 == 0])
print([p.upper() for p in ["ciao", "a", "tutti"]])
```

Le due forme fanno la stessa cosa: usa quella che capisci meglio. Se metti la comprehension tra parentesi **tonde** dentro una funzione come `sum`, i valori vengono usati uno alla volta senza creare la lista: `sum(n * n for n in numeri)`.

> libri: Deitel cap. 5.12 «Comprensione di lista», 5.13 «Espressioni generatrici» · Downey cap. 10.7

## Le tuple

Una **tupla** è come una lista ma tra parentesi tonde, e **non si può modificare**. Si usa per gruppi di valori che vanno insieme, come le coordinate di un punto o una data.

```py
punto = (3, 4)
print(punto[0], punto[1])
x, y = punto
print("x =", x, "y =", y)
a, b = 1, 2
a, b = b, a
print(a, b)
```

`x, y = punto` è lo **spacchettamento**: assegna ogni elemento a una variabile. La riga `a, b = b, a` scambia due variabili in un colpo.

> libri: Downey cap. 12 «Tuple» · Deitel cap. 5.3–5.4

## Liste di liste: le tabelle

Una lista può contenere altre liste: così si rappresenta una tabella (matrice). `tabella[r][c]` è l'elemento della riga `r` e colonna `c`.

```py
tabella = [
    [1, 2, 3],
    [4, 5, 6],
]
print(tabella[1][2])
for riga in tabella:
    print(riga, "somma", sum(riga))
colonne = len(tabella[0])
print([sum(riga[c] for riga in tabella) for c in range(colonne)])
```

> attenzione: per creare una tabella vuota usa `[[0] * 3 for _ in range(2)]`, non `[[0] * 3] * 2`. Nel secondo caso le righe sono **la stessa lista** ripetuta: cambi una casella e cambia in tutte le righe.

> libri: Deitel cap. 5.16 «Liste bidimensionali» · Downey cap. 12.8

## Copie e alias !video

Quando scrivi `b = a` con una lista, **non** fai una copia: `a` e `b` diventano due nomi della stessa lista. Per una copia vera usa `a.copy()` o `a[:]`.

```py
a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)
print(a, b, c)
print(a is b, a is c)
```

`is` dice se due nomi indicano proprio lo stesso oggetto. Questo spiega anche perché una funzione che riceve una lista può modificarla.

> libri: Downey cap. 10.10 «Oggetti e valori», 10.11 «Alias» · Deitel cap. 7.11–7.12

## sorted() e key=: ordinare come vuoi {#sorted} !video

Il video spiega `lista.sort()`, che ordina la lista stessa. `sorted(lista)` invece **restituisce una lista nuova** ordinata e lascia com'è l'originale. Funziona con qualsiasi sequenza, anche stringhe e dizionari.

```py
numeri = [5, 2, 9, 1]
ordinati = sorted(numeri)
print(ordinati, numeri)
print(sorted(numeri, reverse=True))
print(sorted("python"))
```

Il parametro `key=` dice **secondo cosa** ordinare. Gli passi una funzione: Python la chiama su ogni elemento e ordina usando i risultati. Funziona anche con `min` e `max`.

```py
parole = ["kiwi", "Banana", "mela", "fico"]
print(sorted(parole, key=len))
print(sorted(parole, key=str.lower))
print(max(parole, key=len))
studenti = [("Anna", 28), ("Bea", 30), ("Carlo", 25)]
print(sorted(studenti, key=lambda s: s[1], reverse=True))
print(min(studenti, key=lambda s: s[1])[0])
```

> ricorda: a parità di valore, `sorted` mantiene l'ordine di partenza. Per ordinare secondo due criteri usa una tupla: `key=lambda s: (-s[1], s[0])` mette prima i voti più alti e, a parità di voto, ordina per nome.

> libri: Deitel cap. 5.8 «Ordinare liste»

## Liste come pile e code !video !libro

Due modi classici di usare una lista:

- **pila** (*stack*): l'ultimo che entra è il primo che esce, come una pila di piatti. Si aggiunge con `append` e si toglie con `pop()`.
- **coda** (*queue*): il primo che entra è il primo che esce, come la fila alla cassa. Si aggiunge con `append` e si toglie dal davanti con `pop(0)` (o, meglio, con `deque.popleft()`).

```py
pila = []
pila.append("piatto 1")
pila.append("piatto 2")
pila.append("piatto 3")
print(pila.pop(), pila)

coda = ["Anna", "Bea"]
coda.append("Carlo")
print("serviamo", coda.pop(0), "restano", coda)
```

Un uso tipico della pila: controllare che le parentesi siano chiuse bene.

```py
def bilanciate(testo):
    pila = []
    coppie = {")": "(", "]": "[", "}": "{"}
    for c in testo:
        if c in "([{":
            pila.append(c)
        elif c in ")]}":
            if not pila or pila.pop() != coppie[c]:
                return False
    return not pila

print(bilanciate("(a[b]{c})"), bilanciate("(a]"), bilanciate("(("))
```

> libri: Deitel cap. 5.11 «Simulare le pile con le liste» · tutorial cap. 5.1.1–5.1.2

## Tuple come valori di ritorno !libro

Una funzione può restituire **più valori insieme** mettendoli in una tupla. Chi la chiama li spacchetta in più variabili.

```py
def minimo_massimo(lista):
    return min(lista), max(lista)

basso, alto = minimo_massimo([7, 3, 9, 4])
print(basso, alto)

def statistiche(voti):
    media = sum(voti) / len(voti)
    sufficienti = sum(1 for v in voti if v >= 6)
    return media, sufficienti

m, s = statistiche([5, 7, 8, 6])
print(f"media {m}, sufficienti {s}")
```

Le tuple si confrontano elemento per elemento: si guarda il primo, e solo se è uguale si passa al secondo. È per questo che `sorted` su una lista di tuple ordina prima per il primo campo.

```py
print((1, 9) < (2, 0), (2, 1) < (2, 5))
print(sorted([("Bea", 30), ("Anna", 28), ("Anna", 25)]))
```

> libri: Downey cap. 12.3 «Tuple come valori di ritorno», 12.7 «Confrontare tuple» · Deitel cap. 5.3 «Tuple», 5.4 «Spacchettare sequenze»

## Comprehension tra parentesi tonde {#genexp} !video

È la cosa più usata negli esercizi tra quelle che il video non spiega. Conosci già la list comprehension, `[x * x for x in lista]`, che costruisce una lista. Se al posto delle quadre metti le **tonde**, non viene costruita nessuna lista: i valori vengono prodotti uno alla volta e passati direttamente a una funzione come `sum`, `max`, `min`, `any`, `all`.

```py
numeri = [3, 8, 1, 6]
print(sum(x * x for x in numeri))
print(max(len(p) for p in ["mela", "banana", "kiwi"]))
print(sum(1 for c in "programmazione" if c in "aeiou"))
```

L'ultima riga è un trucco molto comune per **contare**: per ogni elemento che rispetta la condizione si somma 1.

> attenzione: quando la comprehension è l'unico argomento della funzione bastano le sue tonde: `sum(x for x in l)`. Se ci sono altri argomenti servono le parentesi in più: `sorted((x for x in l), reverse=True)`.

## extend(), copy() e del {#listextra} !video

```py
l = [1, 2]
l.append([3, 4])
print(l)
l = [1, 2]
l.extend([3, 4])
print(l)
copia = l.copy()
copia.append(99)
print(l, copia)
del l[0]
print(l)
d = {"a": 1, "b": 2}
del d["a"]
print(d)
```

- `append(x)` aggiunge **un** elemento (anche se è una lista intera); `extend(x)` aggiunge **tutti** gli elementi di `x`.
- `copy()` crea una lista nuova: modificarla non tocca l'originale (vedi "Copie e alias" nel capitolo sulle liste).
- `del` toglie un elemento per posizione, o una chiave da un dizionario.

## Ruotare e spacchettare con l'asterisco {#unpack} !video

```py
primo, *resto = [1, 2, 3, 4]
print(primo, resto)
*inizio, ultimo = "ciao"
print(inizio, ultimo)
a, b = 1, 2
a, b = b, a
print(a, b)
lista = [3, 7, 1]
print(*lista)
print(*lista, sep=", ")
```

- `primo, *resto = ...` mette il primo elemento in `primo` e tutto il resto in una lista.
- `print(*lista)` passa gli elementi uno a uno, separati da spazi (o da quello che scegli con `sep=`).

## copy.deepcopy(): copiare liste di liste {#copy} !video

`lista.copy()` copia solo il **primo livello**. In una lista di liste, le liste interne restano le stesse: cambiandone una cambia anche nella copia. `deepcopy` copia tutto, a ogni livello.

```py
import copy

tabella = [[1, 2], [3, 4]]
superficiale = tabella.copy()
profonda = copy.deepcopy(tabella)
tabella[0][0] = 99
print(superficiale)
print(profonda)
```

## Il modulo itertools {#itertools} !video

Per generare **tutte le combinazioni** senza scrivere cicli annidati.

```py
from itertools import permutations, combinations, product

print(list(permutations("abc", 2)))
print(list(combinations([1, 2, 3, 4], 2)))
print(list(product([0, 1], repeat=2)))
print(len(list(permutations(range(5)))))
```

- `permutations`: tutti gli ordinamenti possibili (l'ordine conta).
- `combinations`: tutti i gruppi possibili (l'ordine non conta).
- `product`: tutte le combinazioni prendendo un elemento da ciascuna lista, come cicli annidati.

# 8 | Dizionari e insiemi

## I dizionari

Un **dizionario** associa **chiavi** a **valori**, come una rubrica associa nomi a numeri di telefono. Si scrive tra graffe con coppie `chiave: valore`. Non si accede per posizione ma per chiave: `d[chiave]`.

```py
rubrica = {"Anna": "333 111", "Bea": "347 222"}
print(rubrica["Anna"])
rubrica["Carlo"] = "320 333"
rubrica["Anna"] = "333 999"
print(rubrica)
print(len(rubrica), "Bea" in rubrica)
```

Assegnare a una chiave nuova la aggiunge; a una chiave esistente ne cambia il valore. Le chiavi sono **uniche**; due chiavi diverse possono invece avere lo stesso valore.

> attenzione: chiedere una chiave che non c'è dà `KeyError`. Per evitarlo usa `d.get(chiave, valore_di_riserva)`.

> libri: Downey cap. 11 «Dizionari» · Deitel cap. 6.2 «Dizionari»

## Scorrere un dizionario

```py
prezzi = {"pane": 2.5, "latte": 1.2, "uova": 3.0}
for prodotto in prezzi:
    print(prodotto)
for prodotto, prezzo in prezzi.items():
    print(f"{prodotto}: {prezzo:.2f} euro")
print(list(prezzi.keys()), list(prezzi.values()))
print(prezzi.get("burro", 0))
```

`items()` dà le coppie (chiave, valore), `keys()` solo le chiavi, `values()` solo i valori.

> libri: Downey cap. 11.2 «Cicli e dizionari»

## Contare con un dizionario

Uno degli usi più comuni: contare quante volte compare ogni cosa. Per ogni elemento, se non è ancora nel dizionario parti da 0, poi aggiungi 1.

```py
testo = "il gatto e il cane e il topo"
conteggi = {}
for parola in testo.split():
    conteggi[parola] = conteggi.get(parola, 0) + 1
print(conteggi)
piu_frequente = max(conteggi, key=conteggi.get)
print("la più frequente è", piu_frequente)
```

Per raggruppare (per esempio le parole per lettera iniziale) si usa `d.setdefault(chiave, [])`, che crea la lista vuota la prima volta e poi restituisce sempre quella.

```py
gruppi = {}
for p in ["ape", "bue", "asino", "bufalo", "cane"]:
    gruppi.setdefault(p[0], []).append(p)
print(gruppi)
```

> libri: Downey cap. 11.1 «Il dizionario come gruppo di contatori»

## Gli insiemi

Un **insieme** (`set`) è una collezione **senza doppioni e senza ordine**. Si scrive tra graffe senza i due punti, oppure con `set(...)`. È velocissimo per chiedere "c'è?".

```py
visti = {3, 1, 3, 2, 1}
print(visti)
parole = ["a", "b", "a", "c", "b"]
print(len(set(parole)), "parole diverse")
pari = {0, 2, 4, 6}
piccoli = {0, 1, 2, 3}
print(pari & piccoli)
print(pari | piccoli)
print(pari - piccoli)
```

`&` dà gli elementi in comune (intersezione), `|` tutti (unione), `-` quelli del primo che non sono nel secondo. Un insieme vuoto si crea con `set()`, perché `{}` è un dizionario vuoto.

> attenzione: gli insiemi non hanno posizioni: `s[0]` dà errore. E l'ordine in cui vengono stampati può cambiare: non contarci.

> libri: Deitel cap. 6.3 «Insiemi» · tutorial cap. 5.4

## Comprehension di dizionari e insiemi {#dictsetcomp} !video

Come la list comprehension del video, ma con le **graffe**. Con `chiave: valore` costruisci un dizionario, con un solo valore un insieme.

```py
parole = ["ciao", "a", "tutti"]
print({p: len(p) for p in parole})
print({n: n * n for n in range(1, 5)})
print({n % 3 for n in range(10)})
prezzi = {"pane": 2.5, "latte": 1.2, "caviale": 90}
print({k: v for k, v in prezzi.items() if v < 10})
print({v: k for k, v in {"a": 1, "b": 2}.items()})
```

L'ultima riga **inverte** un dizionario: le chiavi diventano valori e viceversa.

## Lookup inverso: dal valore alla chiave !video !libro

In un dizionario trovare il valore di una chiave è immediato (`d[chiave]`). Il contrario, cioè **trovare la chiave che ha un certo valore**, richiede di scorrere tutto il dizionario.

```py
def chiave_di(d, valore):
    for k in d:
        if d[k] == valore:
            return k
    raise ValueError("valore non presente")

capitali = {"Italia": "Roma", "Francia": "Parigi"}
print(chiave_di(capitali, "Parigi"))
```

Se ti serve spesso, conviene costruire una volta il **dizionario inverso**: `{v: k for k, v in d.items()}`.

> libri: Downey cap. 11.3 «Lookup inverso»

## Memoizzazione: ricordare i risultati !video !libro

Alcune funzioni ricorsive ricalcolano mille volte le stesse cose. La *memoizzazione* salva ogni risultato in un dizionario: la seconda volta che serve, lo si legge invece di ricalcolarlo.

```py
gia_calcolati = {0: 0, 1: 1}

def fib(n):
    if n in gia_calcolati:
        return gia_calcolati[n]
    r = fib(n - 1) + fib(n - 2)
    gia_calcolati[n] = r
    return r

print(fib(90))
```

Senza il dizionario, `fib(90)` richiederebbe miliardi di miliardi di chiamate; con il dizionario ne bastano circa 180.

> libri: Downey cap. 11.5 «Memoizzazione»

## Scegliere la struttura di dati giusta !libro

Metà della difficoltà di un esercizio sta nello scegliere **dove tenere i dati**. Una guida rapida:

- **lista**: elementi in ordine, anche ripetuti, a cui accedi per posizione (una classifica, una sequenza di voti).
- **tupla**: pochi valori fissi che vanno insieme (un punto `(x, y)`, una data).
- **insieme**: solo "c'è o non c'è", senza doppioni (parole diverse, numeri già visti).
- **dizionario**: associare qualcosa a qualcos'altro (nome → voto, parola → conteggio, prodotto → prezzo).
- **lista di dizionari** o **lista di oggetti**: tante "schede" con gli stessi campi (studenti con nome, età e voti).

> ricorda: se nel testo dell'esercizio trovi parole come "per ogni…", "quante volte", "associato a", di solito serve un dizionario. Se trovi "senza ripetizioni" o "in comune", un insieme.

> libri: Downey cap. 13 «Scelta della struttura di dati» (in particolare 13.9)

## Operazioni tra insiemi {#setops} !video

Il video presenta gli insiemi ma non le loro operazioni, che sono il motivo per cui si usano.

```py
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a & b)
print(a | b)
print(a - b)
print(a ^ b)
print({1, 2} <= a, a.isdisjoint({8, 9}))
print(a.intersection(b) == a & b)
```

- `a & b` (intersezione): gli elementi **in comune**.
- `a | b` (unione): **tutti** gli elementi, senza doppioni.
- `a - b` (differenza): quelli di `a` che **non** sono in `b`.
- `a ^ b` (differenza simmetrica): quelli che stanno in **uno solo** dei due.
- `a <= b`: tutto `a` è contenuto in `b`? `isdisjoint`: nessun elemento in comune?

```py
parole1 = set("il gatto e il topo".split())
parole2 = set("il cane e il gatto".split())
print(sorted(parole1 & parole2))
```

## setdefault() e fromkeys() nei dizionari {#dictextra} !video

- `d.setdefault(chiave, valore)`: se la chiave non c'è la crea con quel valore; in ogni caso restituisce il valore della chiave. È perfetto per **raggruppare**.
- `dict.fromkeys(chiavi, valore)`: crea un dizionario con quelle chiavi, tutte con lo stesso valore.
- `d.get(chiave, riserva)`: il valore, oppure la riserva se la chiave non c'è (nel video c'è, ma senza la riserva).

```py
gruppi = {}
for parola in ["ape", "bue", "asino", "bufalo", "cane"]:
    gruppi.setdefault(parola[0], []).append(parola)
print(gruppi)
print(dict.fromkeys(["a", "b", "c"], 0))
conteggi = {}
for c in "banana":
    conteggi[c] = conteggi.get(c, 0) + 1
print(conteggi)
```

> attenzione: `dict.fromkeys(chiavi, [])` dà a tutte le chiavi **la stessa lista**: se aggiungi qualcosa a una, compare in tutte. Per liste separate usa `{k: [] for k in chiavi}`.

## Il modulo collections {#collections} !video

Tre strumenti pronti che risparmiano molto lavoro:

- `Counter` conta gli elementi da solo; `most_common(n)` dà i più frequenti.
- `defaultdict(list)` è un dizionario in cui ogni chiave nuova parte già da una lista vuota (o da 0 con `defaultdict(int)`).
- `deque` è una lista veloce da entrambi i lati, ideale per le code.

```py
from collections import Counter, defaultdict, deque

c = Counter("abracadabra")
print(c["a"], c.most_common(2))
print(Counter("il gatto e il topo".split()).most_common(1))

d = defaultdict(list)
for parola in ["ape", "bue", "asino"]:
    d[parola[0]].append(parola)
print(dict(d))

coda = deque([1, 2, 3])
coda.appendleft(0)
coda.append(4)
print(coda.popleft(), list(coda))
```

# 5 | Funzioni

## Definire una funzione

Una **funzione** è un pezzo di programma con un nome, che puoi usare tutte le volte che vuoi. Si definisce con `def nome(parametri):` e il blocco indentato sotto. Il codice dentro **non parte** quando lo definisci, ma solo quando **chiami** la funzione scrivendo il suo nome con le parentesi.

```py
def saluta(nome):
    print("Ciao", nome)
    print("Benvenuto!")

saluta("Anna")
saluta("Luca")
```

> immagina: una ricetta scritta su un foglio. Scriverla (`def`) non cucina niente; la cucini quando la usi (`saluta("Anna")`), e puoi usarla quante volte vuoi con ingredienti diversi.

> libri: Downey cap. 3.5–3.6 · Deitel cap. 4.2 «Definire le funzioni»

## return: restituire un risultato

`return valore` termina la funzione e **consegna** il valore a chi l'ha chiamata, che può salvarlo in una variabile o usarlo in un conto. È diverso da `print`, che scrive sullo schermo e basta.

```py
def area_rettangolo(base, altezza):
    return base * altezza

a = area_rettangolo(3, 4)
print(a)
print(area_rettangolo(2, 5) + area_rettangolo(1, 1))
```

> attenzione: una funzione senza `return` restituisce `None`. Se una funzione fa `print(risultato)` invece di `return risultato`, chi la chiama riceve `None` e non può usare il risultato. Negli esercizi "Funzione" serve quasi sempre `return`.

```py
def doppio_con_print(x):
    print(x * 2)

def doppio_con_return(x):
    return x * 2

r1 = doppio_con_print(5)
r2 = doppio_con_return(5)
print("r1 =", r1, "r2 =", r2)
```

> libri: Downey cap. 6.1 «Valori di ritorno», 3.11 «Funzioni produttive e funzioni vuote»

## Parametri: posizione, nome e valori predefiniti

I valori tra parentesi nella chiamata (gli **argomenti**) vanno nei parametri nell'ordine in cui li scrivi. Puoi anche passarli **per nome**, e dare a un parametro un valore **predefinito** che vale se non lo passi.

```py
def presenta(nome, citta="Roma", eta=None):
    frase = f"{nome} di {citta}"
    if eta is not None:
        frase += f", {eta} anni"
    return frase

print(presenta("Anna"))
print(presenta("Luca", "Milano"))
print(presenta("Bea", eta=20))
```

`*args` raccoglie un numero qualsiasi di argomenti in una tupla, `**kwargs` gli argomenti per nome in un dizionario.

```py
def media(*numeri):
    return sum(numeri) / len(numeri)

print(media(4, 8), media(1, 2, 3, 4))
```

> libri: Deitel cap. 4.9–4.11 · tutorial cap. 4.7.1–4.7.3

## Variabili locali e globali

Le variabili create **dentro** una funzione esistono solo lì (sono **locali**): spariscono quando la funzione finisce e non toccano quelle con lo stesso nome fuori.

```py
x = 10
def cambia():
    x = 99
    print("dentro:", x)
cambia()
print("fuori:", x)
```

Per passare dati a una funzione usa i parametri, per riaverli indietro usa `return`: è molto più chiaro che usare variabili globali.

> libri: Downey cap. 3.9 · Deitel cap. 4.13 «Regole di visibilità» · Downey cap. 11.6

## Funzioni che chiamano funzioni

Una funzione può usarne altre: così un problema grande si divide in pezzi piccoli, ognuno facile da controllare.

```py
def e_primo(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def primi_fino_a(n):
    return [k for k in range(n + 1) if e_primo(k)]

print(primi_fino_a(30))
```

Nota che `return False` dentro il ciclo esce subito dalla funzione: appena trovi un divisore la risposta è già decisa.

## lambda: funzioni in una riga {#lambda} !video

`lambda parametri: espressione` crea una funzione piccola e senza nome, che **restituisce da sola** il valore dell'espressione (niente `return`). Si usa soprattutto per passare "una funzione al volo" a `sorted`, `max`, `min`, `map`, `filter`.

```py
doppio = lambda x: x * 2
print(doppio(7))
somma = lambda a, b: a + b
print(somma(3, 4))
pari = lambda n: n % 2 == 0
print(pari(10), pari(7))
print(sorted(["bb", "a", "ccc"], key=lambda s: -len(s)))
```

È esattamente come scrivere:

```py
def doppio(x):
    return x * 2
print(doppio(7))
```

Una funzione può anche **restituire delle funzioni**: negli esami capita spesso, per esempio "scrivi una funzione che restituisce una coppia di lambda".

```py
def operazioni():
    f = lambda x: x + 1
    g = lambda lista: [s.upper() for s in lista]
    return f, g

f, g = operazioni()
print(f(41), g(["ciao", "mondo"]))
```

> attenzione: una lambda può contenere solo **un'espressione**, non istruzioni come `if` su più righe, cicli o assegnamenti. Per una scelta usa l'espressione condizionale: `lambda x: "pari" if x % 2 == 0 else "dispari"`.

> libri: tutorial cap. 4.7.5 «Forme lambda» · Deitel cap. 5.14

## sum(): sommare una lista {#sum} !video

`sum(lista)` restituisce la somma di tutti gli elementi: niente ciclo, niente variabile accumulatore. Con `len` ottieni subito la media.

```py
voti = [7, 8, 6, 9]
print(sum(voti))
print(sum(voti) / len(voti))
print(sum([0.1, 0.2, 0.3]))
print(sum([[1, 2], [3]], []))
```

Funziona con numeri interi e decimali. L'ultimo esempio mostra un uso più raro: con una lista vuota come punto di partenza, `sum` attacca insieme più liste.

> attenzione: i numeri decimali non sono esatti nel computer: `0.1 + 0.2 + 0.3` dà `0.6000000000000001`. Per confrontarli usa `round(x, 2)` o controlla che la differenza sia piccolissima.

## Cosa succede quando chiami una funzione !libro

Quando chiami una funzione, Python mette in pausa il punto in cui ti trovi, salta all'inizio della funzione, la esegue, e quando incontra `return` (o la fine) **torna esattamente dove si era fermato**, portando con sé il risultato. Ogni chiamata ha le sue variabili locali, separate da quelle delle altre chiamate: è la **pila delle chiamate** (*stack*).

```py
def quadrato(x):
    print("  entro in quadrato con x =", x)
    return x * x

def somma_quadrati(a, b):
    print(" entro in somma_quadrati")
    r = quadrato(a) + quadrato(b)
    print(" esco da somma_quadrati")
    return r

print("risultato:", somma_quadrati(3, 4))
```

> immagina: una pila di fogli. Ogni chiamata mette sopra un foglio nuovo con le sue variabili. Quando la funzione finisce, il foglio si butta e si torna a quello di sotto. Nella ricorsione la pila diventa alta: per questo una ricorsione infinita "riempie" la memoria.

> libri: Downey cap. 3.7 «Flusso di esecuzione», 3.10 «Diagrammi di stack» · Deitel cap. 4.16 «Pila delle chiamate a funzione»

## Sviluppo incrementale: un pezzo alla volta !libro

Il consiglio più utile dei libri per non bloccarsi: **non scrivere tutta la funzione e poi provarla**. Scrivi un pezzetto, provalo, poi aggiungi il successivo. Così, se qualcosa si rompe, sai che è nell'ultimo pezzo.

Esempio: *distanza tra due punti*.

Passo 1, solo la forma della funzione, che restituisce un valore finto:

```py
def distanza(x1, y1, x2, y2):
    return 0.0

print(distanza(1, 2, 4, 6))
```

Passo 2, calcola e stampa i pezzi intermedi:

```py
def distanza(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    print("dx =", dx, "dy =", dy)
    return 0.0

distanza(1, 2, 4, 6)
```

Passo 3, completa e togli le stampe di controllo:

```py
def distanza(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    return (dx ** 2 + dy ** 2) ** 0.5

print(distanza(1, 2, 4, 6))
```

Il caso di prova (1, 2) → (4, 6) l'hai scelto apposta: la risposta giusta, 5, la conosci già.

> libri: Downey cap. 6.2 «Sviluppo incrementale», 4.7 «Refactoring»

## Docstring: descrivere una funzione !video !libro

Una stringa tra **tre virgolette** scritta come prima riga di una funzione è la sua *docstring*: spiega cosa fa, cosa riceve e cosa restituisce. Python la conserva e la mostra con `help`.

```py
def area_triangolo(base, altezza):
    """Restituisce l'area di un triangolo.

    base e altezza sono numeri positivi.
    """
    return base * altezza / 2

print(area_triangolo.__doc__.splitlines()[0])
print(area_triangolo(6, 4))
```

> libri: Downey cap. 4.9 «Stringa di documentazione» · tutorial cap. 4.7.6 «Stringhe di documentazione»

## pass: il blocco vuoto !libro

Python non accetta un blocco vuoto dopo `if`, `def`, `class` o un ciclo. `pass` è un'istruzione che **non fa niente** e serve a tenere il posto: utile per scrivere la struttura del programma e riempirla dopo.

```py
def da_fare():
    pass

class Animale:
    pass

for i in range(3):
    pass

print(da_fare(), Animale)
```

> libri: tutorial cap. 4.5 «L'istruzione pass»

## Provare le funzioni da soli: assert !video !libro

`assert condizione` non fa niente se la condizione è vera; se è falsa ferma il programma con `AssertionError`. È il modo più semplice per **controllare da solo** le tue funzioni con qualche caso di cui conosci la risposta, proprio come fanno i test del sito.

```py
def conta_vocali(s):
    return sum(1 for c in s.lower() if c in "aeiou")

assert conta_vocali("ciao") == 3
assert conta_vocali("") == 0
assert conta_vocali("PYTHON") == 1
print("tutte le prove passate")
```

```py errore
def doppio(x):
    return x + 2

assert doppio(2) == 4
assert doppio(5) == 10, "doppio(5) dovrebbe fare 10"
```

Il primo `assert` passa per caso (2 + 2 = 2 × 2), il secondo scopre l'errore. Morale: prova sempre **più di un caso**, e anche i casi limite (lista vuota, zero, numeri negativi).

> libri: Deitel cap. 10.14 «Testing di unità con docstring e doctest»

## any() e all(): almeno uno, tutti {#anyall} !video

- `any(...)` è `True` se **almeno un** elemento è vero.
- `all(...)` è `True` se **tutti** gli elementi sono veri.

Si usano quasi sempre con una comprehension tra parentesi tonde.

```py
voti = [7, 5, 8]
print(any(v < 6 for v in voti))
print(all(v >= 6 for v in voti))
print(all(c.isdigit() for c in "2024"))
print(any([]), all([]))
```

> attenzione: con una lista vuota `any` dà `False` e `all` dà `True` ("nessun elemento è falso"). Può sembrare strano, ma è la regola della logica.

## map() e filter() {#mapfilter} !video

- `map(f, lista)` applica la funzione `f` a ogni elemento.
- `filter(f, lista)` tiene solo gli elementi per cui `f` restituisce vero.

Restituiscono un oggetto che si scorre una volta sola; con `list(...)` lo trasformi in una lista.

```py
print(list(map(int, ["1", "22", "333"])))
print(list(map(str.upper, ["a", "b"])))
print(list(filter(lambda x: x > 0, [3, -1, 0, 7])))
numeri = list(map(int, "4 8 15".split()))
print(sum(numeri))
```

Fanno la stessa cosa di una list comprehension: `[int(x) for x in l]` e `[x for x in l if x > 0]`. Scegli quella che trovi più chiara.

## Funzioni dentro funzioni {#nested} !video

Una funzione può definirne un'altra al suo interno e **restituirla**. La funzione interna "si ricorda" le variabili di quella esterna anche dopo che questa è finita (si chiama *closure*).

```py
def moltiplicatore(k):
    def f(x):
        return x * k
    return f

doppio = moltiplicatore(2)
triplo = moltiplicatore(3)
print(doppio(5), triplo(5))
```

## nonlocal: cambiare la variabile della funzione esterna {#nonlocal} !video

Dentro una funzione interna puoi **leggere** le variabili di quella esterna, ma per **cambiarle** devi dichiararle `nonlocal`. Senza, Python creerebbe una variabile nuova locale.

```py
def contatore():
    n = 0
    def avanti():
        nonlocal n
        n += 1
        return n
    return avanti

c = contatore()
print(c(), c(), c())
```

## yield: i generatori {#yield} !video

Una funzione con `yield` al posto di `return` è un **generatore**: non restituisce un valore solo, ma ne "produce" uno alla volta, ogni volta che il ciclo che la usa chiede il successivo. Tra un valore e l'altro la funzione resta in pausa.

```py
def quadrati(n):
    for i in range(n):
        yield i * i

for q in quadrati(4):
    print(q)
print(list(quadrati(6)))
print(sum(quadrati(100)))
```

## Il modulo functools {#functools} !video

```py
from functools import reduce, lru_cache

print(reduce(lambda a, b: a * b, [1, 2, 3, 4, 5]))

@lru_cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
```

- `reduce(f, lista)` combina gli elementi a due a due: `((1·2)·3)·4…`.
- `@lru_cache` fa **ricordare** a una funzione i risultati già calcolati. La versione ricorsiva di Fibonacci, lentissima già per n = 40, diventa istantanea.

# 9 | Oggetti e classi

## Che cos'è una classe

Finora hai usato valori già pronti: numeri, stringhe, liste. Una **classe** ti permette di inventare un **tipo nuovo**, che mette insieme dei dati (gli **attributi**) e le azioni che si possono fare con quei dati (i **metodi**). Ogni valore creato da una classe si chiama **oggetto** o **istanza**.

> immagina: la classe è lo stampo dei biscotti, gli oggetti sono i biscotti. Lo stampo dice che forma hanno; ogni biscotto è una cosa a sé, con la sua glassa.

```py
class Cane:
    def __init__(self, nome, eta):
        self.nome = nome
        self.eta = eta

    def abbaia(self):
        return f"{self.nome} dice: Bau!"

fido = Cane("Fido", 3)
rex = Cane("Rex", 5)
print(fido.nome, fido.eta)
print(rex.abbaia())
```

> libri: Downey cap. 15 «Classi e oggetti» · Deitel cap. 10.2

## __init__ e self

`__init__` è il metodo speciale che Python chiama **automaticamente** quando crei un oggetto con `Cane("Fido", 3)`: serve a dare i valori iniziali agli attributi.

`self` è l'oggetto stesso. Quando scrivi `fido.abbaia()`, Python esegue `abbaia` con `self` uguale a `fido`. Per questo dentro i metodi si scrive `self.nome`: "il nome di **questo** cane". Ogni metodo deve avere `self` come primo parametro, ma quando lo chiami non lo passi tu.

> attenzione: `self.nome = nome` salva il valore nell'oggetto. Se scrivi solo `nome = nome`, crei una variabile locale che sparisce alla fine di `__init__`, e poi `fido.nome` dà `AttributeError`.

> libri: Downey cap. 17.5 «Il metodo speciale init» · tutorial cap. 9.3

## Metodi che cambiano l'oggetto

I metodi possono leggere e modificare gli attributi. Così l'oggetto "ricorda" il suo stato tra una chiamata e l'altra.

```py
class Conto:
    def __init__(self, titolare, saldo=0):
        self.titolare = titolare
        self.saldo = saldo

    def deposita(self, soldi):
        self.saldo += soldi

    def preleva(self, soldi):
        if soldi > self.saldo:
            return False
        self.saldo -= soldi
        return True

c = Conto("Anna")
c.deposita(100)
print(c.preleva(30), c.saldo)
print(c.preleva(500), c.saldo)
```

## Attributi di classe

Un attributo scritto direttamente nella classe (fuori dai metodi) è **condiviso** da tutti gli oggetti: per esempio un contatore di quanti oggetti sono stati creati.

```py
class Studente:
    numero = 0

    def __init__(self, nome):
        self.nome = nome
        Studente.numero += 1

a = Studente("Anna")
b = Studente("Bea")
print(Studente.numero)
```

## Metodi speciali: __str__, __eq__, __lt__

I metodi con i doppi trattini bassi (si leggono "dunder") dicono a Python come si comporta il tuo oggetto con le operazioni normali.

- `__str__` decide cosa scrive `print(oggetto)`.
- `__eq__` decide quando due oggetti sono `==`.
- `__lt__` decide quando uno è `<` dell'altro: così funzionano `sorted`, `min` e `max`.

```py
class Frazione:
    def __init__(self, num, den):
        self.num = num
        self.den = den

    def __str__(self):
        return f"{self.num}/{self.den}"

    def __eq__(self, altra):
        return self.num * altra.den == altra.num * self.den

    def __lt__(self, altra):
        return self.num * altra.den < altra.num * self.den

a = Frazione(1, 2)
b = Frazione(2, 4)
c = Frazione(1, 3)
print(a, b, c)
print(a == b, c < a)
print(min(a, c))
```

> ricorda: senza `__eq__`, due oggetti diversi non sono mai `==`, anche se hanno gli stessi attributi. E senza `__str__`, `print` scrive qualcosa come `<__main__.Frazione object at 0x…>`.

> libri: Downey cap. 17.6–17.7 · Deitel cap. 10.10 «Sovrascrittura degli operatori»

## @property, metodi statici e di classe

- `@property` trasforma un metodo in qualcosa che si legge come un attributo (senza parentesi): utile per valori calcolati.
- `@staticmethod` è una funzione che sta nella classe ma non usa `self`.
- `@classmethod` riceve la classe (`cls`) invece dell'oggetto: si usa per creare oggetti in modi alternativi.

```py
class Rettangolo:
    def __init__(self, base, altezza):
        self.base = base
        self.altezza = altezza

    @property
    def area(self):
        return self.base * self.altezza

    @staticmethod
    def descrizione():
        return "un quadrilatero con angoli retti"

    @classmethod
    def quadrato(cls, lato):
        return cls(lato, lato)

q = Rettangolo.quadrato(3)
print(q.area, Rettangolo.descrizione())
```

## Attributi «privati»: _ e __ !video !libro

In Python non esistono attributi davvero nascosti, ma ci sono due convenzioni:

- un nome che inizia con **un trattino basso**, `_saldo`, vuol dire "è interno alla classe, non toccarlo da fuori". È solo un avviso tra programmatori.
- con **due trattini bassi**, `__saldo`, Python cambia il nome dietro le quinte (diventa `_Conto__saldo`), così da fuori non lo trovi per sbaglio.

Per far leggere un attributo privato si usa una `@property`, e per controllare cosa ci si scrive un *setter*.

```py
class Conto:
    def __init__(self, saldo):
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valore):
        if valore < 0:
            raise ValueError("il saldo non può essere negativo")
        self._saldo = valore

c = Conto(100)
c.saldo = 50
print(c.saldo)
try:
    c.saldo = -10
except ValueError as e:
    print("Errore:", e)
```

> libri: Deitel cap. 10.3 «Controllo degli accessi», 10.4 «Proprietà», 10.5 «Simulare attributi privati» · tutorial cap. 9.6 «Variabili private»

## Funzioni pure e modificatori !libro

Due modi di scrivere una funzione che lavora su un oggetto o su una lista:

- una **funzione pura** non cambia niente di quello che riceve: crea e **restituisce** un valore nuovo.
- un **modificatore** cambia l'oggetto che riceve e di solito restituisce `None`.

```py
def aggiungi_pura(lista, x):
    return lista + [x]

def aggiungi_modifica(lista, x):
    lista.append(x)

a = [1, 2]
b = aggiungi_pura(a, 3)
print(a, b)
aggiungi_modifica(a, 9)
print(a)
```

Le funzioni pure sono più facili da provare e da capire, perché non hanno effetti nascosti. Quando un esercizio dice "restituisce una **nuova** lista", vuole una funzione pura: non modificare quella che ricevi.

> libri: Downey cap. 16.2 «Funzioni pure», 16.3 «Modificatori» · Downey cap. 10.12 «Liste come argomenti»

## @dataclass: classi senza scrivere __init__ {#dataclasses} !video

Per le classi che servono soprattutto a contenere dati, `@dataclass` scrive da solo `__init__`, `__repr__` (cosa stampa `print`) e `__eq__` (il confronto con `==`).

```py
from dataclasses import dataclass

@dataclass
class Punto:
    x: int
    y: int

p = Punto(1, 2)
print(p, p.x, p == Punto(1, 2))
```

I nomi dopo `class` con i due punti e il tipo (`x: int`) sono i campi: diventano i parametri di `__init__` nell'ordine in cui li scrivi.

# 10 | Ereditarietà

## Classi figlie

Una classe può **ereditare** da un'altra: prende tutti i suoi attributi e metodi e può aggiungerne di nuovi o **ridefinirne** alcuni. Si scrive il nome della classe madre tra parentesi.

```py
class Animale:
    def __init__(self, nome):
        self.nome = nome

    def verso(self):
        return "..."

    def parla(self):
        return f"{self.nome} dice {self.verso()}"

class Cane(Animale):
    def verso(self):
        return "Bau"

class Gatto(Animale):
    def verso(self):
        return "Miao"

for a in [Cane("Fido"), Gatto("Tom"), Animale("Nemo")]:
    print(a.parla())
```

`Cane` non ha né `__init__` né `parla`: li **eredita** da `Animale`. Ridefinisce solo `verso`. E quando `parla` chiama `self.verso()`, Python usa la versione della classe dell'oggetto vero: questo si chiama **polimorfismo**.

> immagina: una ricetta base della torta (Animale) e varianti (Cane, Gatto) che cambiano solo un ingrediente. Il procedimento resta quello della ricetta base.

> libri: Downey cap. 18.7 «Ereditarietà» · Deitel cap. 10.7–10.9

## super(): usare il metodo della madre

Se la figlia ha bisogno di attributi in più, scrive il suo `__init__` e chiama quello della madre con `super().__init__(...)`, così non deve ripetere il lavoro.

```py
class Persona:
    def __init__(self, nome):
        self.nome = nome

    def presentati(self):
        return f"Sono {self.nome}"

class Studente(Persona):
    def __init__(self, nome, matricola):
        super().__init__(nome)
        self.matricola = matricola

    def presentati(self):
        return super().presentati() + f", matricola {self.matricola}"

s = Studente("Anna", 12345)
print(s.presentati())
print(isinstance(s, Persona), isinstance(s, Studente))
```

> attenzione: se la figlia scrive un `__init__` e dimentica `super().__init__(nome)`, l'attributo `nome` non viene mai creato e più avanti ottieni `AttributeError`.

`isinstance(oggetto, Classe)` è vero anche per le sottoclassi: uno `Studente` è anche una `Persona`.

> libri: Deitel cap. 10.8 · tutorial cap. 9.5

## Classi astratte

Una classe **astratta** è un modello che non si usa da solo: dice "ogni figlia deve avere questo metodo". Con il modulo `abc`, Python impedisce di creare oggetti di una classe a cui manca il metodo.

```py
from abc import ABC, abstractmethod

class Forma(ABC):
    @abstractmethod
    def area(self):
        pass

class Quadrato(Forma):
    def __init__(self, lato):
        self.lato = lato
    def area(self):
        return self.lato ** 2

class Cerchio(Forma):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

print([round(f.area(), 2) for f in [Quadrato(2), Cerchio(1)]])
```

## isinstance(): di che tipo è? {#isinstance} !video

`isinstance(valore, Tipo)` è `True` se il valore è di quel tipo. Puoi passare anche una tupla di tipi. Con le classi è vero anche per le sottoclassi.

```py
print(isinstance(3, int), isinstance(3.0, int))
print(isinstance("ciao", str))
print(isinstance(3.5, (int, float)))

def somma_numeri(lista):
    return sum(x for x in lista if isinstance(x, (int, float)))

print(somma_numeri([1, "due", 3.5, None, 4]))
```

> ricorda: a differenza di `type(x) == int`, `isinstance` funziona anche con l'ereditarietà. Uno `Studente` che eredita da `Persona` è anche una `Persona`.

# 7 | Eccezioni e file

## try ed except: gestire gli errori

Alcuni errori non dipendono da te ma dai dati: l'utente scrive "ciao" invece di un numero, un file non esiste. Invece di far fermare il programma puoi **catturare** l'errore con `try` / `except` e decidere cosa fare.

```py input=ciao,0,4
while True:
    try:
        n = int(input("Dividi 100 per: "))
        print("Risultato:", 100 / n)
        break
    except ValueError:
        print("Non è un numero")
    except ZeroDivisionError:
        print("Non si divide per zero")
```

Python prova il blocco `try`; se succede un errore salta all'`except` del tipo giusto. `else` (opzionale) si esegue se non ci sono stati errori, `finally` si esegue **sempre**.

> libri: Deitel cap. 9.8 «Gestione delle eccezioni» · Downey cap. 14.5 · tutorial cap. 8.3

## raise: segnalare un errore {#raise} !video

Nel video si vede come **catturare** gli errori con `try` / `except`. Con `raise` invece li **generi** tu, quando i dati che ricevi non vanno bene. La funzione si ferma lì, e chi l'ha chiamata può gestire l'errore.

```py
def radice(x):
    if x < 0:
        raise ValueError("non esiste la radice di un numero negativo")
    return x ** 0.5

print(radice(16))
try:
    radice(-4)
except ValueError as e:
    print("Errore:", e)
```

Negli esami capita spesso "la funzione deve sollevare un'eccezione se…": vuol dire proprio usare `raise`. I tipi più usati sono `ValueError` (valore sbagliato), `TypeError` (tipo sbagliato) e `KeyError` / `IndexError` (chiave o posizione inesistente).

> libri: Deitel cap. 9.10 «Sollevare un'eccezione esplicitamente» · tutorial cap. 8.4

## Scrivere un file

`open(nome, "w")` apre un file per scriverci (lo crea, o lo svuota se esiste); `"a"` invece aggiunge in fondo. Si usa con `with`, che chiude il file da solo alla fine del blocco anche se ci sono errori.

```py
with open("spesa.txt", "w") as f:
    f.write("pane\n")
    f.write("latte\n")
    f.write("uova\n")
print("fatto")
```

> ricorda: `write` non va a capo da solo: devi scrivere tu `"\n"` alla fine di ogni riga.

> libri: Downey cap. 14.2 · Deitel cap. 9.2–9.4

## Leggere un file

`open(nome)` (o `"r"`) apre un file per leggerlo. `read()` legge tutto in una stringa; ma il modo più comune è scorrere il file con `for`, che dà **una riga alla volta**, con l'a capo finale (che si toglie con `strip()`).

```py
with open("dati.txt", "w") as f:
    f.write("Anna 8\nBea 9\nCarlo 6\n")

with open("dati.txt") as f:
    for riga in f:
        nome, voto = riga.split()
        print(nome, "ha preso", int(voto))

with open("dati.txt") as f:
    righe = f.read().splitlines()
print(righe)
```

> attenzione: dopo che hai letto tutto il file, un secondo `read()` restituisce una stringa vuota: sei già alla fine. E se il file non esiste ottieni `FileNotFoundError`.

> libri: Downey cap. 14.2 «Lettura e scrittura» · Deitel cap. 9.3

## csv e json

Due formati di file molto comuni hanno un modulo apposta. Un file **CSV** è una tabella con le colonne separate da virgole; un file **JSON** salva liste e dizionari così come sono.

```py
import csv, json

with open("voti.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["nome", "voto"])
    w.writerow(["Anna", 8])

with open("voti.csv") as f:
    for riga in csv.reader(f):
        print(riga)

dati = {"nome": "Anna", "voti": [8, 9]}
with open("dati.json", "w") as f:
    json.dump(dati, f)
with open("dati.json") as f:
    print(json.load(f))
```

> libri: Deitel cap. 9.5 «Serializzazione con JSON», 9.12 «File CSV»

## else e finally nel try !libro

Un `try` può avere altri due blocchi:

- `else`: si esegue solo se nel `try` **non** è successo nessun errore;
- `finally`: si esegue **sempre**, con o senza errore. Serve per "mettere in ordine", per esempio chiudere un file.

```py
def dividi(a, b):
    try:
        r = a / b
    except ZeroDivisionError:
        print("divisione per zero")
    else:
        print("risultato", r)
    finally:
        print("fine del calcolo")

dividi(10, 2)
dividi(1, 0)
```

> libri: Deitel cap. 9.9 «Clausola finally» · tutorial cap. 8.6 «Definire azioni di chiusura»

## Le tue eccezioni !video !libro

Puoi creare un tipo di errore tutto tuo scrivendo una classe che eredita da `Exception`. Così chi usa il tuo codice può intercettare proprio quell'errore.

```py
class SaldoInsufficiente(Exception):
    pass

def preleva(saldo, soldi):
    if soldi > saldo:
        raise SaldoInsufficiente(f"mancano {soldi - saldo} euro")
    return saldo - soldi

try:
    preleva(50, 80)
except SaldoInsufficiente as e:
    print("Operazione rifiutata:", e)
```

> libri: tutorial cap. 8.5 «Eccezioni definite dall'utente» · Deitel cap. 10.11 «Gerarchia delle classi delle eccezioni»

## pickle: salvare qualsiasi oggetto !video !libro

`json` salva solo dati semplici (numeri, stringhe, liste, dizionari). `pickle` salva **qualsiasi** oggetto Python, anche quelli delle tue classi, in un file binario (si apre con `"wb"` e `"rb"`).

```py
import pickle

dati = {"nomi": ["Anna", "Bea"], "punti": (3, 7)}
with open("dati.pkl", "wb") as f:
    pickle.dump(dati, f)
with open("dati.pkl", "rb") as f:
    print(pickle.load(f))
```

> attenzione: apri con `pickle` solo file che hai creato tu. Un file pickle preparato da altri può eseguire codice sul tuo computer.

> libri: Downey cap. 14.7 «Pickling» · tutorial cap. 7.2.2 «Il modulo pickle» · Deitel cap. 9.6 «Focus sulla sicurezza»

## os: file e cartelle {#os} !video

```py
import os

os.makedirs("prova", exist_ok=True)
for nome in ["a.txt", "b.txt"]:
    with open(os.path.join("prova", nome), "w") as f:
        f.write("ciao")
print(sorted(os.listdir("prova")))
print(os.path.exists("prova/a.txt"), os.path.exists("prova/z.txt"))
```

- `os.listdir(cartella)` dà i nomi dei file in una cartella.
- `os.path.join` costruisce un percorso nel modo giusto per il sistema.
- `os.path.exists` dice se un file esiste. Il video lo accenna; qui lo vedi insieme agli altri.

# 11 | Ricorsione

## Una funzione che chiama sé stessa {#ricorsione} !video

Una funzione **ricorsiva** risolve un problema usando la soluzione dello **stesso problema, più piccolo**. Servono sempre due parti:

- il **caso base**: un caso così semplice che la risposta si sa subito, senza richiamarsi;
- il **passo ricorsivo**: si richiama la funzione su un input più piccolo e si usa il suo risultato.

```py
def fattoriale(n):
    if n <= 1:
        return 1
    return n * fattoriale(n - 1)

print(fattoriale(5))
```

`fattoriale(5)` chiede `fattoriale(4)`, che chiede `fattoriale(3)`… fino a `fattoriale(1)`, che risponde 1 subito. Poi le risposte risalgono: 1, 2, 6, 24, 120.

> immagina: una fila di persone. Vuoi sapere in che posizione sei: chiedi a quello davanti "tu in che posizione sei?", lui fa lo stesso, finché il primo risponde "sono il primo". Poi ognuno aggiunge 1 e passa la risposta indietro.

> attenzione: senza caso base (o se l'input non diventa mai più piccolo) la funzione si richiama all'infinito e Python si ferma con `RecursionError`.

> libri: Downey cap. 5.8–5.10 «Ricorsione», 6.5–6.6

## Ricorsione su liste e stringhe !video

Su una lista o una stringa lo schema tipico è: caso base la sequenza **vuota**; passo: il primo elemento più la ricorsione sul **resto** (`l[1:]`).

```py
def somma(l):
    if not l:
        return 0
    return l[0] + somma(l[1:])

def rovescia(s):
    if s == "":
        return ""
    return rovescia(s[1:]) + s[0]

def palindroma(s):
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and palindroma(s[1:-1])

print(somma([3, 4, 5]), rovescia("ciao"), palindroma("anna"), palindroma("ciao"))
```

## Più chiamate ricorsive !video

A volte la funzione si richiama più volte, come per i numeri di Fibonacci (ogni numero è la somma dei due precedenti) o per esplorare strutture annidate.

```py
def fib(n):
    if n <= 2:
        return 1
    return fib(n - 1) + fib(n - 2)

print([fib(n) for n in range(1, 11)])

def appiattisci(l):
    risultato = []
    for x in l:
        if isinstance(x, list):
            risultato += appiattisci(x)
        else:
            risultato.append(x)
    return risultato

print(appiattisci([1, [2, [3, 4]], 5]))
```

> libri: Downey cap. 6.7 «Un altro esempio» (Fibonacci)

# 12 | Ordinamento, ricerca e complessità

## Quanto è veloce un programma !video

La **complessità** misura quante operazioni fa un programma quando i dati crescono. Non conta il tempo esatto (dipende dal computer) ma **come cresce**:

- **O(1)**: sempre lo stesso numero di operazioni (leggere `l[0]`).
- **O(n)**: un ciclo su tutti gli elementi; dati doppi, tempo doppio.
- **O(n²)**: due cicli annidati su tutti gli elementi; dati doppi, tempo quadruplo.
- **O(log n)**: ogni passo dimezza il problema (ricerca binaria); cresce lentissimo.
- **O(n log n)**: i buoni algoritmi di ordinamento.

> ricorda: due cicli **uno dopo l'altro** sono O(n) + O(n) = O(n); due cicli **uno dentro l'altro** sono O(n²).

> libri: Deitel cap. 5.9 «Ricerca nelle sequenze» · Downey cap. 7.6 «Algoritmi»

## Ricerca lineare e binaria !video

La **ricerca lineare** guarda gli elementi uno a uno: funziona sempre, O(n). Se la lista è **ordinata** si può fare molto meglio con la **ricerca binaria**: guardi l'elemento in mezzo e butti via la metà sbagliata, ogni volta. Come cercare una parola nel dizionario.

```py
def ricerca_binaria(l, x):
    sinistra, destra = 0, len(l) - 1
    while sinistra <= destra:
        mezzo = (sinistra + destra) // 2
        if l[mezzo] == x:
            return mezzo
        if l[mezzo] < x:
            sinistra = mezzo + 1
        else:
            destra = mezzo - 1
    return -1

numeri = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(ricerca_binaria(numeri, 23), ricerca_binaria(numeri, 7))
```

Con un milione di elementi la ricerca lineare può fare un milione di confronti; quella binaria al massimo 20.

## Ordinare: selection sort e insertion sort !video

In pratica si usa `sorted`, ma capire come funziona un ordinamento è una domanda classica d'esame.

**Selection sort**: trova il minimo e mettilo al primo posto, poi il minimo del resto al secondo posto, e così via. Sempre O(n²).

```py
def selection_sort(l):
    l = l.copy()
    for i in range(len(l)):
        m = i
        for j in range(i + 1, len(l)):
            if l[j] < l[m]:
                m = j
        l[i], l[m] = l[m], l[i]
    return l

print(selection_sort([5, 2, 9, 1, 7]))
```

**Insertion sort**: come si ordinano le carte in mano. Prendi una carta alla volta e la infili al posto giusto tra quelle già ordinate. O(n²) nel caso peggiore, ma velocissimo se la lista è quasi ordinata.

```py
def insertion_sort(l):
    l = l.copy()
    for i in range(1, len(l)):
        x = l[i]
        j = i - 1
        while j >= 0 and l[j] > x:
            l[j + 1] = l[j]
            j -= 1
        l[j + 1] = x
    return l

print(insertion_sort([5, 2, 9, 1, 7]))
```

## Merge sort !video

**Merge sort** divide la lista a metà, ordina ognuna delle due metà (ricorsivamente) e poi le **fonde** prendendo ogni volta il più piccolo dei due primi elementi. È O(n log n), molto più veloce dei precedenti sulle liste grandi.

```py
def fondi(a, b):
    risultato = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            risultato.append(a[i]); i += 1
        else:
            risultato.append(b[j]); j += 1
    return risultato + a[i:] + b[j:]

def merge_sort(l):
    if len(l) <= 1:
        return l
    mezzo = len(l) // 2
    return fondi(merge_sort(l[:mezzo]), merge_sort(l[mezzo:]))

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```

## heapq: prendere sempre il più piccolo {#heapq} !video

Un **heap** è una lista organizzata in modo che il più piccolo si possa togliere velocemente.

```py
import heapq

h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, x)
print(heapq.heappop(h), heapq.heappop(h))
print(heapq.nsmallest(2, [7, 2, 9, 4]), heapq.nlargest(2, [7, 2, 9, 4]))
```

## bisect: cercare in una lista ordinata {#bisect} !video

`bisect` usa la ricerca binaria su una lista **già ordinata**: trova in pochissimi passi dove andrebbe un valore.

```py
import bisect

voti = [18, 21, 24, 27, 30]
print(bisect.bisect_left(voti, 25))
bisect.insort(voti, 25)
print(voti)
```

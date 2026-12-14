# 0 | Prima di cominciare

## Che cos'è programmare

Un computer è velocissimo ma non capisce niente da solo: fa **esattamente** quello che gli dici, una cosa alla volta, nell'ordine in cui la scrivi. Programmare vuol dire scrivere queste istruzioni in una lingua che il computer sa leggere. Python è una di queste lingue, ed è una delle più semplici da imparare perché assomiglia molto all'inglese.

Un **programma** è un file di testo con dentro le istruzioni. Quando lo esegui, Python le legge dalla prima riga all'ultima e le esegue una per una.

```py
print("Ciao!")
print("Sto imparando Python")
```

> immagina: una ricetta di cucina. Il programma è la ricetta, Python è il cuoco: legge un passo alla volta e lo fa. Se scrivi "aggiungi il sale" prima di "accendi il fuoco", il cuoco lo fa in quell'ordine, anche se è sbagliato.

## Come si usa questo sito

Ogni argomento ha una spiegazione con degli esempi. Sotto ogni esempio c'è l'**output**, cioè quello che compare sullo schermo quando lo esegui: è stato ottenuto eseguendo davvero il codice, quindi puoi fidarti.

Il modo migliore per imparare è provare: copia un esempio nell'editor di un esercizio, premi **▶ Esegui** e poi cambialo un pochino per vedere cosa succede. Sbagliare è normale e non rompe niente.

> ricorda: non serve imparare tutto a memoria. Serve capire l'idea; i dettagli li ritrovi qui quando ti servono.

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

## split e join: da testo a lista e ritorno

`s.split()` divide una stringa in una **lista** di pezzi, tagliando dove ci sono spazi; `s.split(",")` taglia dove ci sono le virgole. L'operazione contraria è `separatore.join(lista)`, che rimette insieme i pezzi.

```py
frase = "il gatto dorme"
parole = frase.split()
print(parole)
print(len(parole), "parole")
print("-".join(parole))
numeri = [int(x) for x in "3,8,15".split(",")]
print(numeri, sum(numeri))
```

`split` è il modo normale per leggere più valori scritti su una riga, per esempio quando un file o l'utente scrive "3 8 15".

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

## for: ripetere per ogni elemento

`for x in qualcosa:` prende gli elementi uno alla volta e per ognuno esegue il blocco, con `x` che vale l'elemento di quel giro. Funziona con stringhe, liste, intervalli di numeri e molto altro.

```py
for lettera in "ciao":
    print(lettera)
for frutto in ["mela", "pera"]:
    print("Mi piace la", frutto)
```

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

## Cicli annidati

Un ciclo dentro un altro: per ogni giro di quello esterno, quello interno fa **tutti** i suoi giri. Serve per tabelle, griglie e coppie di elementi.

```py
for riga in range(1, 4):
    for colonna in range(1, 4):
        print(riga * colonna, end=" ")
    print()
```

`print(..., end=" ")` scrive uno spazio invece di andare a capo; il `print()` vuoto alla fine di ogni riga va a capo.

## enumerate e zip

`enumerate(lista)` ti dà a ogni giro sia la **posizione** sia l'**elemento**, così non serve `range(len(...))`. `zip(a, b)` scorre due liste insieme, accoppiando gli elementi nella stessa posizione.

```py
nomi = ["Anna", "Bea", "Carlo"]
voti = [8, 6, 9]
for i, nome in enumerate(nomi, 1):
    print(i, nome)
for nome, voto in zip(nomi, voti):
    print(nome, "ha preso", voto)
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

## Copie e alias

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

## sorted, min e max con key

`sorted(lista)` restituisce una nuova lista ordinata; `reverse=True` la ordina al contrario. Con `key=` dici **secondo cosa** ordinare: una funzione che riceve un elemento e restituisce il valore da confrontare. Funziona anche con `min` e `max`.

```py
parole = ["kiwi", "banana", "fico"]
print(sorted(parole))
print(sorted(parole, key=len))
print(max(parole, key=len))
studenti = [("Anna", 8), ("Bea", 9), ("Carlo", 7)]
print(sorted(studenti, key=lambda s: s[1], reverse=True))
```

`lambda s: s[1]` è una funzione scritta in una riga: riceve `s` e restituisce `s[1]` (vedi il capitolo sulle funzioni).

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

## Comprehension di dizionari e insiemi

Come le list comprehension, ma con le graffe.

```py
parole = ["ciao", "a", "tutti"]
print({p: len(p) for p in parole})
print({n % 3 for n in range(10)})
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

## lambda: funzioni in una riga

Una `lambda` è una funzione corta, senza nome e senza `return`: restituisce da sola il valore dell'espressione dopo i due punti. Si usa soprattutto dove serve "una funzione al volo", come `key=` di `sorted`.

```py
doppio = lambda x: x * 2
somma = lambda a, b: a + b
print(doppio(5), somma(2, 3))
parole = ["Pera", "mela", "Banana"]
print(sorted(parole, key=lambda p: p.lower()))
```

Una funzione può anche **restituire delle funzioni**, perfino più di una:

```py
def coppia():
    f = lambda x: x + 1
    g = lambda x: x * 10
    return f, g

f, g = coppia()
print(f(1), g(1))
```

## Funzioni utili già pronte: sum, any, all, map, filter

```py
voti = [7, 8, 5, 9]
print(sum(voti) / len(voti))
print(any(v < 6 for v in voti))
print(all(v >= 5 for v in voti))
print(list(map(str, voti)))
print(list(filter(lambda v: v >= 7, voti)))
```

`any` è vera se **almeno un** elemento è vero, `all` se lo sono **tutti**. `map(f, l)` applica `f` a ogni elemento, `filter(f, l)` tiene quelli per cui `f` è vera (con `list(...)` diventano liste).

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

## __init__ e self

`__init__` è il metodo speciale che Python chiama **automaticamente** quando crei un oggetto con `Cane("Fido", 3)`: serve a dare i valori iniziali agli attributi.

`self` è l'oggetto stesso. Quando scrivi `fido.abbaia()`, Python esegue `abbaia` con `self` uguale a `fido`. Per questo dentro i metodi si scrive `self.nome`: "il nome di **questo** cane". Ogni metodo deve avere `self` come primo parametro, ma quando lo chiami non lo passi tu.

> attenzione: `self.nome = nome` salva il valore nell'oggetto. Se scrivi solo `nome = nome`, crei una variabile locale che sparisce alla fine di `__init__`, e poi `fido.nome` dà `AttributeError`.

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

## raise: segnalare tu un errore

Con `raise` sei tu a generare un errore, quando i dati non vanno bene. La funzione si ferma lì e chi la chiama può gestire l'errore con `try`.

```py
def preleva(saldo, soldi):
    if soldi <= 0:
        raise ValueError("la cifra deve essere positiva")
    if soldi > saldo:
        raise ValueError("saldo insufficiente")
    return saldo - soldi

try:
    print(preleva(100, 30))
    print(preleva(100, 500))
except ValueError as e:
    print("Errore:", e)
```

`except ValueError as e` mette l'errore nella variabile `e`, così puoi leggerne il messaggio.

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

# 11 | Ricorsione

## Una funzione che chiama sé stessa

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

## Ricorsione su liste e stringhe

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

## Più chiamate ricorsive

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

# 12 | Ordinamento, ricerca e complessità

## Quanto è veloce un programma

La **complessità** misura quante operazioni fa un programma quando i dati crescono. Non conta il tempo esatto (dipende dal computer) ma **come cresce**:

- **O(1)**: sempre lo stesso numero di operazioni (leggere `l[0]`).
- **O(n)**: un ciclo su tutti gli elementi; dati doppi, tempo doppio.
- **O(n²)**: due cicli annidati su tutti gli elementi; dati doppi, tempo quadruplo.
- **O(log n)**: ogni passo dimezza il problema (ricerca binaria); cresce lentissimo.
- **O(n log n)**: i buoni algoritmi di ordinamento.

> ricorda: due cicli **uno dopo l'altro** sono O(n) + O(n) = O(n); due cicli **uno dentro l'altro** sono O(n²).

## Ricerca lineare e binaria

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

## Ordinare: selection sort e insertion sort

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

## Merge sort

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

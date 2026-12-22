# 0 | Prima di cominciare

## Che cos'è il C e come funziona

Il C è un linguaggio "vicino alla macchina": ti dà molto controllo su come il computer usa la memoria, ed è la base di tanti altri linguaggi (C++, Java, Python stesso è scritto in C). In cambio è più severo: devi dire esattamente il **tipo** di ogni variabile e gestire tu alcune cose che altri linguaggi fanno da soli.

A differenza di Python, un programma C prima va **compilato**: un programma chiamato *compilatore* (qui `clang`) traduce tutto il tuo testo in istruzioni per il processore e crea un file eseguibile. Se c'è un errore di grammatica, la compilazione si ferma e il programma non parte proprio.

> immagina: Python è un interprete che traduce una frase alla volta mentre parli; il C è un traduttore che prima traduce tutto il libro e solo dopo te lo consegna. Il libro tradotto si legge velocissimo.

## La forma di ogni programma

Ogni programma C ha una funzione `main`: è da lì che parte l'esecuzione. Le istruzioni finiscono con il **punto e virgola** `;` e i blocchi stanno tra **graffe** `{ }`.

```c
#include <stdio.h>

int main(void) {
    printf("Ciao!\n");
    printf("Sto imparando il C\n");
    return 0;
}
```

- `#include <stdio.h>` porta dentro le funzioni per leggere e scrivere (`printf`, `scanf`).
- `int main(void)` è la funzione principale; `return 0;` dice "tutto è andato bene".
- `\n` dentro le virgolette vuol dire "vai a capo": `printf` non va a capo da solo.

> attenzione: dimenticare un `;` è l'errore più comune. Il compilatore di solito lo segnala sulla riga **dopo**, quindi guarda anche quella prima.

# 2 | Variabili, tipi e I/O

## Variabili e tipi

In C ogni variabile va **dichiarata** prima di usarla, dicendo il suo tipo. Il tipo decide che valori può contenere e quanta memoria occupa.

- `int`: numeri interi (`-3`, `42`).
- `double`: numeri con la virgola (`3.14`). Esiste anche `float`, meno preciso.
- `char`: un singolo carattere, tra apici singoli: `'a'`.

```c
#include <stdio.h>

int main(void) {
    int eta = 19;
    double altezza = 1.75;
    char iniziale = 'A';
    eta = eta + 1;
    printf("%c ha %d anni ed è alto %.2f m\n", iniziale, eta, altezza);
    return 0;
}
```

> ricorda: una variabile dichiarata senza valore (`int x;`) contiene "spazzatura", cioè un valore a caso rimasto in memoria. Dalle sempre un valore iniziale.

## printf: scrivere con i segnaposto

`printf` scrive un testo in cui i **segnaposto** che iniziano con `%` vengono sostituiti dai valori che metti dopo, nell'ordine.

- `%d` intero, `%f` decimale (`%.2f` con 2 decimali), `%c` carattere, `%s` stringa.
- `%5d` occupa almeno 5 spazi (allineato a destra), `%-5d` a sinistra.
- `%%` scrive il simbolo `%`.

```c
#include <stdio.h>

int main(void) {
    printf("[%d] [%5d] [%-5d]\n", 42, 42, 42);
    printf("%f %.1f %.3f\n", 3.14159, 3.14159, 3.14159);
    printf("sconto del 20%%\n");
    return 0;
}
```

> attenzione: il segnaposto deve corrispondere al tipo. Stampare un `double` con `%d` non dà errore di compilazione ma scrive un numero senza senso.

## scanf: leggere dalla tastiera

`scanf` legge dei valori scritti dall'utente e li mette nelle variabili. Davanti al nome della variabile va il simbolo `&` ("l'indirizzo di"), perché `scanf` deve sapere **dove** scrivere. Per i `double` si usa `%lf`.

```c input=12,4.5
#include <stdio.h>

int main(void) {
    int n;
    double prezzo;
    printf("Quanti pezzi? ");
    scanf("%d", &n);
    printf("Prezzo di uno? ");
    scanf("%lf", &prezzo);
    printf("\nTotale: %.2f euro\n", n * prezzo);
    return 0;
}
```

> attenzione: dimenticare `&` in `scanf("%d", n)` fa scrivere il valore in un posto a caso della memoria: di solito il programma si blocca.

## Le operazioni e la divisione intera

Gli operatori sono `+ - * /` e `%` (resto). Attenzione alla divisione: se **entrambi** i numeri sono interi, `/` fa la divisione **intera** e butta via i decimali.

```c
#include <stdio.h>

int main(void) {
    printf("%d\n", 7 / 2);
    printf("%d\n", 7 % 2);
    printf("%f\n", 7 / 2.0);
    printf("%f\n", (double) 7 / 2);
    int x = 10;
    x += 5;
    x++;
    printf("%d\n", x);
    return 0;
}
```

`(double) 7` è un **cast**: trasforma il 7 in un decimale prima della divisione. `x++` aggiunge 1 a `x`, `x--` toglie 1.

## Costanti e math.h

`#define NOME valore` crea una costante (per convenzione in maiuscolo). Le funzioni matematiche (`sqrt`, `pow`, `fabs`…) stanno in `math.h`.

```c
#include <stdio.h>
#include <math.h>
#define PI 3.14159

int main(void) {
    double r = 2;
    printf("area %.2f\n", PI * r * r);
    printf("radice di 2: %.4f, 2 alla 10: %.0f\n", sqrt(2), pow(2, 10));
    return 0;
}
```

# 3 | Decisioni

## if ed else

`if (condizione) { ... }` esegue il blocco solo se la condizione è vera. In C la condizione sta **tra parentesi tonde**. `else` è l'alternativa, `else if` aggiunge altri casi.

```c input=7
#include <stdio.h>

int main(void) {
    int voto;
    scanf("%d", &voto);
    if (voto >= 9) {
        printf("Ottimo\n");
    } else if (voto >= 6) {
        printf("Sufficiente\n");
    } else {
        printf("Insufficiente\n");
    }
    return 0;
}
```

## Confronti e operatori logici

I confronti sono `== != < > <= >=`. Per combinarli: `&&` (e), `||` (o), `!` (non). In C "vero" e "falso" sono numeri: **0 è falso**, qualsiasi altro numero è vero.

```c
#include <stdio.h>

int main(void) {
    int eta = 25;
    printf("%d\n", eta >= 18 && eta <= 30);
    printf("%d\n", eta < 14 || eta > 65);
    printf("%d\n", !(eta == 25));
    return 0;
}
```

> attenzione: `if (x = 5)` con un solo uguale non confronta: **assegna** 5 a x, e siccome 5 è diverso da 0 la condizione è sempre vera. Per confrontare servono due uguali: `x == 5`.

## switch

`switch` sceglie tra tanti valori interi o caratteri. Ogni `case` deve finire con `break`, altrimenti l'esecuzione "cade" nel caso successivo.

```c input=2
#include <stdio.h>

int main(void) {
    int giorno;
    scanf("%d", &giorno);
    switch (giorno) {
        case 1: printf("Lunedì\n"); break;
        case 2: printf("Martedì\n"); break;
        case 6:
        case 7: printf("Fine settimana\n"); break;
        default: printf("Altro giorno\n");
    }
    return 0;
}
```

## L'operatore ternario

`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`. È un `if` in una riga.

```c
#include <stdio.h>

int main(void) {
    int n = 7;
    printf("%d è %s\n", n, n % 2 == 0 ? "pari" : "dispari");
    return 0;
}
```

# 4 | Cicli

## while e do-while

`while (condizione) { ... }` ripete finché la condizione è vera, controllandola **prima** di ogni giro. `do { ... } while (condizione);` la controlla **dopo**: il blocco si esegue almeno una volta, comodo per chiedere un dato finché è valido.

```c input=-4,0,6
#include <stdio.h>

int main(void) {
    int n;
    do {
        printf("Un numero positivo: ");
        scanf("%d", &n);
    } while (n <= 0);
    printf("\nHai scritto %d\n", n);
    int i = 1;
    while (i <= n) {
        printf("%d ", i);
        i++;
    }
    printf("\n");
    return 0;
}
```

## for

Il `for` mette in una riga le tre parti di un ciclo che conta: **inizio**; **condizione**; **aggiornamento**.

```c
#include <stdio.h>

int main(void) {
    int somma = 0;
    for (int i = 1; i <= 100; i++) {
        somma += i;
    }
    printf("somma 1..100 = %d\n", somma);
    for (int i = 10; i > 0; i -= 3) {
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
```

> immagina: `for (int i = 1; i <= 100; i++)` si legge "parti da i = 1; finché i è al massimo 100; dopo ogni giro aumenta i di 1".

## break, continue e cicli annidati

`break` esce dal ciclo, `continue` salta al giro successivo. Un ciclo dentro un altro serve per tabelle e coppie.

```c
#include <stdio.h>

int main(void) {
    for (int r = 1; r <= 3; r++) {
        for (int c = 1; c <= 4; c++) {
            printf("%4d", r * c);
        }
        printf("\n");
    }
    for (int n = 1; n < 20; n++) {
        if (n % 2 == 0) continue;
        if (n > 9) break;
        printf("%d ", n);
    }
    printf("\n");
    return 0;
}
```

# 5 | Funzioni

## Scrivere una funzione

Una funzione in C dichiara il **tipo** del valore che restituisce, il nome e i parametri con i loro tipi. `void` vuol dire "non restituisce niente".

```c
#include <stdio.h>

int quadrato(int x) {
    return x * x;
}

void saluta(int volte) {
    for (int i = 0; i < volte; i++) {
        printf("ciao ");
    }
    printf("\n");
}

int main(void) {
    printf("%d\n", quadrato(7));
    saluta(3);
    return 0;
}
```

> ricorda: il compilatore legge dall'alto in basso. Una funzione va scritta (o almeno **dichiarata** con il suo prototipo, `int quadrato(int x);`) prima del punto in cui la usi.

## I parametri sono copie

Quando passi una variabile a una funzione, la funzione riceve una **copia** del valore: se la cambia, l'originale non cambia. (Per cambiare l'originale servono i puntatori, più avanti.)

```c
#include <stdio.h>

void prova_a_cambiare(int x) {
    x = 100;
    printf("dentro: %d\n", x);
}

int main(void) {
    int a = 5;
    prova_a_cambiare(a);
    printf("fuori: %d\n", a);
    return 0;
}
```

## Funzioni che restituiscono vero o falso

Per le domande sì/no si restituisce `1` (vero) o `0` (falso); con `#include <stdbool.h>` puoi usare `bool`, `true` e `false`.

```c
#include <stdio.h>
#include <stdbool.h>

bool e_primo(int n) {
    if (n < 2) return false;
    for (int d = 2; d * d <= n; d++) {
        if (n % d == 0) return false;
    }
    return true;
}

int main(void) {
    for (int n = 1; n <= 30; n++) {
        if (e_primo(n)) printf("%d ", n);
    }
    printf("\n");
    return 0;
}
```

# 6 | Array

## Che cos'è un array

Un **array** è una fila di variabili dello stesso tipo, una accanto all'altra in memoria, a cui si accede con un indice che parte da **0**. La lunghezza si decide quando lo dichiari e **non può cambiare**.

```c
#include <stdio.h>

int main(void) {
    int voti[5] = {7, 8, 6, 9, 10};
    int somma = 0;
    for (int i = 0; i < 5; i++) {
        somma += voti[i];
    }
    voti[0] = 8;
    printf("primo %d, ultimo %d, media %.1f\n", voti[0], voti[4], somma / 5.0);
    return 0;
}
```

> attenzione: il C **non controlla** gli indici. `voti[5]` (il sesto elemento di un array di 5) non dà errore: legge o scrive memoria che non è tua. È la causa di tanti bug misteriosi.

## Array e funzioni

Un array passato a una funzione **non** viene copiato: la funzione lavora sull'array originale. Siccome la funzione non sa quanto è lungo, la lunghezza va passata come parametro a parte.

```c
#include <stdio.h>

int massimo(int a[], int n) {
    int m = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > m) m = a[i];
    }
    return m;
}

void raddoppia(int a[], int n) {
    for (int i = 0; i < n; i++) a[i] *= 2;
}

int main(void) {
    int v[4] = {3, 9, 2, 5};
    printf("%d\n", massimo(v, 4));
    raddoppia(v, 4);
    printf("%d %d %d %d\n", v[0], v[1], v[2], v[3]);
    return 0;
}
```

## Array a due dimensioni

`int t[righe][colonne]` è una tabella. `t[r][c]` è l'elemento in riga `r`, colonna `c`.

```c
#include <stdio.h>

int main(void) {
    int t[2][3] = {{1, 2, 3}, {4, 5, 6}};
    for (int r = 0; r < 2; r++) {
        int somma = 0;
        for (int c = 0; c < 3; c++) {
            printf("%d ", t[r][c]);
            somma += t[r][c];
        }
        printf("| somma %d\n", somma);
    }
    return 0;
}
```

# 7 | Stringhe

## Le stringhe sono array di char

In C una stringa è un array di `char` che finisce con un carattere speciale, `'\0'` (il **terminatore**), che segna la fine. `"ciao"` occupa quindi 5 caselle: c, i, a, o e `\0`.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char nome[20] = "Anna";
    printf("%s ha %zu lettere\n", nome, strlen(nome));
    printf("la prima è %c\n", nome[0]);
    nome[0] = 'E';
    printf("%s\n", nome);
    return 0;
}
```

> attenzione: l'array deve avere posto anche per il `'\0'`. Una stringa di 10 lettere ha bisogno di un array di almeno 11 `char`.

## Le funzioni di string.h

Le stringhe non si copiano con `=` né si confrontano con `==`: si usano le funzioni di `string.h`.

- `strlen(s)`: lunghezza (senza il `\0`).
- `strcpy(dest, src)`: copia; `strcat(dest, src)`: attacca in fondo.
- `strcmp(a, b)`: confronta; vale **0 se sono uguali**, negativo se `a` viene prima in ordine alfabetico.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char a[30], b[30] = "mondo";
    strcpy(a, "ciao ");
    strcat(a, b);
    printf("%s\n", a);
    printf("%d %d\n", strcmp("abc", "abc") == 0, strcmp("abc", "abd") < 0);
    return 0;
}
```

## Scorrere una stringa carattere per carattere

Si scorre finché non si incontra `'\0'`. Le funzioni di `ctype.h` (`isdigit`, `isalpha`, `toupper`, `tolower`) lavorano su un carattere.

```c
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[] = "Ciao Mondo 2024";
    int vocali = 0, cifre = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        char c = tolower(s[i]);
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') vocali++;
        if (isdigit(s[i])) cifre++;
        s[i] = toupper(s[i]);
    }
    printf("%s: %d vocali, %d cifre\n", s, vocali, cifre);
    return 0;
}
```

# 8 | Puntatori e memoria

## Che cos'è un puntatore

Ogni variabile sta in una casella della memoria, e ogni casella ha un **indirizzo**. Un **puntatore** è una variabile che contiene un indirizzo: "punta" a un'altra variabile.

- `&x` è l'indirizzo di `x`.
- `int *p` dichiara `p` come puntatore a un intero.
- `*p` è il valore che si trova all'indirizzo contenuto in `p`.

```c
#include <stdio.h>

int main(void) {
    int x = 10;
    int *p = &x;
    printf("x vale %d, anche *p vale %d\n", x, *p);
    *p = 25;
    printf("ora x vale %d\n", x);
    return 0;
}
```

> immagina: `x` è una casa, `&x` è il suo indirizzo scritto su un foglietto, `p` è il foglietto. Con `*p` vai a quell'indirizzo ed entri in casa: puoi cambiare cosa c'è dentro.

## Puntatori come parametri

Ecco come una funzione può cambiare una variabile di chi la chiama: invece del valore, riceve il suo **indirizzo**. È proprio quello che fa `scanf`.

```c
#include <stdio.h>

void scambia(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int main(void) {
    int x = 1, y = 2;
    scambia(&x, &y);
    printf("x=%d y=%d\n", x, y);
    return 0;
}
```

## Puntatori e array

Il nome di un array è l'indirizzo del suo primo elemento. Per questo `a[i]` e `*(a + i)` sono la stessa cosa, e un array passato a una funzione arriva come puntatore.

```c
#include <stdio.h>

int main(void) {
    int a[4] = {10, 20, 30, 40};
    int *p = a;
    printf("%d %d %d\n", a[2], *(a + 2), p[2]);
    p++;
    printf("dopo p++ punta a %d\n", *p);
    return 0;
}
```

## Memoria dinamica: malloc e free

Quando non sai in anticipo quanto spazio serve, lo chiedi mentre il programma gira con `malloc` (da `stdlib.h`). Ottieni un puntatore a un blocco di memoria; quando non ti serve più lo restituisci con `free`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n = 5;
    int *v = malloc(n * sizeof(int));
    if (v == NULL) return 1;
    for (int i = 0; i < n; i++) v[i] = i * i;
    for (int i = 0; i < n; i++) printf("%d ", v[i]);
    printf("\n");
    free(v);
    return 0;
}
```

> attenzione: ogni `malloc` vuole il suo `free`, altrimenti la memoria resta occupata (si chiama *memory leak*). E dopo `free` non devi più usare quel puntatore.

# 9 | struct, union, enum

## struct: raggruppare dati diversi

Una `struct` mette insieme più valori, anche di tipi diversi, sotto un solo nome: è il modo del C per rappresentare una "cosa" con più caratteristiche. Ai campi si accede con il punto.

```c
#include <stdio.h>

struct Studente {
    char nome[30];
    int eta;
    double media;
};

int main(void) {
    struct Studente s = {"Anna", 20, 27.5};
    s.eta++;
    printf("%s, %d anni, media %.1f\n", s.nome, s.eta, s.media);
    return 0;
}
```

## typedef, array di struct e la freccia

`typedef` dà un nome più corto al tipo. Con un puntatore a struct si usa la **freccia** `->`: `p->eta` è lo stesso di `(*p).eta`.

```c
#include <stdio.h>

typedef struct {
    double x, y;
} Punto;

void sposta(Punto *p, double dx) {
    p->x += dx;
}

int main(void) {
    Punto punti[3] = {{0, 0}, {1, 2}, {3, 4}};
    sposta(&punti[1], 10);
    for (int i = 0; i < 3; i++) printf("(%.0f, %.0f) ", punti[i].x, punti[i].y);
    printf("\n");
    return 0;
}
```

## enum

Un `enum` dà dei nomi a una serie di valori interi: rende il codice più leggibile di numeri "magici".

```c
#include <stdio.h>

enum Colore { ROSSO, VERDE, BLU };

int main(void) {
    enum Colore c = VERDE;
    if (c == VERDE) printf("verde vale %d\n", c);
    return 0;
}
```

# 10 | File

## Scrivere e leggere un file

Un file si apre con `fopen(nome, modo)`: `"w"` per scrivere, `"r"` per leggere, `"a"` per aggiungere. Restituisce un puntatore `FILE *`, oppure `NULL` se non ci riesce. Si scrive con `fprintf`, si legge con `fscanf` o `fgets`, si chiude con `fclose`.

```c
#include <stdio.h>

int main(void) {
    FILE *f = fopen("voti.txt", "w");
    fprintf(f, "Anna 8\nBea 9\nCarlo 6\n");
    fclose(f);

    f = fopen("voti.txt", "r");
    if (f == NULL) {
        printf("file non trovato\n");
        return 1;
    }
    char nome[30];
    int voto, somma = 0, n = 0;
    while (fscanf(f, "%29s %d", nome, &voto) == 2) {
        printf("%s: %d\n", nome, voto);
        somma += voto;
        n++;
    }
    fclose(f);
    printf("media %.2f\n", (double) somma / n);
    return 0;
}
```

`fscanf` restituisce quanti valori è riuscito a leggere: quando non ne legge più 2 vuol dire che il file è finito.

> attenzione: controlla sempre che `fopen` non abbia restituito `NULL` prima di usare il file.

## Leggere riga per riga

`fgets(buffer, dimensione, f)` legge una riga intera (spazi compresi, con l'a capo finale) e restituisce `NULL` alla fine del file.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("testo.txt", "w");
    fprintf(f, "prima riga\nseconda riga\n");
    fclose(f);
    f = fopen("testo.txt", "r");
    char riga[100];
    int n = 0;
    while (fgets(riga, sizeof riga, f) != NULL) {
        riga[strcspn(riga, "\n")] = '\0';
        printf("%d: [%s]\n", ++n, riga);
    }
    fclose(f);
    return 0;
}
```

# 11 | Ricorsione

## Funzioni ricorsive in C

Funziona come in ogni linguaggio: un **caso base** che si risolve subito e un **passo** che si richiama su un problema più piccolo.

```c
#include <stdio.h>

long fattoriale(int n) {
    if (n <= 1) return 1;
    return n * fattoriale(n - 1);
}

int somma_array(int a[], int n) {
    if (n == 0) return 0;
    return a[n - 1] + somma_array(a, n - 1);
}

int main(void) {
    int v[] = {3, 4, 5};
    printf("%ld %d\n", fattoriale(10), somma_array(v, 3));
    return 0;
}
```

> attenzione: senza caso base la funzione si richiama finché la memoria per le chiamate (lo *stack*) finisce, e il programma si chiude con un errore.

# 12 | Ordinamento e ricerca

## Ordinare un array

Il **bubble sort** confronta gli elementi vicini e li scambia se sono nell'ordine sbagliato; dopo ogni passata il più grande è finito in fondo. È lento (O(n²)) ma facile da capire.

```c
#include <stdio.h>

void bubble_sort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
        }
    }
}

int main(void) {
    int v[] = {5, 2, 9, 1, 7};
    bubble_sort(v, 5);
    for (int i = 0; i < 5; i++) printf("%d ", v[i]);
    printf("\n");
    return 0;
}
```

## qsort e la ricerca binaria

La libreria standard ha già `qsort`, che ordina qualsiasi array: le passi una funzione che confronta due elementi. Su un array ordinato puoi cercare con la **ricerca binaria**, che dimezza lo spazio a ogni passo.

```c
#include <stdio.h>
#include <stdlib.h>

int confronta(const void *a, const void *b) {
    return *(const int *) a - *(const int *) b;
}

int cerca(int a[], int n, int x) {
    int sx = 0, dx = n - 1;
    while (sx <= dx) {
        int m = (sx + dx) / 2;
        if (a[m] == x) return m;
        if (a[m] < x) sx = m + 1; else dx = m - 1;
    }
    return -1;
}

int main(void) {
    int v[] = {38, 27, 43, 3, 9, 82, 10};
    qsort(v, 7, sizeof(int), confronta);
    for (int i = 0; i < 7; i++) printf("%d ", v[i]);
    printf("\n43 è in posizione %d, 5 in posizione %d\n", cerca(v, 7, 43), cerca(v, 7, 5));
    return 0;
}
```

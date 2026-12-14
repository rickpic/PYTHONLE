# 0 | Prima di cominciare

## Che cos'è il C++

Il C++ è nato come "C con le classi": ha tutto il C, più strumenti per scrivere programmi grandi in modo ordinato. Le **stringhe** vere, i **vector** che crescono da soli, le **classi**, i **template** e una ricca libreria standard. Come il C va **compilato** prima di essere eseguito, ed è molto veloce.

> ricorda: in C++ quasi tutto quello che ti serve è già pronto nella libreria standard (`std::`). Prima di scrivere un algoritmo da zero, chiediti se esiste già.

## Il primo programma

```cpp
#include <iostream>

int main() {
    std::cout << "Ciao!" << std::endl;
    std::cout << "Sto imparando il C++" << '\n';
    return 0;
}
```

- `#include <iostream>` porta dentro gli strumenti per leggere e scrivere.
- `std::cout << ...` manda il testo sullo schermo; le frecce `<<` si possono concatenare.
- `std::endl` o `'\n'` vanno a capo.
- `std::` vuol dire "dalla libreria standard". Molti programmi scrivono `using namespace std;` all'inizio per non ripeterlo; negli esempi lo useremo per brevità.

# 2 | Variabili, tipi e I/O

## Variabili, tipi e auto

Come in C ogni variabile ha un tipo: `int`, `double`, `char`, `bool` (vero/falso, `true`/`false`) e `string` per il testo. Con `auto` lasci che sia il compilatore a capire il tipo dal valore.

```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    int eta = 19;
    double altezza = 1.75;
    bool maggiorenne = eta >= 18;
    string nome = "Anna";
    auto media = 27.5;
    cout << nome << " ha " << eta << " anni, alto " << altezza << endl;
    cout << boolalpha << maggiorenne << " " << media << endl;
    return 0;
}
```

> ricorda: un buon consiglio dei libri di C++ è dare **sempre** un valore iniziale alle variabili. Puoi anche usare le graffe, `int x{5};`, che danno errore se provi a metterci un valore che non ci sta (per esempio un decimale in un intero).

## cin: leggere dalla tastiera

`cin >> variabile` legge un valore e lo mette nella variabile, convertendolo nel tipo giusto (niente `&` come in C). Si legge una "parola" alla volta, separata da spazi; per una riga intera si usa `getline`.

```cpp input=Anna,20
#include <iostream>
#include <string>
using namespace std;

int main() {
    string nome;
    int eta;
    cout << "Nome ed età: ";
    cin >> nome >> eta;
    cout << "\n" << nome << " tra 10 anni avrà " << eta + 10 << " anni" << endl;
    return 0;
}
```

## Operazioni, costanti e formattazione

Gli operatori sono quelli del C, compresa la **divisione intera** tra due `int`. `const` crea una variabile che non si può cambiare. Per scegliere i decimali si usano `fixed` e `setprecision` da `<iomanip>`.

```cpp
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;

int main() {
    const double PI = 3.14159265;
    cout << 7 / 2 << " " << 7 % 2 << " " << 7 / 2.0 << endl;
    cout << fixed << setprecision(2) << PI * 2 * 2 << endl;
    cout << sqrt(2.0) << " " << pow(2, 10) << endl;
    cout << setw(6) << 42 << "|" << endl;
    return 0;
}
```

> attenzione: usa `const` per ogni valore che non deve cambiare. Se per sbaglio provi a modificarlo, il compilatore ti ferma subito.

# 3 | Decisioni

## if, else if, else e switch

Funzionano come in C: condizione tra parentesi, blocchi tra graffe, `&&` `||` `!` per combinare. Con `switch` ricordati il `break`.

```cpp input=72
#include <iostream>
using namespace std;

int main() {
    int punti;
    cin >> punti;
    if (punti >= 90) {
        cout << "A" << endl;
    } else if (punti >= 70) {
        cout << "B" << endl;
    } else {
        cout << "C" << endl;
    }
    string esito = punti >= 60 ? "promosso" : "rimandato";
    cout << esito << endl;
    return 0;
}
```

## Confrontare stringhe

Con le `string` del C++ (a differenza del C) puoi usare direttamente `==`, `<`, `>`: il confronto è in ordine alfabetico.

```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    string a = "mela", b = "pera";
    cout << boolalpha << (a == "mela") << " " << (a < b) << endl;
    return 0;
}
```

# 4 | Cicli

## while, for e il for sui contenitori

Oltre ai cicli del C, il C++ ha il **for su intervallo**: `for (auto x : contenitore)` prende gli elementi uno alla volta, come il `for` di Python.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int somma = 0;
    for (int i = 1; i <= 10; i++) somma += i;
    cout << somma << endl;
    vector<int> voti = {7, 8, 6, 9};
    for (int v : voti) cout << v << " ";
    cout << endl;
    int n = 1;
    while (n < 100) n *= 3;
    cout << n << endl;
    return 0;
}
```

> ricorda: `for (const auto& x : contenitore)` legge gli elementi senza copiarli: per contenitori di stringhe o oggetti grandi è più veloce. Usa `auto& x` (senza const) se vuoi modificarli.

## break, continue e cicli annidati

```cpp
#include <iostream>
using namespace std;

int main() {
    for (int r = 1; r <= 4; r++) {
        for (int c = 1; c <= r; c++) cout << "*";
        cout << endl;
    }
    for (int n = 1; n <= 20; n++) {
        if (n % 3 != 0) continue;
        if (n > 12) break;
        cout << n << " ";
    }
    cout << endl;
    return 0;
}
```

# 5 | Funzioni

## Funzioni, parametri e valori predefiniti

Si scrive il tipo restituito, il nome, i parametri con i tipi. Un parametro può avere un **valore predefinito**, e due funzioni possono avere lo stesso nome se hanno parametri diversi (**overloading**).

```cpp
#include <iostream>
#include <string>
using namespace std;

double area(double base, double altezza) { return base * altezza; }
double area(double lato) { return lato * lato; }

string saluta(const string& nome, string saluto = "Ciao") {
    return saluto + " " + nome;
}

int main() {
    cout << area(3, 4) << " " << area(5) << endl;
    cout << saluta("Anna") << " / " << saluta("Bea", "Buongiorno") << endl;
    return 0;
}
```

## Passare per valore e per riferimento

Normalmente una funzione riceve una **copia**. Con `&` (un **riferimento**) riceve invece la variabile originale, e può modificarla. Per oggetti grandi che vuoi solo leggere si usa `const tipo&`: niente copia e nessun rischio di cambiarli.

```cpp
#include <iostream>
#include <vector>
using namespace std;

void raddoppia_copia(int x) { x *= 2; }
void raddoppia_vero(int& x) { x *= 2; }

int somma(const vector<int>& v) {
    int s = 0;
    for (int x : v) s += x;
    return s;
}

int main() {
    int a = 5, b = 5;
    raddoppia_copia(a);
    raddoppia_vero(b);
    cout << a << " " << b << " " << somma({1, 2, 3}) << endl;
    return 0;
}
```

> immagina: passare per valore è dare a qualcuno una **fotocopia** di un documento: può scarabocchiarla, il tuo resta pulito. Passare per riferimento è dargli **l'originale**.

## lambda

Una lambda è una funzione scritta al volo, spesso passata agli algoritmi della libreria. `[]` è la "cattura": dice quali variabili esterne può usare.

```cpp
#include <iostream>
using namespace std;

int main() {
    auto quadrato = [](int x) { return x * x; };
    int soglia = 10;
    auto grande = [soglia](int x) { return x > soglia; };
    cout << quadrato(7) << " " << boolalpha << grande(15) << endl;
    return 0;
}
```

# 6 | Array, vector e contenitori

## vector: la lista che cresce

`vector<tipo>` è come una lista di Python: elementi dello stesso tipo, indici da 0, e può **crescere** con `push_back`. `size()` dà la lunghezza. È il contenitore da usare quasi sempre al posto degli array del C.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {5, 3, 8};
    v.push_back(1);
    v[0] = 9;
    cout << "dimensione " << v.size() << ", primo " << v[0] << ", ultimo " << v.back() << endl;
    v.pop_back();
    for (int x : v) cout << x << " ";
    cout << endl;
    return 0;
}
```

> attenzione: `v[10]` su un vector di 4 elementi non viene controllato (come in C). `v.at(10)` invece controlla e lancia un errore chiaro: usalo quando hai dubbi.

## Tabelle con vector di vector

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<vector<int>> t(3, vector<int>(4, 0));
    for (int r = 0; r < 3; r++)
        for (int c = 0; c < 4; c++)
            t[r][c] = r * c;
    for (const auto& riga : t) {
        for (int x : riga) cout << x << " ";
        cout << endl;
    }
    return 0;
}
```

## map e set

`map<chiave, valore>` è come un dizionario di Python, con le chiavi tenute **in ordine**. `set<tipo>` è un insieme senza doppioni, anch'esso ordinato.

```cpp
#include <iostream>
#include <map>
#include <set>
#include <string>
using namespace std;

int main() {
    map<string, int> conta;
    for (string p : {"gatto", "cane", "gatto", "topo", "gatto"}) conta[p]++;
    for (const auto& [parola, n] : conta) cout << parola << ": " << n << endl;
    set<int> s = {3, 1, 3, 2};
    cout << s.size() << " elementi, contiene 2? " << s.count(2) << endl;
    return 0;
}
```

`conta[p]++` funziona anche la prima volta, perché `map` crea da solo la chiave mancante con valore 0. `auto& [parola, n]` spacchetta ogni coppia chiave-valore.

# 7 | Stringhe

## La classe string

`string` (da `<string>`) è testo vero: si unisce con `+`, si confronta con `==`, conosce la sua lunghezza e ha tanti metodi.

```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    string s = "Ciao Mondo";
    cout << s.size() << " " << s[0] << " " << s.back() << endl;
    cout << s.substr(5) << " | " << s.substr(0, 4) << endl;
    cout << s.find("Mondo") << endl;
    s += "!";
    s.replace(0, 4, "Salve");
    cout << s << endl;
    return 0;
}
```

- `substr(inizio, lunghezza)` prende un pezzo (attenzione: il secondo numero è la **lunghezza**, non la fine).
- `find(x)` dà la posizione, o `string::npos` se non c'è.

## Caratteri, maiuscole e conversioni

```cpp
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main() {
    string s = "Ciao 2024";
    int cifre = 0;
    for (char& c : s) {
        if (isdigit(c)) cifre++;
        c = toupper(c);
    }
    cout << s << " (" << cifre << " cifre)" << endl;
    int n = stoi("42");
    string t = to_string(n * 2);
    cout << n + 1 << " " << t + "!" << endl;
    return 0;
}
```

`stoi` trasforma un testo in intero, `stod` in decimale, `to_string` un numero in testo.

## Leggere parole e righe con stringstream

`stringstream` tratta una stringa come se fosse l'input: comodo per dividere una riga in parole o numeri.

```cpp
#include <iostream>
#include <sstream>
#include <string>
using namespace std;

int main() {
    string riga = "3 8 15 4";
    stringstream ss(riga);
    int x, somma = 0;
    while (ss >> x) somma += x;
    cout << "somma " << somma << endl;
    return 0;
}
```

# 8 | Riferimenti e smart pointer

## Riferimenti e puntatori

Un **riferimento** (`int& r = x;`) è un secondo nome per una variabile già esistente. Un **puntatore** (`int* p = &x;`) contiene il suo indirizzo, come in C. In C++ moderno si usano soprattutto i riferimenti; i puntatori servono quando qualcosa può "non esserci" (`nullptr`).

```cpp
#include <iostream>
using namespace std;

int main() {
    int x = 10;
    int& r = x;
    int* p = &x;
    r = 20;
    cout << x << endl;
    *p = 30;
    cout << x << " " << (p != nullptr) << endl;
    return 0;
}
```

## Smart pointer: niente delete

In C++ si può creare un oggetto in memoria dinamica con `new` e poi bisogna liberarlo con `delete`, ed è facile dimenticarlo. Gli **smart pointer** lo fanno da soli: `unique_ptr` libera l'oggetto quando esce di scena. Un consiglio fondamentale dei libri di Meyers: usa `make_unique` (o `make_shared`) invece di `new`.

```cpp
#include <iostream>
#include <memory>
#include <string>
using namespace std;

struct Risorsa {
    string nome;
    Risorsa(string n) : nome(n) { cout << "creo " << nome << endl; }
    ~Risorsa() { cout << "libero " << nome << endl; }
};

int main() {
    {
        auto r = make_unique<Risorsa>("file");
        cout << "uso " << r->nome << endl;
    }
    cout << "fine del blocco" << endl;
    auto a = make_shared<Risorsa>("condivisa");
    auto b = a;
    cout << "proprietari: " << a.use_count() << endl;
    return 0;
}
```

`~Risorsa()` è il **distruttore**: viene chiamato automaticamente quando l'oggetto sparisce. `shared_ptr` invece conta quanti lo usano e libera l'oggetto quando l'ultimo smette.

# 9 | struct e classi

## Una classe con costruttore e metodi

Una `class` raggruppa dati e funzioni. La parte `private` è nascosta al resto del programma, quella `public` è utilizzabile da fuori: così l'oggetto può controllare che i suoi dati restino sensati.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Conto {
private:
    string titolare;
    double saldo;
public:
    Conto(string t, double s = 0) : titolare(t), saldo(s) {}
    void deposita(double x) { if (x > 0) saldo += x; }
    bool preleva(double x) {
        if (x > saldo) return false;
        saldo -= x;
        return true;
    }
    double getSaldo() const { return saldo; }
};

int main() {
    Conto c("Anna", 100);
    c.deposita(50);
    cout << boolalpha << c.preleva(500) << " " << c.getSaldo() << endl;
    return 0;
}
```

- Il **costruttore** ha lo stesso nome della classe; `: titolare(t), saldo(s)` inizializza i campi.
- `const` dopo un metodo promette che il metodo non cambia l'oggetto.
- `struct` è uguale a `class` ma con tutto `public` di base: si usa per dati semplici.

## Operatori sui tuoi oggetti

Puoi definire cosa vogliono dire `==`, `<`, `+` o `<<` per i tuoi tipi: così si possono confrontare, ordinare e stampare.

```cpp
#include <iostream>
using namespace std;

struct Frazione {
    int num, den;
    bool operator==(const Frazione& o) const { return num * o.den == o.num * den; }
    bool operator<(const Frazione& o) const { return num * o.den < o.num * den; }
};

ostream& operator<<(ostream& out, const Frazione& f) {
    return out << f.num << "/" << f.den;
}

int main() {
    Frazione a{1, 2}, b{2, 4}, c{1, 3};
    cout << a << " " << b << " " << c << endl;
    cout << boolalpha << (a == b) << " " << (c < a) << endl;
    return 0;
}
```

# 10 | Ereditarietà e file

## Ereditarietà e metodi virtuali

Una classe può ereditare da un'altra con `: public Madre`. Perché la classe figlia possa **ridefinire** un metodo e il programma usi la versione giusta anche tramite un riferimento o puntatore alla madre, il metodo deve essere `virtual` (e nella figlia si scrive `override`).

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>
using namespace std;

class Animale {
public:
    Animale(string n) : nome(n) {}
    virtual ~Animale() = default;
    virtual string verso() const { return "..."; }
    string parla() const { return nome + " dice " + verso(); }
protected:
    string nome;
};

class Cane : public Animale {
public:
    using Animale::Animale;
    string verso() const override { return "Bau"; }
};

class Gatto : public Animale {
public:
    using Animale::Animale;
    string verso() const override { return "Miao"; }
};

int main() {
    vector<unique_ptr<Animale>> zoo;
    zoo.push_back(make_unique<Cane>("Fido"));
    zoo.push_back(make_unique<Gatto>("Tom"));
    for (const auto& a : zoo) cout << a->parla() << endl;
    return 0;
}
```

> attenzione: una classe pensata per essere ereditata deve avere il distruttore `virtual`, altrimenti distruggendo un oggetto figlio tramite un puntatore alla madre si libera solo metà dell'oggetto. Scrivere `override` è un aiuto: se sbagli il nome o i parametri, il compilatore te lo dice.

## Leggere e scrivere file

Con `<fstream>`: `ofstream` scrive, `ifstream` legge, e si usano con `<<` e `>>` proprio come `cout` e `cin`. Il file si chiude da solo quando la variabile esce di scena.

```cpp
#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    {
        ofstream out("voti.txt");
        out << "Anna 8\nBea 9\nCarlo 6\n";
    }
    ifstream in("voti.txt");
    if (!in) {
        cout << "file non trovato" << endl;
        return 1;
    }
    string nome;
    int voto, somma = 0, n = 0;
    while (in >> nome >> voto) {
        cout << nome << ": " << voto << endl;
        somma += voto;
        n++;
    }
    cout << "media " << double(somma) / n << endl;
    return 0;
}
```

# 11 | Ricorsione e template

## Ricorsione

Una funzione che si richiama su un problema più piccolo, con un **caso base** che la ferma.

```cpp
#include <iostream>
#include <string>
using namespace std;

long long fattoriale(int n) { return n <= 1 ? 1 : n * fattoriale(n - 1); }

bool palindroma(const string& s, int i, int j) {
    if (i >= j) return true;
    return s[i] == s[j] && palindroma(s, i + 1, j - 1);
}

int main() {
    cout << fattoriale(15) << endl;
    string p = "radar";
    cout << boolalpha << palindroma(p, 0, p.size() - 1) << endl;
    return 0;
}
```

## Template: funzioni per qualsiasi tipo

Un **template** è una funzione (o classe) scritta una volta sola per tipi diversi: il compilatore crea la versione giusta per ogni tipo con cui la usi. È così che sono fatti `vector<int>`, `vector<string>`…

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

template <typename T>
T massimo(const vector<T>& v) {
    T m = v[0];
    for (const T& x : v) if (x > m) m = x;
    return m;
}

int main() {
    cout << massimo(vector<int>{3, 9, 2}) << endl;
    cout << massimo(vector<string>{"pera", "mela", "uva"}) << endl;
    return 0;
}
```

# 12 | Algoritmi, ordinamento e ricerca

## Gli algoritmi della libreria standard

`<algorithm>` contiene decine di algoritmi già pronti e velocissimi. Lavorano su un intervallo indicato da `begin()` e `end()`.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;

int main() {
    vector<int> v = {38, 27, 43, 3, 9, 82, 10};
    sort(v.begin(), v.end());
    for (int x : v) cout << x << " ";
    cout << endl;
    cout << "somma " << accumulate(v.begin(), v.end(), 0) << endl;
    cout << "massimo " << *max_element(v.begin(), v.end()) << endl;
    cout << "pari: " << count_if(v.begin(), v.end(), [](int x) { return x % 2 == 0; }) << endl;
    cout << "43 c'è? " << binary_search(v.begin(), v.end(), 43) << endl;
    sort(v.begin(), v.end(), greater<int>());
    cout << "decrescente, primo " << v[0] << endl;
    return 0;
}
```

- `sort` ordina (O(n log n)); con un terzo argomento scegli tu il criterio.
- `binary_search` funziona solo su un intervallo **già ordinato**.
- `find`, `count`, `reverse`, `min_element` e tanti altri: prima di scrivere un ciclo, cerca se c'è già l'algoritmo.

## Ordinare con un criterio

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

struct Studente { string nome; int voto; };

int main() {
    vector<Studente> s = {{"Anna", 8}, {"Bea", 9}, {"Carlo", 7}};
    sort(s.begin(), s.end(), [](const Studente& a, const Studente& b) { return a.voto > b.voto; });
    for (const auto& x : s) cout << x.nome << " " << x.voto << endl;
    return 0;
}
```

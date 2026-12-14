# Capitolo 9 — Oggetti e classi (e capitolo 10 — Ereditarietà)
from build import C, T, ts

CH = 9


def K(id, title, diff, text, ref, vis, hid, ch=CH):
    """vis/hid: liste di coppie (setup, espressione)."""
    C(f"c{ch:02}-" + id, title, ch, diff, text, ref,
      [T(setup=s, code=c) for s, c in vis], [T(setup=s, code=c) for s, c in hid])


K("contatore", "Contatore", "facile", "<p>Scrivi la classe <code>Contatore</code> con i metodi <code>clic()</code> (aumenta di 1), <code>valore()</code> (restituisce il conteggio) e <code>azzera()</code>. Un contatore nuovo vale 0.</p>", '''
class Contatore:
    def __init__(self):
        self._n = 0

    def clic(self):
        self._n += 1

    def valore(self):
        return self._n

    def azzera(self):
        self._n = 0
''', [("c = Contatore()", "c.valore()"), ("c = Contatore()\nc.clic()\nc.clic()", "c.valore()"), ("c = Contatore()\nc.clic()\nc.azzera()\nc.clic()", "c.valore()")],
  [("a = Contatore()\nb = Contatore()\na.clic()", "(a.valore(), b.valore())")])

K("cassa", "Registratore di cassa", "facile", "<p>Scrivi la classe <code>Cassa</code>: <code>aggiungi(prezzo)</code> registra un articolo, <code>totale()</code> restituisce la somma dei prezzi, <code>articoli()</code> quanti articoli sono stati registrati, <code>chiudi()</code> azzera tutto per il cliente successivo.</p>", '''
class Cassa:
    def __init__(self):
        self._totale = 0
        self._n = 0

    def aggiungi(self, prezzo):
        self._totale += prezzo
        self._n += 1

    def totale(self):
        return self._totale

    def articoli(self):
        return self._n

    def chiudi(self):
        self._totale = 0
        self._n = 0
''', [("c = Cassa()\nc.aggiungi(2.5)\nc.aggiungi(1.5)", "(c.totale(), c.articoli())"), ("c = Cassa()", "c.totale()"), ("c = Cassa()\nc.aggiungi(3)\nc.chiudi()", "(c.totale(), c.articoli())")],
  [("c = Cassa()\nfor p in [1, 2, 3]:\n    c.aggiungi(p)", "c.totale()")])

K("conto", "Conto bancario", "facile", "<p>Scrivi la classe <code>Conto</code>: il costruttore riceve il saldo iniziale (default 0); <code>deposita(x)</code>, <code>preleva(x)</code> (se il saldo non basta, il prelievo non avviene e il metodo restituisce <code>False</code>, altrimenti <code>True</code>) e <code>saldo()</code>.</p>", '''
class Conto:
    def __init__(self, saldo=0):
        self._saldo = saldo

    def deposita(self, x):
        self._saldo += x

    def preleva(self, x):
        if x > self._saldo:
            return False
        self._saldo -= x
        return True

    def saldo(self):
        return self._saldo
''', [("c = Conto(100)\nc.deposita(50)", "c.saldo()"), ("c = Conto()\nok = c.preleva(10)", "(ok, c.saldo())"), ("c = Conto(30)\nok = c.preleva(30)", "(ok, c.saldo())")],
  [("a = Conto(1)\nb = Conto(2)\na.deposita(10)", "(a.saldo(), b.saldo())")])

K("conto-movimenti", "Conto con estratto", "medio", "<p>Scrivi la classe <code>ContoCorrente</code> con <code>deposita(x)</code>, <code>preleva(x)</code> (solleva <code>ValueError</code> se il saldo non basta o se <code>x</code> non è positivo; anche <code>deposita</code> rifiuta importi non positivi), <code>saldo()</code> e <code>movimenti()</code> che restituisce la lista dei movimenti eseguiti: positivi i depositi, negativi i prelievi.</p>", '''
class ContoCorrente:
    def __init__(self):
        self._mov = []

    def deposita(self, x):
        if x <= 0:
            raise ValueError('importo non valido')
        self._mov.append(x)

    def preleva(self, x):
        if x <= 0 or x > self.saldo():
            raise ValueError('prelievo non valido')
        self._mov.append(-x)

    def saldo(self):
        return sum(self._mov)

    def movimenti(self):
        return list(self._mov)
''', [("c = ContoCorrente()\nc.deposita(100)\nc.preleva(30)", "(c.saldo(), c.movimenti())"), ("c = ContoCorrente()", "c.preleva(1)"), ("c = ContoCorrente()", "c.deposita(-5)")],
  [("c = ContoCorrente()\nc.deposita(5)\nm = c.movimenti()\nm.append(99)", "c.saldo()")])

K("frazione", "Frazione", "medio", "<p>Scrivi la classe <code>Frazione</code> con numeratore e denominatore interi (il denominatore non è zero). La frazione va sempre tenuta <b>ridotta ai minimi termini</b> e con denominatore positivo. Metodi: <code>__str__</code> (<code>'3/4'</code>, oppure solo <code>'2'</code> se il denominatore è 1), <code>__add__</code>, <code>__mul__</code> (restituiscono nuove frazioni) e <code>__eq__</code>.</p>", '''
from math import gcd

class Frazione:
    def __init__(self, num, den=1):
        if den < 0:
            num, den = -num, -den
        g = gcd(num, den) or 1
        self.num, self.den = num // g, den // g

    def __str__(self):
        return str(self.num) if self.den == 1 else f'{self.num}/{self.den}'

    def __add__(self, o):
        return Frazione(self.num * o.den + o.num * self.den, self.den * o.den)

    def __mul__(self, o):
        return Frazione(self.num * o.num, self.den * o.den)

    def __eq__(self, o):
        return self.num == o.num and self.den == o.den
''', [("f = Frazione(6, 8)", "str(f)"), ("s = Frazione(1, 2) + Frazione(1, 3)", "str(s)"), ("p = Frazione(2, 3) * Frazione(3, 2)", "str(p)")],
  [("", "Frazione(1, -2) == Frazione(-2, 4)"), ("", "str(Frazione(0, 5))"), ("", "str(Frazione(10, -4) + Frazione(1, 2))"), ("", "Frazione(1, 3) == Frazione(1, 2)")])

K("punto", "Punto", "facile", "<p>Scrivi la classe <code>Punto</code> con attributi <code>x</code> e <code>y</code>, il metodo <code>distanza(altro)</code> (distanza euclidea da un altro punto), <code>trasla(dx, dy)</code> che sposta il punto, e <code>__repr__</code> che restituisce <code>'Punto(x, y)'</code>.</p>", '''
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distanza(self, altro):
        return ((self.x - altro.x) ** 2 + (self.y - altro.y) ** 2) ** 0.5

    def trasla(self, dx, dy):
        self.x += dx
        self.y += dy

    def __repr__(self):
        return f'Punto({self.x}, {self.y})'
''', [("p = Punto(0, 0)", "p.distanza(Punto(3, 4))"), ("p = Punto(1, 2)\np.trasla(2, -1)", "(p.x, p.y)"), ("", "repr(Punto(5, -1))")],
  [("p = Punto(1, 1)\nq = Punto(1, 1)", "p.distanza(q)")])

K("rettangolo", "Rettangolo", "facile", "<p>Scrivi la classe <code>Rettangolo(base, altezza)</code> con i metodi <code>area()</code>, <code>perimetro()</code>, <code>quadrato()</code> (<code>True</code> se i lati sono uguali) e <code>scala(k)</code> che moltiplica entrambi i lati per <code>k</code>.</p>", '''
class Rettangolo:
    def __init__(self, base, altezza):
        self.base = base
        self.altezza = altezza

    def area(self):
        return self.base * self.altezza

    def perimetro(self):
        return 2 * (self.base + self.altezza)

    def quadrato(self):
        return self.base == self.altezza

    def scala(self, k):
        self.base *= k
        self.altezza *= k
''', [("r = Rettangolo(3, 4)", "(r.area(), r.perimetro())"), ("r = Rettangolo(2, 2)", "r.quadrato()"), ("r = Rettangolo(1, 3)\nr.scala(2)", "(r.area(), r.quadrato())")],
  [("r = Rettangolo(5, 1)", "r.quadrato()")])

K("pila", "Pila", "facile", "<p>Scrivi la classe <code>Pila</code> (LIFO) con <code>push(x)</code>, <code>pop()</code> (toglie e restituisce l'ultimo elemento inserito; solleva <code>IndexError</code> se la pila è vuota), <code>top()</code> (lo restituisce senza toglierlo), <code>vuota()</code> e <code>__len__</code>.</p>", '''
class Pila:
    def __init__(self):
        self._dati = []

    def push(self, x):
        self._dati.append(x)

    def pop(self):
        if not self._dati:
            raise IndexError('pila vuota')
        return self._dati.pop()

    def top(self):
        return self._dati[-1]

    def vuota(self):
        return not self._dati

    def __len__(self):
        return len(self._dati)
''', [("p = Pila()\np.push(1)\np.push(2)", "(p.pop(), p.top(), len(p))"), ("p = Pila()", "p.vuota()"), ("p = Pila()", "p.pop()")],
  [("p = Pila()\nfor x in 'abc':\n    p.push(x)", "''.join(p.pop() for _ in range(3))")])

K("coda", "Coda", "facile", "<p>Scrivi la classe <code>Coda</code> (FIFO) con <code>accoda(x)</code>, <code>servi()</code> (toglie e restituisce il <b>primo</b> elemento inserito, <code>None</code> se la coda è vuota) e <code>__len__</code>.</p>", '''
class Coda:
    def __init__(self):
        self._dati = []

    def accoda(self, x):
        self._dati.append(x)

    def servi(self):
        return self._dati.pop(0) if self._dati else None

    def __len__(self):
        return len(self._dati)
''', [("q = Coda()\nq.accoda('a')\nq.accoda('b')", "(q.servi(), len(q))"), ("q = Coda()", "q.servi()"), ("q = Coda()\nfor i in range(3):\n    q.accoda(i)", "[q.servi() for _ in range(4)]")],
  [("q = Coda()\nq.accoda(1)\nq.servi()\nq.accoda(2)", "q.servi()")])

K("studente", "Studente", "facile", "<p>Scrivi la classe <code>Studente(nome)</code> con <code>aggiungi_voto(v)</code>, <code>media()</code> (0 se non ha voti), <code>migliore()</code> (voto massimo o <code>None</code>) e <code>__str__</code> che restituisce <code>'nome (media)'</code> con la media a una cifra decimale.</p>", '''
class Studente:
    def __init__(self, nome):
        self.nome = nome
        self._voti = []

    def aggiungi_voto(self, v):
        self._voti.append(v)

    def media(self):
        return sum(self._voti) / len(self._voti) if self._voti else 0

    def migliore(self):
        return max(self._voti) if self._voti else None

    def __str__(self):
        return f'{self.nome} ({self.media():.1f})'
''', [("s = Studente('Ada')\ns.aggiungi_voto(28)\ns.aggiungi_voto(30)", "(s.media(), s.migliore())"), ("s = Studente('Bob')", "(s.media(), s.migliore(), str(s))"), ("s = Studente('Cy')\ns.aggiungi_voto(25)", "str(s)")],
  [("a = Studente('a')\nb = Studente('b')\na.aggiungi_voto(18)", "b.migliore()")])

K("orologio", "Orologio", "medio", "<p>Scrivi la classe <code>Orologio(ore, minuti)</code> con <code>avanza(minuti)</code> (fa scorrere il tempo, ripartendo da 00:00 dopo 23:59) e <code>__str__</code> che restituisce <code>'HH:MM'</code> a due cifre.</p>", '''
class Orologio:
    def __init__(self, ore, minuti):
        self._m = (ore * 60 + minuti) % 1440

    def avanza(self, minuti):
        self._m = (self._m + minuti) % 1440

    def __str__(self):
        return f'{self._m // 60:02d}:{self._m % 60:02d}'
''', [("o = Orologio(9, 5)", "str(o)"), ("o = Orologio(23, 50)\no.avanza(15)", "str(o)"), ("o = Orologio(0, 0)\no.avanza(-1)", "str(o)")],
  [("o = Orologio(12, 0)\no.avanza(60 * 24 * 3 + 1)", "str(o)")])

K("vettore", "Vettore", "medio", "<p>Scrivi la classe <code>Vettore</code> che si costruisce con una lista di numeri. Implementa <code>__add__</code> (somma componente per componente; solleva <code>ValueError</code> se le lunghezze sono diverse), <code>__mul__</code> (prodotto scalare con un altro <code>Vettore</code>), <code>__len__</code>, <code>norma()</code> e <code>__eq__</code>. Gli oggetti restituiti da <code>+</code> sono nuovi <code>Vettore</code>; <code>componenti()</code> restituisce una lista.</p>", '''
class Vettore:
    def __init__(self, comp):
        self._c = list(comp)

    def componenti(self):
        return list(self._c)

    def __len__(self):
        return len(self._c)

    def __add__(self, o):
        if len(self) != len(o):
            raise ValueError('dimensioni diverse')
        return Vettore([a + b for a, b in zip(self._c, o._c)])

    def __mul__(self, o):
        return sum(a * b for a, b in zip(self._c, o._c))

    def norma(self):
        return (self * self) ** 0.5

    def __eq__(self, o):
        return self._c == o._c
''', [("v = Vettore([1, 2]) + Vettore([3, 4])", "v.componenti()"), ("", "Vettore([1, 2, 3]) * Vettore([4, 5, 6])"), ("", "Vettore([1]) + Vettore([1, 2])")],
  [("", "Vettore([3, 4]).norma()"), ("", "Vettore([1, 2]) == Vettore([1, 2])"), ("", "len(Vettore([]))")])

K("termostato", "Termostato", "facile", "<p>Scrivi la classe <code>Termostato(minimo, massimo)</code> con temperatura iniziale uguale a <code>minimo</code>; <code>alza(g)</code> e <code>abbassa(g)</code> cambiano la temperatura senza mai uscire dall'intervallo (si fermano al limite); <code>temperatura()</code> la restituisce.</p>", '''
class Termostato:
    def __init__(self, minimo, massimo):
        self.minimo, self.massimo = minimo, massimo
        self._t = minimo

    def alza(self, g):
        self._t = min(self.massimo, self._t + g)

    def abbassa(self, g):
        self._t = max(self.minimo, self._t - g)

    def temperatura(self):
        return self._t
''', [("t = Termostato(16, 26)\nt.alza(3)", "t.temperatura()"), ("t = Termostato(16, 26)\nt.alza(100)", "t.temperatura()"), ("t = Termostato(16, 26)\nt.alza(5)\nt.abbassa(20)", "t.temperatura()")],
  [("t = Termostato(0, 1)", "t.temperatura()")])

K("inventario", "Inventario", "medio", "<p>Scrivi la classe <code>Inventario</code> con <code>aggiungi(nome, quantita)</code> (somma alla quantità già presente), <code>rimuovi(nome, quantita)</code> (solleva <code>KeyError</code> se il prodotto non c'è e <code>ValueError</code> se la quantità non basta; se arriva a 0 il prodotto sparisce), <code>quantita(nome)</code> (0 se assente) e <code>prodotti()</code> (lista ordinata dei nomi).</p>", '''
class Inventario:
    def __init__(self):
        self._q = {}

    def aggiungi(self, nome, quantita):
        self._q[nome] = self._q.get(nome, 0) + quantita

    def rimuovi(self, nome, quantita):
        if nome not in self._q:
            raise KeyError(nome)
        if self._q[nome] < quantita:
            raise ValueError('quantità insufficiente')
        self._q[nome] -= quantita
        if self._q[nome] == 0:
            del self._q[nome]

    def quantita(self, nome):
        return self._q.get(nome, 0)

    def prodotti(self):
        return sorted(self._q)
''', [("i = Inventario()\ni.aggiungi('viti', 10)\ni.aggiungi('viti', 5)\ni.rimuovi('viti', 3)", "i.quantita('viti')"), ("i = Inventario()", "i.rimuovi('x', 1)"), ("i = Inventario()\ni.aggiungi('b', 1)\ni.aggiungi('a', 2)\ni.rimuovi('b', 1)", "i.prodotti()")],
  [("i = Inventario()\ni.aggiungi('a', 1)", "i.rimuovi('a', 2)"), ("i = Inventario()", "i.quantita('z')")])

K("data", "Data", "difficile", "<p>Scrivi la classe <code>Data(g, m, a)</code> con <code>bisestile()</code>, <code>domani()</code> (restituisce una <b>nuova</b> <code>Data</code>), <code>__str__</code> (<code>'GG/MM/AAAA'</code> con zeri) e <code>__lt__</code> per confrontare due date.</p>", '''
class Data:
    def __init__(self, g, m, a):
        self.g, self.m, self.a = g, m, a

    def bisestile(self):
        return self.a % 4 == 0 and (self.a % 100 != 0 or self.a % 400 == 0)

    def _giorni(self):
        if self.m == 2:
            return 29 if self.bisestile() else 28
        return 30 if self.m in (4, 6, 9, 11) else 31

    def domani(self):
        if self.g < self._giorni():
            return Data(self.g + 1, self.m, self.a)
        if self.m < 12:
            return Data(1, self.m + 1, self.a)
        return Data(1, 1, self.a + 1)

    def __str__(self):
        return f'{self.g:02d}/{self.m:02d}/{self.a:04d}'

    def __lt__(self, o):
        return (self.a, self.m, self.g) < (o.a, o.m, o.g)
''', [("d = Data(28, 2, 2024)", "str(d.domani())"), ("d = Data(31, 12, 2025)", "str(d.domani())"), ("", "Data(1, 1, 2020) < Data(31, 12, 2019)")],
  [("d = Data(28, 2, 2023)\ne = d.domani()", "(str(d), str(e))"), ("", "sorted([Data(2, 1, 2020), Data(1, 1, 2020)])[0].g"), ("", "Data(1, 1, 1900).bisestile()")])

K("polinomio", "Polinomio", "difficile", "<p>Scrivi la classe <code>Polinomio</code> costruita con la lista dei coefficienti dal grado <b>0</b> in su (<code>[1, 0, 2]</code> = 1 + 2x²). Metodi: <code>valuta(x)</code>, <code>grado()</code> (indice dell'ultimo coefficiente non nullo; 0 per il polinomio nullo), <code>__add__</code> (nuovo polinomio) e <code>derivata()</code> (nuovo polinomio). <code>coeff()</code> restituisce la lista dei coefficienti senza zeri finali (ma almeno <code>[0]</code>).</p>", '''
class Polinomio:
    def __init__(self, coeff):
        c = list(coeff)
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self._c = c or [0]

    def coeff(self):
        return list(self._c)

    def valuta(self, x):
        return sum(a * x ** i for i, a in enumerate(self._c))

    def grado(self):
        return len(self._c) - 1

    def __add__(self, o):
        n = max(len(self._c), len(o._c))
        a = self._c + [0] * (n - len(self._c))
        b = o._c + [0] * (n - len(o._c))
        return Polinomio([x + y for x, y in zip(a, b)])

    def derivata(self):
        return Polinomio([i * a for i, a in enumerate(self._c)][1:])
''', [("p = Polinomio([1, 0, 2])", "(p.valuta(3), p.grado())"), ("p = Polinomio([1, 2]) + Polinomio([0, -2, 5])", "p.coeff()"), ("p = Polinomio([5, 3, 1])", "p.derivata().coeff()")],
  [("p = Polinomio([0, 0, 0])", "(p.coeff(), p.grado())"), ("p = Polinomio([1, 1]) + Polinomio([-1, -1])", "p.coeff()"), ("", "Polinomio([7]).derivata().coeff()")])

K("carrello", "Carrello della spesa", "medio", "<p>Scrivi la classe <code>Carrello</code> con <code>aggiungi(prodotto, prezzo, quantita=1)</code>, <code>totale()</code> (arrotondato a 2 decimali), <code>rimuovi(prodotto)</code> (toglie tutte le unità; nessun errore se assente) e <code>__len__</code> (numero totale di pezzi).</p>", '''
class Carrello:
    def __init__(self):
        self._voci = {}

    def aggiungi(self, prodotto, prezzo, quantita=1):
        _, q = self._voci.get(prodotto, (prezzo, 0))
        self._voci[prodotto] = (prezzo, q + quantita)

    def rimuovi(self, prodotto):
        self._voci.pop(prodotto, None)

    def totale(self):
        return round(sum(p * q for p, q in self._voci.values()), 2)

    def __len__(self):
        return sum(q for _, q in self._voci.values())
''', [("c = Carrello()\nc.aggiungi('pane', 1.2, 2)\nc.aggiungi('latte', 0.99)", "(c.totale(), len(c))"), ("c = Carrello()", "(c.totale(), len(c))"), ("c = Carrello()\nc.aggiungi('a', 1)\nc.aggiungi('a', 1)\nc.rimuovi('a')", "len(c)")],
  [("c = Carrello()\nc.rimuovi('x')\nc.aggiungi('x', 0.1, 3)", "c.totale()")])

K("matrice-classe", "Classe Matrice", "difficile", "<p>Scrivi la classe <code>Matrice</code> costruita da una lista di liste. Metodi: <code>dimensioni()</code> (tupla righe, colonne), <code>trasposta()</code> (nuova <code>Matrice</code>), <code>__add__</code>, <code>__getitem__</code> che accetta una tupla <code>(i, j)</code> (<code>m[1, 2]</code>), e <code>righe()</code> che restituisce una copia della lista di liste.</p>", '''
class Matrice:
    def __init__(self, righe):
        self._r = [list(r) for r in righe]

    def righe(self):
        return [list(r) for r in self._r]

    def dimensioni(self):
        return len(self._r), len(self._r[0]) if self._r else 0

    def trasposta(self):
        return Matrice([list(c) for c in zip(*self._r)])

    def __add__(self, o):
        return Matrice([[a + b for a, b in zip(x, y)] for x, y in zip(self._r, o._r)])

    def __getitem__(self, ij):
        i, j = ij
        return self._r[i][j]
''', [("m = Matrice([[1, 2, 3], [4, 5, 6]])", "(m.dimensioni(), m[1, 2])"), ("m = Matrice([[1, 2], [3, 4]]).trasposta()", "m.righe()"), ("m = Matrice([[1, 1]]) + Matrice([[2, 3]])", "m.righe()")],
  [("l = [[1]]\nm = Matrice(l)\nl[0][0] = 9", "m[0, 0]")])

K("comparable", "Oggetti confrontabili", "medio", "<p>Scrivi la classe <code>Giocatore(nome, punti)</code> che si possa confrontare: <code>a &lt; b</code> se <code>a</code> ha meno punti (a parità, se il nome viene <b>dopo</b> in ordine alfabetico), e <code>a == b</code> se hanno stessi nome e punti. Così <code>sorted</code> e <code>max</code> funzionano direttamente.</p>", '''
class Giocatore:
    def __init__(self, nome, punti):
        self.nome = nome
        self.punti = punti

    def __lt__(self, o):
        return (self.punti, o.nome) < (o.punti, self.nome)

    def __eq__(self, o):
        return (self.nome, self.punti) == (o.nome, o.punti)
''', [("", "Giocatore('Ada', 10) < Giocatore('Bob', 12)"), ("g = [Giocatore('Ada', 5), Giocatore('Cy', 9), Giocatore('Bob', 9)]", "max(g).nome"), ("", "Giocatore('a', 1) == Giocatore('a', 1)")],
  [("g = [Giocatore('Z', 1), Giocatore('A', 1)]", "[x.nome for x in sorted(g)]"), ("", "Giocatore('a', 1) == Giocatore('b', 1)")])

K("attributo-classe", "Contare le istanze", "medio", "<p>Scrivi la classe <code>Biglietto</code>: ogni nuovo biglietto riceve un numero progressivo (1, 2, 3, …) nell'attributo <code>numero</code>. Usa un <b>attributo di classe</b> <code>emessi</code> che conta quanti biglietti sono stati creati in tutto.</p>", '''
class Biglietto:
    emessi = 0

    def __init__(self):
        Biglietto.emessi += 1
        self.numero = Biglietto.emessi
''', [("a = Biglietto()\nb = Biglietto()", "(a.numero, b.numero, Biglietto.emessi)"), ("", "Biglietto().numero"), ("x = [Biglietto() for _ in range(5)]", "x[-1].numero - x[0].numero")],
  [("Biglietto()\nBiglietto()", "Biglietto.emessi")])

K("str-repr", "Stampare un oggetto", "facile", "<p>Scrivi la classe <code>Libro(titolo, autore, anno)</code> con <code>__str__</code> che restituisce <code>'Titolo di Autore (anno)'</code> e <code>__repr__</code> che restituisce <code>\"Libro('Titolo', 'Autore', anno)\"</code> (usa <code>repr</code> per titolo e autore).</p>", '''
class Libro:
    def __init__(self, titolo, autore, anno):
        self.titolo, self.autore, self.anno = titolo, autore, anno

    def __str__(self):
        return f'{self.titolo} di {self.autore} ({self.anno})'

    def __repr__(self):
        return f'Libro({self.titolo!r}, {self.autore!r}, {self.anno})'
''', [("l = Libro('Il nome della rosa', 'Eco', 1980)", "str(l)"), ("l = Libro('Python', 'Horstmann', 2013)", "repr(l)"), ("", "str([Libro('A', 'B', 1)])")],
  [("", "repr(Libro(\"L'isola\", 'X', 2000))")])

K("biblioteca", "Biblioteca", "difficile", "<p>Scrivi la classe <code>Biblioteca</code>: <code>aggiungi(titolo)</code> aggiunge una copia del libro; <code>presta(titolo, persona)</code> presta una copia disponibile (restituisce <code>False</code> se non ce ne sono); <code>restituisci(titolo, persona)</code>; <code>disponibili(titolo)</code> quante copie sono in sede; <code>prestiti(persona)</code> lista ordinata dei titoli che ha in prestito.</p>", '''
class Biblioteca:
    def __init__(self):
        self._copie = {}
        self._prestiti = {}

    def aggiungi(self, titolo):
        self._copie[titolo] = self._copie.get(titolo, 0) + 1

    def presta(self, titolo, persona):
        if self._copie.get(titolo, 0) == 0:
            return False
        self._copie[titolo] -= 1
        self._prestiti.setdefault(persona, []).append(titolo)
        return True

    def restituisci(self, titolo, persona):
        self._prestiti[persona].remove(titolo)
        self._copie[titolo] += 1

    def disponibili(self, titolo):
        return self._copie.get(titolo, 0)

    def prestiti(self, persona):
        return sorted(self._prestiti.get(persona, []))
''', [("b = Biblioteca()\nb.aggiungi('Dune')\nok = b.presta('Dune', 'Ada')\nko = b.presta('Dune', 'Bob')", "(ok, ko, b.disponibili('Dune'))"),
      ("b = Biblioteca()\nb.aggiungi('X')\nb.presta('X', 'Ada')\nb.restituisci('X', 'Ada')", "(b.disponibili('X'), b.prestiti('Ada'))"),
      ("b = Biblioteca()", "b.prestiti('Nessuno')")],
  [("b = Biblioteca()\nfor t in ['B', 'A', 'B']:\n    b.aggiungi(t)\nb.presta('B', 'p')\nb.presta('A', 'p')\nb.presta('B', 'p')", "(b.prestiti('p'), b.disponibili('B'))")])

# ---------------------------------------------------------------- capitolo 10: ereditarietà
K("domanda", "Domanda e risposta", "medio", "<p>Scrivi la classe <code>Domanda(testo, risposta)</code> con <code>controlla(r)</code> (<code>True</code> se <code>r</code> coincide con la risposta ignorando spazi iniziali/finali e maiuscole) e <code>mostra()</code> che restituisce il testo. Poi la sottoclasse <code>DomandaScelta(testo, opzioni, corretta)</code> dove <code>corretta</code> è l'indice (da 1) dell'opzione giusta: <code>mostra()</code> restituisce il testo seguito, su righe separate da <code>'\\n'</code>, dalle opzioni numerate <code>'1. …'</code>; <code>controlla(r)</code> confronta con il numero dell'opzione giusta come stringa. Usa <code>super()</code>.</p>", '''
class Domanda:
    def __init__(self, testo, risposta):
        self.testo = testo
        self.risposta = risposta

    def controlla(self, r):
        return r.strip().lower() == str(self.risposta).strip().lower()

    def mostra(self):
        return self.testo


class DomandaScelta(Domanda):
    def __init__(self, testo, opzioni, corretta):
        super().__init__(testo, str(corretta))
        self.opzioni = opzioni

    def mostra(self):
        righe = [super().mostra()] + [f'{i}. {o}' for i, o in enumerate(self.opzioni, 1)]
        return '\\n'.join(righe)
''', [("d = Domanda('Chi ha creato Python?', 'Guido van Rossum')", "(d.controlla(' guido VAN rossum '), d.controlla('Guido'))"),
      ("d = DomandaScelta('2+2?', ['3', '4', '5'], 2)", "d.mostra()"), ("d = DomandaScelta('2+2?', ['3', '4'], 2)", "(d.controlla('2'), d.controlla('4'))")],
  [("", "issubclass(DomandaScelta, Domanda)"), ("d = DomandaScelta('x', [], 1)", "d.mostra()")], ch=10)

K("forme", "Gerarchia di forme", "medio", "<p>Scrivi la classe base <code>Forma</code> con il metodo <code>area()</code> che restituisce 0 e <code>descrivi()</code> che restituisce <code>f'{nome}: area {area:.2f}'</code> dove il nome è <code>type(self).__name__</code>. Poi le sottoclassi <code>Cerchio(r)</code>, <code>Rettangolo(b, h)</code> e <code>Quadrato(l)</code> (sottoclasse di <code>Rettangolo</code>) che ridefiniscono <code>area()</code>. Usa <code>math.pi</code>.</p>", '''
import math

class Forma:
    def area(self):
        return 0

    def descrivi(self):
        return f'{type(self).__name__}: area {self.area():.2f}'


class Cerchio(Forma):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


class Rettangolo(Forma):
    def __init__(self, b, h):
        self.b, self.h = b, h

    def area(self):
        return self.b * self.h


class Quadrato(Rettangolo):
    def __init__(self, l):
        super().__init__(l, l)
''', [("", "Cerchio(1).descrivi()"), ("", "[f.descrivi() for f in [Rettangolo(2, 3), Quadrato(4)]]"), ("", "(isinstance(Quadrato(1), Rettangolo), isinstance(Cerchio(1), Rettangolo))")],
  [("", "Forma().descrivi()"), ("", "sorted([Cerchio(1), Quadrato(1), Rettangolo(1, 5)], key=lambda f: f.area())[0].descrivi()")], ch=10)

K("dipendenti", "Dipendenti e manager", "medio", "<p>Scrivi <code>Dipendente(nome, stipendio)</code> con <code>paga()</code> che restituisce lo stipendio. La sottoclasse <code>Manager(nome, stipendio, bonus)</code> ridefinisce <code>paga()</code> aggiungendo il bonus (chiamando <code>super().paga()</code>). Scrivi poi la funzione <code>monte_salari(persone)</code> che somma le paghe di una lista mista.</p>", '''
class Dipendente:
    def __init__(self, nome, stipendio):
        self.nome = nome
        self.stipendio = stipendio

    def paga(self):
        return self.stipendio


class Manager(Dipendente):
    def __init__(self, nome, stipendio, bonus):
        super().__init__(nome, stipendio)
        self.bonus = bonus

    def paga(self):
        return super().paga() + self.bonus


def monte_salari(persone):
    return sum(p.paga() for p in persone)
''', [("", "Manager('Ada', 3000, 500).paga()"), ("", "monte_salari([Dipendente('a', 1000), Manager('b', 2000, 100)])"), ("", "monte_salari([])")],
  [("m = Manager('x', 1, 1)", "(isinstance(m, Dipendente), m.nome)")], ch=10)

K("animali", "Versi degli animali", "facile", "<p>Scrivi la classe <code>Animale(nome)</code> con <code>verso()</code> che restituisce <code>'...'</code> e <code>parla()</code> che restituisce <code>f'{nome} dice {verso}'</code>. Poi <code>Cane</code> (verso <code>'Bau'</code>) e <code>Gatto</code> (verso <code>'Miao'</code>) che ridefiniscono solo <code>verso()</code>.</p>", '''
class Animale:
    def __init__(self, nome):
        self.nome = nome

    def verso(self):
        return '...'

    def parla(self):
        return f'{self.nome} dice {self.verso()}'


class Cane(Animale):
    def verso(self):
        return 'Bau'


class Gatto(Animale):
    def verso(self):
        return 'Miao'
''', [("", "Cane('Fido').parla()"), ("", "[a.parla() for a in [Gatto('Tom'), Animale('Nemo')]]"), ("", "isinstance(Gatto('x'), Animale)")],
  [("", "Cane('a').verso() + Gatto('b').verso()")], ch=10)

K("conto-risparmio", "Conto di risparmio", "medio", "<p>Scrivi <code>Conto(saldo=0)</code> con <code>deposita(x)</code>, <code>preleva(x)</code> (solleva <code>ValueError</code> se il saldo non basta) e <code>saldo()</code>. Poi <code>ContoRisparmio(saldo, tasso)</code> che aggiunge <code>matura()</code> (accredita gli interessi: <code>saldo · tasso / 100</code>) e permette al massimo <b>3 prelievi</b>: dal quarto in poi <code>preleva</code> solleva <code>ValueError</code>.</p>", '''
class Conto:
    def __init__(self, saldo=0):
        self._saldo = saldo

    def deposita(self, x):
        self._saldo += x

    def preleva(self, x):
        if x > self._saldo:
            raise ValueError('saldo insufficiente')
        self._saldo -= x

    def saldo(self):
        return self._saldo


class ContoRisparmio(Conto):
    def __init__(self, saldo, tasso):
        super().__init__(saldo)
        self.tasso = tasso
        self._prelievi = 0

    def matura(self):
        self.deposita(self._saldo * self.tasso / 100)

    def preleva(self, x):
        if self._prelievi >= 3:
            raise ValueError('troppi prelievi')
        super().preleva(x)
        self._prelievi += 1
''', [("c = ContoRisparmio(1000, 2)\nc.matura()", "c.saldo()"), ("c = ContoRisparmio(100, 0)\nfor _ in range(3):\n    c.preleva(1)", "c.saldo()"), ("c = ContoRisparmio(100, 0)\nfor _ in range(3):\n    c.preleva(1)", "c.preleva(1)")],
  [("c = Conto(5)", "c.preleva(6)"), ("", "issubclass(ContoRisparmio, Conto)")], ch=10)

K("veicoli", "Veicoli e pedaggi", "facile", "<p>Scrivi <code>Veicolo(targa)</code> con <code>pedaggio(km)</code> che restituisce <code>0.10 · km</code> e <code>__str__</code> che restituisce <code>f'{tipo} {targa}'</code> dove il tipo è il nome della classe. Le sottoclassi <code>Moto</code> (pedaggio a metà prezzo) e <code>Camion(targa, assi)</code> (pedaggio moltiplicato per il numero di assi). Arrotonda i pedaggi a 2 decimali.</p>", '''
class Veicolo:
    def __init__(self, targa):
        self.targa = targa

    def pedaggio(self, km):
        return round(0.10 * km, 2)

    def __str__(self):
        return f'{type(self).__name__} {self.targa}'


class Moto(Veicolo):
    def pedaggio(self, km):
        return round(super().pedaggio(km) / 2, 2)


class Camion(Veicolo):
    def __init__(self, targa, assi):
        super().__init__(targa)
        self.assi = assi

    def pedaggio(self, km):
        return round(super().pedaggio(km) * self.assi, 2)
''', [("", "Veicolo('AB123CD').pedaggio(100)"), ("", "(Moto('X').pedaggio(30), Camion('Y', 4).pedaggio(30))"), ("", "str(Camion('ZZ', 2))")],
  [("", "[str(v) for v in [Moto('a'), Veicolo('b')]]")], ch=10)

K("polimorfismo-lista", "Polimorfismo", "medio", "<p>Scrivi la classe base <code>Pagamento(importo)</code> con <code>commissione()</code> che restituisce 0 e <code>totale()</code> = importo + commissione. Sottoclassi: <code>Carta</code> (commissione 1.5% dell'importo), <code>Bonifico</code> (commissione fissa 1 €), <code>Contanti</code> (nessuna commissione, nessun metodo ridefinito). Poi <code>incasso(pagamenti)</code> restituisce la somma dei totali arrotondata a 2 decimali.</p>", '''
class Pagamento:
    def __init__(self, importo):
        self.importo = importo

    def commissione(self):
        return 0

    def totale(self):
        return self.importo + self.commissione()


class Carta(Pagamento):
    def commissione(self):
        return self.importo * 0.015


class Bonifico(Pagamento):
    def commissione(self):
        return 1


class Contanti(Pagamento):
    pass


def incasso(pagamenti):
    return round(sum(p.totale() for p in pagamenti), 2)
''', [("", "incasso([Carta(100), Bonifico(50), Contanti(10)])"), ("", "Carta(200).commissione()"), ("", "incasso([])")],
  [("", "isinstance(Contanti(1), Pagamento) and Contanti(5).totale() == 5")], ch=10)

K("abstract", "Metodo da ridefinire", "medio", "<p>Scrivi la classe base <code>Sensore(nome)</code> con il metodo <code>leggi()</code> che solleva <code>NotImplementedError</code> e <code>rapporto()</code> che restituisce <code>f'{nome}: {leggi()}'</code>. Poi <code>Termometro(nome, gradi)</code> e <code>Igrometro(nome, umidita)</code>: il primo legge <code>f'{gradi}°C'</code>, il secondo <code>f'{umidita}%'</code>.</p>", '''
class Sensore:
    def __init__(self, nome):
        self.nome = nome

    def leggi(self):
        raise NotImplementedError

    def rapporto(self):
        return f'{self.nome}: {self.leggi()}'


class Termometro(Sensore):
    def __init__(self, nome, gradi):
        super().__init__(nome)
        self.gradi = gradi

    def leggi(self):
        return f'{self.gradi}°C'


class Igrometro(Sensore):
    def __init__(self, nome, umidita):
        super().__init__(nome)
        self.umidita = umidita

    def leggi(self):
        return f'{self.umidita}%'
''', [("", "Termometro('salotto', 21).rapporto()"), ("", "Igrometro('bagno', 60).rapporto()"), ("", "Sensore('x').rapporto()")],
  [("", "[s.leggi() for s in [Termometro('a', -3), Igrometro('b', 0)]]")], ch=10)

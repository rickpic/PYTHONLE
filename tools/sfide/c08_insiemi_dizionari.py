# Capitolo 8 — Insiemi e dizionari
from build import C, T, ts, rng

CH = 8


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c08-" + id, title, CH, diff, text, ref, tests, hidden)


# ---------------------------------------------------------------- famiglia: raggruppa parole per criterio
CRIT = [
    ("lunghezza", "la lunghezza della parola", "len(p)"),
    ("iniziale", "la lettera iniziale (minuscola)", "p[0].lower()"),
    ("finale", "l'ultima lettera (minuscola)", "p[-1].lower()"),
    ("vocali", "il numero di vocali della parola", "sum(c in 'aeiouAEIOU' for c in p)"),
    ("lettere", "l'insieme delle lettere (come <code>frozenset</code> della parola in minuscolo): così finiscono insieme le parole fatte con le stesse lettere", "frozenset(p.lower())"),
    ("ordinata", "la parola con le lettere in ordine alfabetico (gli anagrammi finiscono insieme)", "''.join(sorted(p))"),
]
PAROLE = [["casa", "cane", "gatto", "Arco", "sole", "oca", "amor", "roma", "mora"], [], ["x"], ["aa", "a", "aaa", "b", "Aa"],
          ["serra", "nodo", "trama", "vaso", "pass", "rete", "tre", "ter"]]
for slug, desc, key in CRIT:
    C(f"c08-raggruppa-{slug}", f"Raggruppa per {slug}", CH, "facile" if slug in ("lunghezza", "iniziale", "finale") else "medio",
      f"<p>Scrivi <code>raggruppa(parole)</code> che restituisce un dizionario: per chiave {desc}, per valore la lista delle parole con quella chiave, nell'ordine in cui compaiono.</p>",
      f"def raggruppa(parole):\n    d = {{}}\n    for p in parole:\n        d.setdefault({key}, []).append(p)\n    return d\n",
      ts(*[(l,) for l in PAROLE[:3]]), ts(*[(l,) for l in PAROLE[3:]])) if slug != "lettere" else None

# ---------------------------------------------------------------- insiemi
E("comuni", "Elementi in comune", "facile", "<p>Scrivi <code>comuni(a, b)</code> che restituisce la lista <b>ordinata</b> degli elementi presenti in entrambe le liste, senza ripetizioni.</p>", '''
def comuni(a, b):
    return sorted(set(a) & set(b))
''', ts(([1, 2, 2, 3], [2, 3, 4]), ([], [1]), (["a", "b"], ["c"])), ts(([5, 5, 5], [5]), (list(range(10)), list(range(5, 15)))))

E("solo-uno", "In una sola lista", "facile", "<p>Scrivi <code>esclusivi(a, b)</code> che restituisce l'<b>insieme</b> degli elementi che stanno in una sola delle due liste (differenza simmetrica).</p>", '''
def esclusivi(a, b):
    return set(a) ^ set(b)
''', ts(([1, 2, 3], [2, 3, 4]), ([], []), ([1, 1], [1])), ts((["x", "y"], ["z"]),))

E("mancanti", "Chi manca", "facile", "<p>Scrivi <code>mancanti(iscritti, presenti)</code> che restituisce la lista ordinata degli iscritti che non sono tra i presenti.</p>", '''
def mancanti(iscritti, presenti):
    return sorted(set(iscritti) - set(presenti))
''', ts((["Ada", "Bob", "Cy"], ["Bob"]), ([], ["x"]), (["a"], ["a"])), ts((["z", "a", "m", "a"], ["m", "q"]),))

E("in-tutte", "In tutte le liste", "medio", "<p>Scrivi <code>in_tutte(liste)</code> che riceve una lista (non vuota) di liste e restituisce l'insieme degli elementi presenti in <b>tutte</b>.</p>", '''
def in_tutte(liste):
    r = set(liste[0])
    for l in liste[1:]:
        r &= set(l)
    return r
''', ts(([[1, 2, 3], [2, 3], [3, 2, 5]],), ([[1, 2]],), ([[1], [2]],)), ts(([[], [1]],), ([["a", "b"], ["b", "a"], ["a", "b", "c"]],)))

E("lettere-comuni", "Lettere comuni", "facile", "<p>Scrivi <code>lettere_comuni(parole)</code> che restituisce la stringa (in ordine alfabetico) delle lettere che compaiono in <b>tutte</b> le parole della lista non vuota.</p>", '''
def lettere_comuni(parole):
    r = set(parole[0])
    for p in parole[1:]:
        r &= set(p)
    return ''.join(sorted(r))
''', ts((["casa", "sacco", "sala"],), (["abc"],), (["ab", "cd"],)), ts((["programma", "grammatica", "gramo"],),))

E("pangramma", "Pangramma", "facile", "<p>Una frase è un <b>pangramma</b> se contiene tutte le 26 lettere dell'alfabeto inglese (maiuscole o minuscole). Scrivi <code>pangramma(frase)</code>.</p>", '''
def pangramma(frase):
    return set('abcdefghijklmnopqrstuvwxyz') <= set(frase.lower())
''', ts("The quick brown fox jumps over the lazy dog", "ciao", ""), ts("Pack my box with five dozen liquor jugs!", "abcdefghijklmnopqrstuvwxy"))

E("lettere-mancanti", "Lettere che mancano", "facile", "<p>Scrivi <code>mancano(frase)</code> che restituisce la stringa ordinata delle lettere minuscole dell'alfabeto inglese che <b>non</b> compaiono nella frase (ignorando maiuscole/minuscole).</p>", '''
def mancano(frase):
    return ''.join(sorted(set('abcdefghijklmnopqrstuvwxyz') - set(frase.lower())))
''', ts("ciao mondo", "", "The quick brown fox jumps over the lazy dog"), ts("abc xyz",))

E("unici-parole", "Parole distinte", "facile", "<p>Scrivi <code>quante_distinte(frase)</code> che conta le parole distinte della frase, ignorando maiuscole/minuscole.</p>", '''
def quante_distinte(frase):
    return len({p.lower() for p in frase.split()})
''', ts("il gatto e IL cane", "", "a a a"), ts("Uno due Tre uno DUE tre quattro",))

E("sottoinsieme", "È contenuto?", "facile", "<p>Scrivi <code>contenuto(a, b)</code> che restituisce <code>True</code> se ogni elemento della lista <code>a</code> compare anche nella lista <code>b</code>.</p>", '''
def contenuto(a, b):
    return set(a) <= set(b)
''', ts(([1, 2], [3, 2, 1]), ([1, 4], [1, 2]), ([], [])), ts(([1, 1, 1], [1]), (["a"], [])))

E("disgiunti", "Nessun elemento in comune", "facile", "<p>Scrivi <code>disgiunti(a, b)</code> che restituisce <code>True</code> se le due liste non hanno elementi in comune (usa <code>isdisjoint</code>).</p>", '''
def disgiunti(a, b):
    return set(a).isdisjoint(b)
''', ts(([1, 2], [3]), ([1, 2], [2]), ([], [1])), ts((["a"], ["A"]),))

E("doppioni", "C'è un doppione?", "facile", "<p>Scrivi <code>ha_doppioni(lista)</code> che restituisce <code>True</code> se qualche elemento compare più di una volta (confronta <code>len</code> della lista e dell'insieme).</p>", '''
def ha_doppioni(lista):
    return len(set(lista)) < len(lista)
''', ts(([1, 2, 3, 1],), ([1, 2, 3],), ([],)), ts((["a", "A"],), ([0, 0],)))

E("primo-doppione", "Il primo che si ripete", "medio", "<p>Scrivi <code>primo_ripetuto(lista)</code> che restituisce il primo elemento che, scorrendo la lista, si è già visto prima; <code>None</code> se non ce n'è. Usa un insieme dei già visti.</p>", '''
def primo_ripetuto(lista):
    visti = set()
    for x in lista:
        if x in visti:
            return x
        visti.add(x)
    return None
''', ts(([3, 1, 4, 1, 5, 3],), ([1, 2, 3],), ([],)), ts((["a", "b", "b", "a"],), ([7, 7],)))

E("insieme-potenza", "Tutti i sottoinsiemi", "difficile", "<p>Scrivi <code>sottoinsiemi(lista)</code> che restituisce la lista di tutti i sottoinsiemi della lista (elementi distinti) come liste, costruendoli così: parti da <code>[[]]</code> e per ogni elemento <code>x</code> aggiungi in fondo una copia di ogni sottoinsieme già trovato con <code>x</code> aggiunto. Esempio: <code>[1, 2]</code> → <code>[[], [1], [2], [1, 2]]</code>.</p>", '''
def sottoinsiemi(lista):
    r = [[]]
    for x in lista:
        r = r + [s + [x] for s in r]
    return r
''', ts(([1, 2],), ([],), (["a"],)), ts(([1, 2, 3],),))

# ---------------------------------------------------------------- dizionari: conteggi
E("freq-caratteri", "Frequenza dei caratteri", "facile", "<p>Scrivi <code>frequenze(s)</code> che restituisce un dizionario <code>carattere → numero di volte</code> per tutti i caratteri della stringa.</p>", '''
def frequenze(s):
    d = {}
    for c in s:
        d[c] = d.get(c, 0) + 1
    return d
''', ts("banana", "", "aAa"), ts("mississippi", "  "))

E("freq-parole", "Frequenza delle parole", "facile", "<p>Scrivi <code>conta_parole(testo)</code> che restituisce un dizionario <code>parola (minuscola) → occorrenze</code>.</p>", '''
def conta_parole(testo):
    d = {}
    for p in testo.lower().split():
        d[p] = d.get(p, 0) + 1
    return d
''', ts("Il gatto e il cane", "", "a A a"), ts("uno due tre due tre tre",))

E("freq-lettere-solo", "Solo le lettere", "facile", "<p>Scrivi <code>conta_lettere(s)</code> che restituisce un dizionario <code>lettera minuscola → conteggio</code> considerando solo le lettere (maiuscole contate come minuscole).</p>", '''
def conta_lettere(s):
    d = {}
    for c in s.lower():
        if c.isalpha():
            d[c] = d.get(c, 0) + 1
    return d
''', ts("Ciao, Mondo!", "", "123"), ts("AaBbCc",))

E("piu-comune", "La parola più comune", "medio", "<p>Scrivi <code>piu_comune(testo)</code> che restituisce la parola (in minuscolo) più frequente; a parità, quella che compare <b>prima</b> nel testo.</p>", '''
def piu_comune(testo):
    parole = testo.lower().split()
    d = {}
    for p in parole:
        d[p] = d.get(p, 0) + 1
    return max(d, key=d.get)
''', ts("il gatto e il cane e il topo", "uno due", "a b b a c"), ts("x",))

E("top-k", "Le k più frequenti", "medio", "<p>Scrivi <code>top(lista, k)</code> che restituisce la lista dei <code>k</code> elementi più frequenti, in ordine di frequenza decrescente e, a parità, di <b>valore crescente</b>.</p>", '''
def top(lista, k):
    d = {}
    for x in lista:
        d[x] = d.get(x, 0) + 1
    return sorted(d, key=lambda x: (-d[x], x))[:k]
''', ts(([1, 1, 2, 2, 2, 3], 2), ([], 3), ([5, 4, 4, 5, 6], 3)), ts((["b", "a", "c", "a"], 1),))

E("istogramma-dict", "Dal dizionario all'istogramma", "facile", "<p>Scrivi <code>barre(d)</code>: <code>d</code> ha chiavi stringa e valori interi. Restituisci una lista di stringhe <code>'chiave: ###'</code> (tanti <code>#</code> quanto il valore), in ordine alfabetico di chiave.</p>", '''
def barre(d):
    return [f'{k}: ' + '#' * d[k] for k in sorted(d)]
''', ts(({"b": 2, "a": 3},), ({},), ({"x": 0},)), ts(({"z": 1, "m": 4, "a": 2},),))

# ---------------------------------------------------------------- dizionari: trasformazioni
E("inverti", "Inverti il dizionario", "facile", "<p>Scrivi <code>inverti(d)</code> che restituisce il dizionario con chiavi e valori scambiati (i valori di <code>d</code> sono tutti diversi).</p>", '''
def inverti(d):
    return {v: k for k, v in d.items()}
''', ts(({"a": 1, "b": 2},), ({},), ({1: "x"},)), ts(({"uno": 1, "due": 2, "tre": 3},),))

E("inverti-multi", "Inverti con ripetizioni", "medio", "<p>Scrivi <code>inverti(d)</code> che restituisce un dizionario <code>valore → lista delle chiavi</code> con quel valore (nell'ordine delle chiavi di <code>d</code>).</p>", '''
def inverti(d):
    r = {}
    for k, v in d.items():
        r.setdefault(v, []).append(k)
    return r
''', ts(({"a": 1, "b": 2, "c": 1},), ({},), ({"x": "y"},)), ts(({"Ada": 30, "Bob": 18, "Cy": 30, "Di": 18},),))

E("da-due-liste", "Dizionario da due liste", "facile", "<p>Scrivi <code>crea(chiavi, valori)</code> che restituisce il dizionario che associa ogni chiave al valore nella stessa posizione (usa <code>zip</code>).</p>", '''
def crea(chiavi, valori):
    return dict(zip(chiavi, valori))
''', ts((["a", "b"], [1, 2]), ([], []), (["x"], [None])), ts((["a", "a"], [1, 2]),))

E("chiave-max", "La chiave del massimo", "facile", "<p>Scrivi <code>chiave_max(d)</code> che restituisce la chiave con il valore più grande nel dizionario non vuoto (a parità, la prima inserita).</p>", '''
def chiave_max(d):
    best = None
    for k in d:
        if best is None or d[k] > d[best]:
            best = k
    return best
''', ts(({"a": 3, "b": 7, "c": 7},), ({"x": -1},)), ts(({"p": 0, "q": 0},), ({1: 10, 2: 20, 3: 15},)))

E("ordina-per-valore", "Ordina per valore", "facile", "<p>Scrivi <code>per_valore(d)</code> che restituisce la lista delle coppie <code>(chiave, valore)</code> ordinata per valore decrescente e, a parità, per chiave crescente.</p>", '''
def per_valore(d):
    return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))
''', ts(({"a": 1, "b": 3, "c": 3},), ({},)), ts(({"z": 5, "y": 5, "x": 6},),))

E("somma-dizionari", "Somma di dizionari", "medio", "<p>Scrivi <code>unisci(a, b)</code> che restituisce un nuovo dizionario con tutte le chiavi di <code>a</code> e <code>b</code>: per le chiavi comuni il valore è la <b>somma</b>.</p>", '''
def unisci(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
    return r
''', ts(({"a": 1, "b": 2}, {"b": 3, "c": 4}), ({}, {}), ({"x": 1}, {})), ts(({"m": -1}, {"m": 1}),))

E("filtra-soglia", "Sopra la soglia", "facile", "<p>Scrivi <code>sopra(d, soglia)</code> che restituisce un nuovo dizionario con le sole voci il cui valore è maggiore o uguale a <code>soglia</code>.</p>", '''
def sopra(d, soglia):
    return {k: v for k, v in d.items() if v >= soglia}
''', ts(({"a": 5, "b": 1, "c": 9}, 5), ({}, 0), ({"x": 1}, 2)), ts(({"a": -1, "b": 0}, 0),))

E("chiavi-comuni", "Chiavi in comune", "facile", "<p>Scrivi <code>chiavi_comuni(a, b)</code> che restituisce la lista ordinata delle chiavi presenti in entrambi i dizionari con lo <b>stesso valore</b>.</p>", '''
def chiavi_comuni(a, b):
    return sorted(k for k in a if k in b and a[k] == b[k])
''', ts(({"a": 1, "b": 2, "c": 3}, {"a": 1, "b": 5, "d": 3}), ({}, {"a": 1})), ts(({"x": None}, {"x": None}),))

E("traduci", "Traduttore", "facile", "<p>Scrivi <code>traduci(frase, diz)</code> che traduce parola per parola usando il dizionario <code>diz</code>; le parole che non ci sono restano uguali. Le parole del risultato sono separate da uno spazio.</p>", '''
def traduci(frase, diz):
    return ' '.join(diz.get(p, p) for p in frase.split())
''', ts(("il gatto nero", {"il": "the", "gatto": "cat"}), ("", {}), ("ciao", {})), ts(("a b a", {"a": "x", "b": "y"}),))

E("rubrica", "Rubrica", "medio", "<p>Scrivi <code>rubrica(operazioni)</code>: ogni operazione è una tupla. <code>('aggiungi', nome, numero)</code> aggiunge o sostituisce; <code>('rimuovi', nome)</code> elimina il nome se c'è. Restituisci il dizionario finale.</p>", '''
def rubrica(operazioni):
    r = {}
    for op in operazioni:
        if op[0] == 'aggiungi':
            r[op[1]] = op[2]
        elif op[0] == 'rimuovi':
            r.pop(op[1], None)
    return r
''', ts(([("aggiungi", "Ada", "123"), ("aggiungi", "Bob", "456"), ("rimuovi", "Ada")],), ([],)), ts(([("rimuovi", "X"), ("aggiungi", "Y", "1"), ("aggiungi", "Y", "2")],),))

E("voti-medie", "Medie dei voti", "facile", "<p><code>voti</code> è un dizionario <code>studente → lista di voti</code>. Scrivi <code>medie(voti)</code> che restituisce <code>studente → media</code> (gli studenti senza voti hanno media 0).</p>", '''
def medie(voti):
    return {s: sum(v) / len(v) if v else 0 for s, v in voti.items()}
''', ts(({"Ada": [30, 28], "Bob": [18]},), ({},), ({"Cy": []},)), ts(({"x": [1, 2, 3, 4]},),))

E("migliore-studente", "Il migliore", "medio", "<p>Con lo stesso formato di <i>Medie dei voti</i> (ogni studente ha almeno un voto), scrivi <code>migliore(voti)</code> che restituisce la tupla <code>(studente, media)</code> con la media più alta (a parità, il nome alfabeticamente minore).</p>", '''
def migliore(voti):
    medie = {s: sum(v) / len(v) for s, v in voti.items()}
    s = min(medie, key=lambda s: (-medie[s], s))
    return s, medie[s]
''', ts(({"Ada": [30, 28], "Bob": [30, 30]},), ({"Z": [18], "A": [18]},)), ts(({"x": [27]},),))

E("annidato", "Dizionari annidati", "medio", "<p><code>negozi</code> è un dizionario <code>negozio → {prodotto: quantità}</code>. Scrivi <code>totali(negozi)</code> che restituisce <code>prodotto → quantità totale</code> sommata su tutti i negozi.</p>", '''
def totali(negozi):
    r = {}
    for magazzino in negozi.values():
        for p, q in magazzino.items():
            r[p] = r.get(p, 0) + q
    return r
''', ts(({"Roma": {"mele": 3, "pere": 2}, "Milano": {"mele": 5}},), ({},)), ts(({"a": {}, "b": {"x": 0}},),))

E("conta-annidato", "Conteggio a due livelli", "medio", "<p>Scrivi <code>per_citta(persone)</code>: <code>persone</code> è una lista di tuple <code>(nome, città, professione)</code>. Restituisci <code>città → {professione: numero di persone}</code>.</p>", '''
def per_citta(persone):
    r = {}
    for _, citta, prof in persone:
        d = r.setdefault(citta, {})
        d[prof] = d.get(prof, 0) + 1
    return r
''', ts(([("Ada", "Roma", "medico"), ("Bob", "Roma", "medico"), ("Cy", "Pisa", "cuoco")],), ([],)), ts(([("a", "X", "p"), ("b", "X", "q"), ("c", "Y", "p")],),))

E("grafo-gradi", "Gradi di un grafo", "medio", "<p>Un grafo non orientato è dato come lista di archi <code>(a, b)</code>. Scrivi <code>gradi(archi)</code> che restituisce <code>nodo → numero di archi che lo toccano</code>.</p>", '''
def gradi(archi):
    d = {}
    for a, b in archi:
        d[a] = d.get(a, 0) + 1
        d[b] = d.get(b, 0) + 1
    return d
''', ts(([(1, 2), (2, 3), (1, 3), (3, 4)],), ([],)), ts(([("a", "b"), ("a", "b")],),))

E("grafo-vicini", "Lista di adiacenza", "medio", "<p>Scrivi <code>adiacenza(archi)</code> che, dalla lista di archi non orientati <code>(a, b)</code>, restituisce <code>nodo → insieme dei vicini</code>.</p>", '''
def adiacenza(archi):
    d = {}
    for a, b in archi:
        d.setdefault(a, set()).add(b)
        d.setdefault(b, set()).add(a)
    return d
''', ts(([(1, 2), (2, 3), (1, 3)],), ([],)), ts(([("x", "y"), ("y", "z"), ("x", "y")],),))

E("grafo-raggiungibili", "Nodi raggiungibili", "difficile", "<p><code>g</code> è un grafo orientato: <code>nodo → lista di nodi</code> verso cui ha un arco. Scrivi <code>raggiungibili(g, start)</code> che restituisce l'<b>insieme</b> dei nodi raggiungibili da <code>start</code> (compreso <code>start</code>). Usa una lista di nodi da visitare e un insieme dei visitati.</p>", '''
def raggiungibili(g, start):
    visti, da_fare = {start}, [start]
    while da_fare:
        n = da_fare.pop()
        for m in g.get(n, []):
            if m not in visti:
                visti.add(m)
                da_fare.append(m)
    return visti
''', ts(({"a": ["b"], "b": ["c"], "c": ["a"], "d": ["a"]}, "a"), ({}, "x"), ({1: [2], 2: []}, 2)), ts(({1: [2, 3], 2: [4], 3: [4], 4: [], 5: [1]}, 1),))

E("conta-coppie", "Coppie di lettere", "medio", "<p>Scrivi <code>bigrammi(s)</code> che restituisce un dizionario con il conteggio di ogni coppia di caratteri consecutivi della stringa (<code>'abab'</code> → <code>{'ab': 2, 'ba': 1}</code>).</p>", '''
def bigrammi(s):
    d = {}
    for i in range(len(s) - 1):
        d[s[i:i + 2]] = d.get(s[i:i + 2], 0) + 1
    return d
''', ts("abab", "a", ""), ts("mississippi",))

E("posizioni", "Dove compare ogni lettera", "facile", "<p>Scrivi <code>posizioni(s)</code> che restituisce un dizionario <code>carattere → lista degli indici</code> in cui compare.</p>", '''
def posizioni(s):
    d = {}
    for i, c in enumerate(s):
        d.setdefault(c, []).append(i)
    return d
''', ts("banana", "", "ab"), ts("aaa",))

E("anagrammi-gruppi", "Gruppi di anagrammi", "medio", "<p>Scrivi <code>gruppi(parole)</code> che restituisce la lista dei gruppi di anagrammi (liste di parole), ciascuno nell'ordine di comparsa e i gruppi nell'ordine della loro prima parola nella lista. Usa un dizionario con chiave la parola ordinata.</p>", '''
def gruppi(parole):
    d = {}
    for p in parole:
        d.setdefault(''.join(sorted(p)), []).append(p)
    return list(d.values())
''', ts((["roma", "pane", "amor", "nape", "sole"],), ([],)), ts((["abc", "cab", "bca", "x"],),))

E("scontrino", "Scontrino", "medio", "<p><code>prezzi</code> è un dizionario <code>prodotto → prezzo</code>, <code>carrello</code> una lista di prodotti (anche ripetuti). Scrivi <code>totale(prezzi, carrello)</code> che restituisce il totale arrotondato a 2 decimali; i prodotti senza prezzo vengono ignorati.</p>", '''
def totale(prezzi, carrello):
    return round(sum(prezzi.get(p, 0) for p in carrello), 2)
''', ts(({"pane": 1.2, "latte": 0.99}, ["pane", "latte", "pane"]), ({}, ["x"]), ({"a": 1}, [])), ts(({"a": 0.1, "b": 0.2}, ["a", "b", "c", "a"]),))

E("magazzino", "Ordini e scorte", "difficile", "<p>Scrivi <code>evadi(scorte, ordini)</code>: <code>scorte</code> è <code>prodotto → quantità</code>, <code>ordini</code> una lista di tuple <code>(prodotto, quantità)</code>. Evadi gli ordini in sequenza: se ci sono abbastanza scorte le scali, altrimenti l'ordine viene rifiutato. Restituisci la tupla <code>(nuove scorte, lista degli ordini rifiutati)</code> senza modificare il dizionario originale.</p>", '''
def evadi(scorte, ordini):
    s = dict(scorte)
    rifiutati = []
    for p, q in ordini:
        if s.get(p, 0) >= q:
            s[p] -= q
        else:
            rifiutati.append((p, q))
    return s, rifiutati
''', ts(({"a": 5, "b": 1}, [("a", 3), ("b", 2), ("a", 2)]), ({}, [("x", 1)])), ts(({"a": 1}, []), ({"z": 10}, [("z", 10), ("z", 1)])))

E("codifica-morse", "Codice Morse", "facile", "<p>Scrivi <code>morse(parola, codice)</code> che traduce la parola (lettere minuscole) usando il dizionario <code>codice</code> (lettera → simboli) e separa i codici con uno spazio.</p>", '''
def morse(parola, codice):
    return ' '.join(codice[c] for c in parola)
''', ts(("sos", {"s": "...", "o": "---"}), ("", {}), ("ab", {"a": ".-", "b": "-..."})), ts(("bab", {"a": ".-", "b": "-..."}),))

E("set-dict-comprehension", "Quadrati in un dizionario", "facile", "<p>Scrivi <code>quadrati(n)</code> che restituisce con una <i>dict comprehension</i> il dizionario <code>{k: k*k}</code> per <code>k</code> da 1 a <code>n</code>.</p>", '''
def quadrati(n):
    return {k: k * k for k in range(1, n + 1)}
''', ts(3, 0, 1), ts(6,))

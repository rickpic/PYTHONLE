# Capitolo 3 — Decisioni: if/elif/else, operatori booleani, confronti
from build import C, T, ts, rng

CH = 3


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c03-" + id, title, CH, diff, text, ref, tests, hidden)


E("bisestile", "Anno bisestile", "facile", "<p>Un anno è bisestile se è divisibile per 4, tranne quelli divisibili per 100 che non sono divisibili per 400. Scrivi <code>bisestile(anno)</code>.</p>", '''
def bisestile(anno):
    return anno % 4 == 0 and (anno % 100 != 0 or anno % 400 == 0)
''', ts(2024, 1900, 2000), ts(2023, 2100, 1600, 4))

E("giorni-mese", "Giorni del mese", "facile", "<p>Scrivi <code>giorni(mese, anno)</code> che restituisce quanti giorni ha il mese (1–12) dell'anno dato, tenendo conto degli anni bisestili.</p>", '''
def giorni(mese, anno):
    if mese == 2:
        return 29 if anno % 4 == 0 and (anno % 100 != 0 or anno % 400 == 0) else 28
    if mese in (4, 6, 9, 11):
        return 30
    return 31
''', ts((2, 2024), (4, 2023), (1, 1900)), ts((2, 1900), (2, 2000), (12, 5), (9, 1)))

E("giudizio", "Dal voto al giudizio", "facile", "<p>Scrivi <code>giudizio(voto)</code> per un voto da 0 a 30: <code>'insufficiente'</code> sotto 18, <code>'sufficiente'</code> da 18 a 23, <code>'buono'</code> da 24 a 27, <code>'ottimo'</code> da 28 in su. Se il voto è fuori da 0–30 restituisci <code>'errore'</code>.</p>", '''
def giudizio(voto):
    if voto < 0 or voto > 30:
        return 'errore'
    if voto < 18:
        return 'insufficiente'
    if voto < 24:
        return 'sufficiente'
    if voto < 28:
        return 'buono'
    return 'ottimo'
''', ts(17, 18, 28), ts(23, 24, 27, 30, 31, -1, 0))

E("triangolo-tipo", "Che triangolo?", "medio", "<p>Scrivi <code>tipo_triangolo(a, b, c)</code>: se i tre lati non formano un triangolo (un lato ≥ somma degli altri due, o un lato ≤ 0) restituisci <code>'impossibile'</code>; altrimenti <code>'equilatero'</code>, <code>'isoscele'</code> o <code>'scaleno'</code>.</p>", '''
def tipo_triangolo(a, b, c):
    x, y, z = sorted((a, b, c))
    if x <= 0 or z >= x + y:
        return 'impossibile'
    if x == z:
        return 'equilatero'
    if x == y or y == z:
        return 'isoscele'
    return 'scaleno'
''', ts((3, 3, 3), (3, 4, 5), (1, 2, 3)), ts((5, 5, 8), (8, 5, 5), (0, 1, 1), (2, 3, 4), (5, 3, 5)))

E("rettangolo-triangolo", "Triangolo rettangolo", "facile", "<p>Scrivi <code>rettangolo(a, b, c)</code> che restituisce <code>True</code> se i tre lati interi (in qualsiasi ordine) formano un triangolo rettangolo.</p>", '''
def rettangolo(a, b, c):
    x, y, z = sorted((a, b, c))
    return x > 0 and x * x + y * y == z * z
''', ts((3, 4, 5), (5, 3, 4), (2, 3, 4)), ts((5, 12, 13), (0, 0, 0), (6, 8, 10), (1, 1, 2)))

E("segno", "Segno", "facile", "<p>Scrivi <code>segno(x)</code> che restituisce <code>'positivo'</code>, <code>'negativo'</code> o <code>'zero'</code>.</p>", '''
def segno(x):
    if x > 0:
        return 'positivo'
    elif x < 0:
        return 'negativo'
    else:
        return 'zero'
''', ts(5, -2, 0), ts(0.001, -1e9))

E("massimo3", "Il massimo di tre", "facile", "<p>Scrivi <code>massimo(a, b, c)</code> che restituisce il più grande dei tre numeri <b>senza</b> usare <code>max</code>, solo con <code>if</code>.</p>", '''
def massimo(a, b, c):
    m = a
    if b > m:
        m = b
    if c > m:
        m = c
    return m
''', ts((1, 2, 3), (3, 2, 1), (2, 3, 1)), ts((5, 5, 5), (-1, -2, -3), (0, 7, 7)))

E("mediano3", "Il valore di mezzo", "medio", "<p>Scrivi <code>mediano(a, b, c)</code> che restituisce il valore di mezzo fra tre numeri (quello che non è né il minimo né il massimo; se due sono uguali, va bene uno qualunque dei due), senza ordinare.</p>", '''
def mediano(a, b, c):
    if (a <= b <= c) or (c <= b <= a):
        return b
    if (b <= a <= c) or (c <= a <= b):
        return a
    return c
''', ts((1, 2, 3), (3, 1, 2), (2, 3, 1)), ts((5, 5, 1), (9, 9, 9), (-1, 0, -5)))

E("tasse", "Imposta a scaglioni", "medio", "<p>L'imposta si calcola a scaglioni: 23% sui primi 28 000 €, 35% sulla parte da 28 000 a 50 000 €, 43% sulla parte oltre i 50 000 €. Scrivi <code>imposta(reddito)</code> che restituisce l'imposta arrotondata a 2 decimali.</p>", '''
def imposta(reddito):
    if reddito <= 28000:
        t = reddito * 0.23
    elif reddito <= 50000:
        t = 28000 * 0.23 + (reddito - 28000) * 0.35
    else:
        t = 28000 * 0.23 + 22000 * 0.35 + (reddito - 50000) * 0.43
    return round(t, 2)
''', ts(20000, 40000, 60000), ts(0, 28000, 50000, 100000.5))

E("tariffa-biglietto", "Biglietto del museo", "facile", "<p>Il biglietto costa 12 €; gratis sotto i 6 anni, 6 € dai 6 ai 17 anni e dai 65 in su, e 8 € per gli studenti (solo se non rientrano già in una tariffa più bassa). Scrivi <code>biglietto(eta, studente)</code>.</p>", '''
def biglietto(eta, studente):
    if eta < 6:
        return 0
    if eta < 18 or eta >= 65:
        return 6
    if studente:
        return 8
    return 12
''', ts((5, False), (20, True), (40, False)), ts((6, True), (17, False), (65, True), (64, False), (18, True)))

E("quadrante", "Quadrante", "facile", "<p>Scrivi <code>quadrante(x, y)</code> che restituisce 1, 2, 3 o 4 per i quattro quadranti (1 in alto a destra, poi in senso antiorario), oppure 0 se il punto sta su un asse.</p>", '''
def quadrante(x, y):
    if x == 0 or y == 0:
        return 0
    if x > 0:
        return 1 if y > 0 else 4
    return 2 if y > 0 else 3
''', ts((1, 1), (-1, 1), (0, 5)), ts((-2, -3), (4, -1), (0, 0)))

E("nel-rettangolo", "Dentro il rettangolo", "facile", "<p>Scrivi <code>dentro(px, py, x1, y1, x2, y2)</code> che restituisce <code>True</code> se il punto <code>(px, py)</code> è dentro (o sul bordo) del rettangolo con vertici opposti <code>(x1, y1)</code> e <code>(x2, y2)</code>, che possono essere dati in qualsiasi ordine.</p>", '''
def dentro(px, py, x1, y1, x2, y2):
    return min(x1, x2) <= px <= max(x1, x2) and min(y1, y2) <= py <= max(y1, y2)
''', ts((1, 1, 0, 0, 2, 2), (3, 1, 0, 0, 2, 2), (1, 1, 2, 2, 0, 0)), ts((0, 0, 0, 0, 2, 2), (-1, 1, 0, 0, 2, 2), (5, 5, 5, 5, 5, 5)))

E("secondo-grado", "Equazione di secondo grado", "medio", "<p>Scrivi <code>soluzioni(a, b, c)</code> per <code>ax² + bx + c = 0</code> con <code>a ≠ 0</code>: restituisci una tupla con le soluzioni reali in ordine crescente — vuota se il discriminante è negativo, con un solo elemento se è zero. Le soluzioni sono float.</p>", '''
def soluzioni(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return ()
    if d == 0:
        return (-b / (2 * a),)
    x1, x2 = (-b - d ** 0.5) / (2 * a), (-b + d ** 0.5) / (2 * a)
    return (min(x1, x2), max(x1, x2))
''', ts((1, -3, 2), (1, 2, 1), (1, 0, 1)), ts((-1, 0, 4), (2, 3, -2), (1, 0, 0)))

E("sasso-carta", "Sasso, carta, forbici", "facile", "<p>Scrivi <code>vince(a, b)</code> dove <code>a</code> e <code>b</code> sono <code>'sasso'</code>, <code>'carta'</code> o <code>'forbici'</code>: restituisci <code>1</code> se vince il primo, <code>2</code> se vince il secondo, <code>0</code> in caso di pareggio.</p>", '''
def vince(a, b):
    if a == b:
        return 0
    batte = {'sasso': 'forbici', 'forbici': 'carta', 'carta': 'sasso'}
    return 1 if batte[a] == b else 2
''', ts(("sasso", "forbici"), ("carta", "forbici"), ("sasso", "sasso")), ts(("forbici", "carta"), ("sasso", "carta"), ("carta", "sasso")))

E("bmi-categoria", "Categoria di peso", "facile", "<p>Scrivi <code>categoria(bmi)</code>: <code>'sottopeso'</code> sotto 18.5, <code>'normopeso'</code> fino a 25 escluso, <code>'sovrappeso'</code> fino a 30 escluso, <code>'obeso'</code> da 30 in su.</p>", '''
def categoria(bmi):
    if bmi < 18.5:
        return 'sottopeso'
    elif bmi < 25:
        return 'normopeso'
    elif bmi < 30:
        return 'sovrappeso'
    return 'obeso'
''', ts(17, 22.5, 31), ts(18.5, 25, 29.99, 30))

E("confronta-date", "Quale data viene prima", "medio", "<p>Scrivi <code>confronta(g1, m1, a1, g2, m2, a2)</code> che restituisce <code>-1</code> se la prima data viene prima della seconda, <code>1</code> se viene dopo, <code>0</code> se coincidono.</p>", '''
def confronta(g1, m1, a1, g2, m2, a2):
    x, y = (a1, m1, g1), (a2, m2, g2)
    if x < y:
        return -1
    if x > y:
        return 1
    return 0
''', ts((1, 1, 2020, 2, 1, 2020), (31, 12, 2021, 1, 1, 2021), (5, 5, 2005, 5, 5, 2005)), ts((1, 2, 2020, 31, 1, 2020), (1, 1, 1999, 1, 1, 2000)))

E("data-valida", "Data valida", "medio", "<p>Scrivi <code>valida(g, m, a)</code> che restituisce <code>True</code> se <code>g/m/a</code> è una data esistente (anni bisestili compresi, anno ≥ 1).</p>", '''
def valida(g, m, a):
    if a < 1 or not 1 <= m <= 12:
        return False
    if m == 2:
        gm = 29 if a % 4 == 0 and (a % 100 != 0 or a % 400 == 0) else 28
    elif m in (4, 6, 9, 11):
        gm = 30
    else:
        gm = 31
    return 1 <= g <= gm
''', ts((29, 2, 2024), (29, 2, 2023), (31, 4, 2020)), ts((0, 1, 2020), (31, 12, 2020), (1, 13, 2020), (29, 2, 1900), (29, 2, 2000)))

E("giorno-dopo", "Il giorno dopo", "difficile", "<p>Scrivi <code>domani(g, m, a)</code> che restituisce la tupla <code>(g, m, a)</code> del giorno successivo (anni bisestili compresi).</p>", '''
def domani(g, m, a):
    if m == 2:
        gm = 29 if a % 4 == 0 and (a % 100 != 0 or a % 400 == 0) else 28
    elif m in (4, 6, 9, 11):
        gm = 30
    else:
        gm = 31
    if g < gm:
        return g + 1, m, a
    if m < 12:
        return 1, m + 1, a
    return 1, 1, a + 1
''', ts((1, 1, 2020), (28, 2, 2023), (31, 12, 2025)), ts((28, 2, 2024), (29, 2, 2024), (30, 4, 2020), (30, 1, 2020)))

E("sconto-quantita", "Sconto sulla quantità", "facile", "<p>Un articolo costa <code>p</code> euro. Comprandone almeno 10 si ha il 10% di sconto sul totale, almeno 50 il 20%, almeno 100 il 30%. Scrivi <code>totale(p, n)</code> arrotondato a 2 decimali.</p>", '''
def totale(p, n):
    if n >= 100:
        s = 0.3
    elif n >= 50:
        s = 0.2
    elif n >= 10:
        s = 0.1
    else:
        s = 0
    return round(p * n * (1 - s), 2)
''', ts((2, 5), (2, 10), (1.5, 100)), ts((3, 49), (3, 50), (10, 0), (0.99, 99)))

E("vocale-consonante", "Vocale o consonante", "facile", "<p>Scrivi <code>tipo_carattere(c)</code> per un carattere: <code>'vocale'</code>, <code>'consonante'</code> (lettere non vocali), <code>'cifra'</code>, oppure <code>'altro'</code>. Maiuscole e minuscole valgono uguali.</p>", '''
def tipo_carattere(c):
    if c.lower() in 'aeiou':
        return 'vocale'
    if c.isalpha():
        return 'consonante'
    if c.isdigit():
        return 'cifra'
    return 'altro'
''', ts("a", "B", "7"), ts("?", "E", " ", "z"))

E("anno-secolo", "Secolo", "facile", "<p>Scrivi <code>secolo(anno)</code> che restituisce il secolo (in numero) di un anno positivo: gli anni 1–100 sono nel I secolo, 1901–2000 nel XX, 2001 nel XXI.</p>", '''
def secolo(anno):
    return (anno - 1) // 100 + 1
''', ts(1, 1900, 2001), ts(100, 101, 2000, 2026))

E("orario-negozio", "Negozio aperto?", "medio", "<p>Il negozio è aperto dal lunedì (1) al sabato (6) dalle 9 alle 13 e dalle 15 alle 19 (l'ora di chiusura è esclusa); la domenica (7) è chiuso. Scrivi <code>aperto(giorno, ora)</code> con <code>ora</code> intera 0–23.</p>", '''
def aperto(giorno, ora):
    if giorno == 7:
        return False
    return 9 <= ora < 13 or 15 <= ora < 19
''', ts((1, 10), (7, 10), (3, 14)), ts((6, 18), (6, 19), (2, 9), (2, 13), (5, 15)))

E("ordina-tre", "Tre numeri in ordine", "facile", "<p>Scrivi <code>ordina3(a, b, c)</code> che restituisce la tupla dei tre numeri in ordine crescente usando solo confronti e scambi (niente <code>sorted</code>).</p>", '''
def ordina3(a, b, c):
    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        a, b = b, a
    return a, b, c
''', ts((3, 1, 2), (1, 2, 3), (2, 2, 1)), ts((9, 8, 7), (-1, 5, -1)))

E("carattere-password", "Password robusta", "medio", "<p>Una password è robusta se ha almeno 8 caratteri, almeno una maiuscola, una minuscola e una cifra. Scrivi <code>robusta(pw)</code>.</p>", '''
def robusta(pw):
    return (len(pw) >= 8 and any(c.isupper() for c in pw)
            and any(c.islower() for c in pw) and any(c.isdigit() for c in pw))
''', ts("Password1", "password1", "Pw1"), ts("PASSWORD1", "Passwordx", "aB345678", ""))

E("cartellino", "Straordinari", "facile", "<p>Un dipendente guadagna <code>paga</code> €/ora per le prime 40 ore settimanali e una volta e mezza tanto per ogni ora oltre le 40. Scrivi <code>stipendio(ore, paga)</code>.</p>", '''
def stipendio(ore, paga):
    if ore <= 40:
        return ore * paga
    return 40 * paga + (ore - 40) * paga * 1.5
''', ts((38, 10), (45, 10), (40, 12)), ts((0, 10), (60, 20)))

E("pari-dispari-somma", "Somma pari?", "facile", "<p>Scrivi <code>somma_pari(a, b, c)</code> che restituisce <code>True</code> se la somma dei tre interi è pari e <b>almeno uno</b> di loro è negativo.</p>", '''
def somma_pari(a, b, c):
    return (a + b + c) % 2 == 0 and (a < 0 or b < 0 or c < 0)
''', ts((1, 1, -2), (2, 2, 2), (1, -2, 2)), ts((-1, -1, -2), (0, 0, 0), (-3, 1, 0)))

E("lettera-voto", "Voto in lettere", "facile", "<p>Scrivi <code>lettera(punti)</code> con punti 0–100: A da 90, B da 80, C da 70, D da 60, F sotto 60. Aggiungi <code>'+'</code> se l'ultima cifra è 7, 8 o 9 e il voto non è A né F, e <code>'-'</code> se l'ultima cifra è 0, 1 o 2 (sempre escludendo A ed F).</p>", '''
def lettera(punti):
    if punti >= 90:
        return 'A'
    if punti < 60:
        return 'F'
    v = 'B' if punti >= 80 else 'C' if punti >= 70 else 'D'
    u = punti % 10
    if u >= 7:
        v += '+'
    elif u <= 2:
        v += '-'
    return v
''', ts(95, 88, 61), ts(59, 75, 80, 79, 100, 62))

E("anno-cinese", "Segno zodiacale cinese", "facile", "<p>Lo zodiaco cinese ripete 12 animali; il 2020 era l'anno del <code>'topo'</code>, poi <code>'bue', 'tigre', 'coniglio', 'drago', 'serpente', 'cavallo', 'capra', 'scimmia', 'gallo', 'cane', 'maiale'</code>. Scrivi <code>animale(anno)</code>.</p>", '''
def animale(anno):
    animali = ['topo', 'bue', 'tigre', 'coniglio', 'drago', 'serpente',
               'cavallo', 'capra', 'scimmia', 'gallo', 'cane', 'maiale']
    return animali[(anno - 2020) % 12]
''', ts(2020, 2024, 2019), ts(1900, 2031, 2008))

E("cassiere", "Banconota giusta", "medio", "<p>Scrivi <code>paga(importo, banconote)</code>: <code>banconote</code> è la tupla <code>(da5, da10, da20)</code> che hai in tasca. Restituisci <code>True</code> se puoi pagare <b>esattamente</b> l'importo (intero) con quelle banconote.</p>", '''
def paga(importo, banconote):
    a, b, c = banconote
    for z in range(c + 1):
        for y in range(b + 1):
            resto = importo - 20 * z - 10 * y
            if resto >= 0 and resto % 5 == 0 and resto // 5 <= a:
                return True
    return False
''', ts((35, (1, 1, 1)), (40, (0, 0, 1)), (15, (3, 0, 0))), ts((0, (0, 0, 0)), (7, (5, 5, 5)), (65, (1, 2, 2)), (100, (0, 1, 4))))

E("cambio-segno", "Short-circuit", "medio", "<p>Scrivi <code>sicura(a, b)</code> che restituisce <code>True</code> se <code>b</code> è diverso da zero <b>e</b> <code>a / b</code> è maggiore di 1. Deve funzionare anche quando <code>b == 0</code> (sfrutta la valutazione in cortocircuito di <code>and</code>).</p>", '''
def sicura(a, b):
    return b != 0 and a / b > 1
''', ts((4, 2), (1, 0), (1, 2)), ts((0, 0), (-4, -2), (3, 3)))

E("intervalli-sovrapposti", "Intervalli sovrapposti", "medio", "<p>Scrivi <code>sovrapposti(a1, b1, a2, b2)</code> che restituisce <code>True</code> se gli intervalli chiusi <code>[a1, b1]</code> e <code>[a2, b2]</code> (con <code>a ≤ b</code>) hanno almeno un punto in comune.</p>", '''
def sovrapposti(a1, b1, a2, b2):
    return a1 <= b2 and a2 <= b1
''', ts((1, 5, 4, 8), (1, 2, 3, 4), (1, 3, 3, 4)), ts((5, 10, 1, 4), (0, 10, 2, 3), (2, 3, 0, 10)))

E("tipo-anno", "Che giorno era?", "difficile", "<p>Scrivi <code>giorno_settimana(g, m, a)</code> che restituisce il giorno della settimana come stringa (<code>'lunedì'</code>, …, <code>'domenica'</code>) usando la formula di Zeller: per gennaio e febbraio usa <code>m + 12</code> e <code>a - 1</code>; poi <code>h = (g + 13(m+1)//5 + K + K//4 + J//4 + 5J) % 7</code> con <code>K = a % 100</code> e <code>J = a // 100</code>; <code>h = 0</code> è sabato, 1 domenica, 2 lunedì, …</p>", '''
def giorno_settimana(g, m, a):
    if m < 3:
        m += 12
        a -= 1
    k, j = a % 100, a // 100
    h = (g + 13 * (m + 1) // 5 + k + k // 4 + j // 4 + 5 * j) % 7
    return ['sabato', 'domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì'][h]
''', ts((1, 11, 2026), (25, 12, 2025), (1, 1, 2000)), ts((29, 2, 2024), (14, 7, 1789), (31, 12, 1999)))

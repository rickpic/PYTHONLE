# Capitolo 2 — Programmare con numeri e stringhe
from build import C, T, ts, rng

CH = 2


def E(id, title, diff, text, ref, tests, hidden=()):
    C("c02-" + id, title, CH, diff, text, ref, tests, hidden)


# ---------------------------------------------------------------- famiglia: classi di caratteri × operazioni
CLASSI = [
    ("vocali", "le vocali (<code>aeiou</code>, sia minuscole sia maiuscole)", "c.lower() in 'aeiou'"),
    ("consonanti", "le consonanti (lettere che non sono vocali, maiuscole comprese)", "c.isalpha() and c.lower() not in 'aeiou'"),
    ("cifre", "le cifre (<code>0</code>–<code>9</code>)", "c.isdigit()"),
    ("maiuscole", "le lettere maiuscole", "c.isupper()"),
    ("minuscole", "le lettere minuscole", "c.islower()"),
    ("spazi", "gli spazi (<code>' '</code>)", "c == ' '"),
    ("punteggiatura", "i segni di punteggiatura <code>.,;:!?</code>", "c in '.,;:!?'"),
]
FRASI = ["Ciao Mondo!", "Python 3.12 e' Fantastico, vero?", "", "AEIOU aeiou 12345", "zzz", "  spazi  ovunque  ",
         "Treno: 12/05; Via!", "x1Y2z3", "Hello, World. Ok?", "MAIUSCOLO minuscolo", "a.b,c;d:e!f?g"]
for slug, desc, cond in CLASSI:
    r = rng("cls" + slug)
    vis, hid = FRASI[:3], r.sample(FRASI[3:], 5)
    C(f"c02-conta-{slug}", f"Conta {slug}", CH, "facile",
      f"<p>Scrivi <code>conta_{slug}(s)</code> che restituisce quante sono, nella stringa <code>s</code>, {desc}.</p>",
      f"def conta_{slug}(s):\n    n = 0\n    for c in s:\n        if {cond}:\n            n += 1\n    return n\n", ts(*vis), ts(*hid))
    C(f"c02-togli-{slug}", f"Senza {slug}", CH, "facile",
      f"<p>Scrivi <code>senza_{slug}(s)</code> che restituisce una nuova stringa uguale a <code>s</code> ma senza {desc}.</p>",
      f"def senza_{slug}(s):\n    return ''.join(c for c in s if not ({cond}))\n", ts(*vis), ts(*hid))
    C(f"c02-solo-{slug}", f"Solo {slug}", CH, "facile",
      f"<p>Scrivi <code>solo_{slug}(s)</code> che restituisce la stringa formata soltanto da {desc} di <code>s</code>, nello stesso ordine.</p>",
      f"def solo_{slug}(s):\n    out = ''\n    for c in s:\n        if {cond}:\n            out += c\n    return out\n", ts(*vis), ts(*hid))
    C(f"c04-posizioni-{slug}", f"Dove sono le {slug}?", 4, "facile",
      f"<p>Scrivi <code>posizioni_{slug}(s)</code> che restituisce la lista degli <b>indici</b> in cui si trovano {desc} nella stringa <code>s</code>.</p>",
      f"def posizioni_{slug}(s):\n    return [i for i, c in enumerate(s) if {cond}]\n", ts(*vis), ts(*hid))
    C(f"c02-maschera-{slug}", f"Maschera le {slug}", CH, "facile",
      f"<p>Scrivi <code>maschera_{slug}(s)</code> che restituisce <code>s</code> con {desc} sostituite da <code>'*'</code>.</p>",
      f"def maschera_{slug}(s):\n    return ''.join('*' if {cond} else c for c in s)\n", ts(*vis), ts(*hid))
    C(f"c04-primo-{slug}", f"La prima delle {slug}", 4, "facile",
      f"<p>Scrivi <code>primo_{slug}(s)</code> che restituisce l'indice della <b>prima</b> posizione di <code>s</code> in cui si trova uno tra {desc}, oppure <code>-1</code> se non ce ne sono. Usa un ciclo <code>while</code>.</p>",
      f"def primo_{slug}(s):\n    i = 0\n    while i < len(s):\n        c = s[i]\n        if {cond}:\n            return i\n        i += 1\n    return -1\n", ts(*vis), ts(*hid))

# ---------------------------------------------------------------- famiglia: slicing
SLICES = [
    ("pari", "i caratteri in posizione pari (0, 2, 4, …)", "s[::2]"),
    ("dispari", "i caratteri in posizione dispari (1, 3, 5, …)", "s[1::2]"),
    ("rovescio", "la stringa al contrario", "s[::-1]"),
    ("ultimi3", "gli ultimi 3 caratteri (o tutta la stringa se è più corta)", "s[-3:]"),
    ("senza-estremi", "la stringa senza il primo e l'ultimo carattere", "s[1:-1]"),
    ("meta", "la prima metà della stringa (se la lunghezza è dispari, il carattere centrale va nella seconda metà)", "s[:len(s) // 2]"),
    ("scambio-meta", "la seconda metà seguita dalla prima (metà come sopra: <code>s[:len(s)//2]</code> e il resto)", "s[len(s) // 2:] + s[:len(s) // 2]"),
    ("ogni-terzo-rovescio", "un carattere ogni tre, partendo dall'ultimo e andando all'indietro", "s[::-3]"),
    ("ruota1", "la stringa ruotata di una posizione a sinistra (<code>'abcd'</code> → <code>'bcda'</code>)", "s[1:] + s[:1]"),
    ("specchio", "la stringa seguita dal suo rovescio (<code>'ab'</code> → <code>'abba'</code>)", "s + s[::-1]"),
]
for slug, desc, expr in SLICES:
    fn = "taglia_" + slug.replace("-", "_")
    C(f"c02-slice-{slug}", f"Fette: {slug.replace('-', ' ')}", CH, "facile",
      f"<p>Scrivi <code>{fn}(s)</code> che restituisce {desc}. Prova a farlo con una sola espressione di <b>slicing</b>.</p>",
      f"def {fn}(s):\n    return {expr}\n", ts("programma", "ab", ""), ts("x", "Python!", "abcdefghij", "12345"))

# ---------------------------------------------------------------- esercizi singoli
E("secondi", "Ore, minuti, secondi", "facile", "<p>Scrivi <code>hms(secondi)</code> che converte un numero di secondi nella stringa <code>'h:mm:ss'</code> (ore senza zeri iniziali, minuti e secondi sempre a due cifre). <code>3725</code> → <code>'1:02:05'</code>.</p>", '''
def hms(secondi):
    h, resto = divmod(secondi, 3600)
    m, s = divmod(resto, 60)
    return f'{h}:{m:02d}:{s:02d}'
''', ts(3725, 59, 0), ts(86399, 36000, 3600))

E("minuti-giorni", "Giorni, ore e minuti", "facile", "<p>Scrivi <code>scomponi(minuti)</code> che restituisce la tupla <code>(giorni, ore, minuti)</code> corrispondente a un numero di minuti.</p>", '''
def scomponi(minuti):
    g, resto = divmod(minuti, 1440)
    return g, resto // 60, resto % 60
''', ts(1500, 59, 0), ts(10000, 1440, 61))

E("fahrenheit", "Celsius e Fahrenheit", "facile", "<p>Scrivi <code>fahrenheit(c)</code> che converte gradi Celsius in Fahrenheit (F = C·9/5 + 32) arrotondando a 1 decimale con <code>round</code>.</p>", '''
def fahrenheit(c):
    return round(c * 9 / 5 + 32, 1)
''', ts(0, 100, -40), ts(37, 21.5, -273.15))

E("cerchio", "Il cerchio", "facile", "<p>Scrivi <code>cerchio(r)</code> che restituisce la tupla <code>(circonferenza, area)</code> di un cerchio di raggio <code>r</code>, ciascuna arrotondata a 2 decimali. Usa <code>math.pi</code>.</p>", '''
import math

def cerchio(r):
    return round(2 * math.pi * r, 2), round(math.pi * r ** 2, 2)
''', ts(1, 0, 2.5), ts(10, 0.1))

E("resto", "Il resto in monete", "medio", "<p>Scrivi <code>resto(centesimi)</code> che restituisce la lista con il numero di monete da 200, 100, 50, 20, 10, 5, 2, 1 centesimi necessarie per dare il resto usando sempre la moneta più grande possibile.</p>", '''
def resto(centesimi):
    out = []
    for m in (200, 100, 50, 20, 10, 5, 2, 1):
        q, centesimi = divmod(centesimi, m)
        out.append(q)
    return out
''', ts(388, 0, 7), ts(999, 200, 45))

E("somma-cifre", "Somma delle cifre", "facile", "<p>Scrivi <code>somma_cifre(n)</code> che restituisce la somma delle cifre dell'intero <code>n</code> (se <code>n</code> è negativo, ignora il segno).</p>", '''
def somma_cifre(n):
    return sum(int(c) for c in str(abs(n)))
''', ts(1234, 0, -45), ts(999999, 10, 7))

E("numero-cifre", "Quante cifre", "facile", "<p>Scrivi <code>num_cifre(n)</code> che restituisce quante cifre ha l'intero <code>n</code> (il segno non conta; 0 ha una cifra).</p>", '''
def num_cifre(n):
    return len(str(abs(n)))
''', ts(12345, 0, -7), ts(1000000, -100))

E("prima-ultima", "Prima e ultima cifra", "facile", "<p>Scrivi <code>estremi(n)</code> che restituisce la tupla <code>(prima cifra, ultima cifra)</code> dell'intero positivo <code>n</code>, entrambe come interi.</p>", '''
def estremi(n):
    return int(str(n)[0]), n % 10
''', ts(1234, 7, 90), ts(100001, 56))

E("iniziali", "Iniziali", "facile", "<p>Scrivi <code>iniziali(nome_completo)</code> che restituisce le iniziali in maiuscolo seguite da un punto, senza spazi: <code>'mario rossi'</code> → <code>'M.R.'</code>.</p>", '''
def iniziali(nome_completo):
    return ''.join(p[0].upper() + '.' for p in nome_completo.split())
''', ts("mario rossi", "Ada Lovelace", "guido van rossum"), ts("x", "  anna   maria  bianchi "))

E("email", "Indirizzo email", "facile", "<p>Scrivi <code>email(nome, cognome)</code> che restituisce <code>'nome.cognome@studenti.it'</code> tutto in minuscolo e senza spazi (gli spazi interni al nome o al cognome vanno tolti).</p>", '''
def email(nome, cognome):
    return (nome + '.' + cognome).lower().replace(' ', '') + '@studenti.it'
''', ts(("Mario", "Rossi"), ("Anna Maria", "De Luca"), ("X", "Y")), ts(("GIULIA", "Verdi"),))

E("prezzo", "Formatta un prezzo", "facile", "<p>Scrivi <code>prezzo(x)</code> che restituisce una stringa con il simbolo dell'euro, uno spazio e il valore con <b>esattamente due decimali</b>: <code>1234.5</code> → <code>'€ 1234.50'</code>.</p>", '''
def prezzo(x):
    return f'€ {x:.2f}'
''', ts(1234.5, 0, 9.999), ts(0.1, 100))

E("migliaia", "Separatore delle migliaia", "medio", "<p>Scrivi <code>migliaia(n)</code> che restituisce l'intero non negativo <code>n</code> come stringa con un punto ogni tre cifre da destra: <code>1234567</code> → <code>'1.234.567'</code>.</p>", '''
def migliaia(n):
    s = str(n)
    out = ''
    while len(s) > 3:
        out = '.' + s[-3:] + out
        s = s[:-3]
    return s + out
''', ts(1234567, 999, 1000), ts(0, 100000, 12345678901))

E("password", "Password nascosta", "facile", "<p>Scrivi <code>nascondi(pw)</code> che lascia visibili i primi 2 caratteri e sostituisce tutti gli altri con <code>'*'</code>.</p>", '''
def nascondi(pw):
    return pw[:2] + '*' * (len(pw) - 2)
''', ts("segreto", "ab", "x"), ts("", "1234567890"))

E("cesare", "Cifrario di Cesare", "medio", "<p>Scrivi <code>cesare(s, k)</code> che sposta ogni lettera <b>minuscola</b> di <code>k</code> posizioni nell'alfabeto inglese (dopo la <code>z</code> si riparte dalla <code>a</code>); gli altri caratteri restano uguali. <code>k</code> può essere negativo. Usa <code>ord</code> e <code>chr</code>.</p>", '''
def cesare(s, k):
    out = ''
    for c in s:
        if 'a' <= c <= 'z':
            c = chr((ord(c) - ord('a') + k) % 26 + ord('a'))
        out += c
    return out
''', ts(("ciao", 3), ("xyz", 2), ("abc", -1)), ts(("hello, world!", 13), ("Zz", 1), ("", 5), ("python", 26)))

E("palindroma", "Frase palindroma", "medio", "<p>Scrivi <code>palindroma(frase)</code> che restituisce <code>True</code> se la frase si legge uguale nei due versi considerando solo le <b>lettere</b> e ignorando maiuscole/minuscole.</p>", '''
def palindroma(frase):
    s = ''.join(c.lower() for c in frase if c.isalpha())
    return s == s[::-1]
''', ts("I topi non avevano nipoti", "ciao", ""), ts("Ai lati d'Italia", "abca", "A"))

E("alterna-maiuscole", "mAiUsCoLe AlTeRnE", "facile", "<p>Scrivi <code>alterna(s)</code> che rende maiuscoli i caratteri in posizione pari e minuscoli quelli in posizione dispari.</p>", '''
def alterna(s):
    return ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s))
''', ts("ciao", "PYTHON", ""), ts("a b c", "x"))

E("cornice", "Titolo incorniciato", "facile", "<p>Scrivi <code>cornice(s, n)</code> che centra la stringa in una riga lunga <code>n</code> riempiendo con <code>'*'</code> (usa il metodo <code>center</code>).</p>", '''
def cornice(s, n):
    return s.center(n, '*')
''', ts(("ciao", 10), ("x", 4), ("lungo", 3)), ts(("", 5), ("abc", 8)))

E("data", "Formato della data", "facile", "<p>Scrivi <code>data_italiana(d)</code> che trasforma una data <code>'AAAA-MM-GG'</code> in <code>'GG/MM/AAAA'</code>.</p>", '''
def data_italiana(d):
    a, m, g = d.split('-')
    return g + '/' + m + '/' + a
''', ts("2026-11-01", "1999-12-31", "2000-01-02"), ts("0001-02-03",))

E("ora-12", "Orologio a 12 ore", "medio", "<p>Scrivi <code>ora12(hhmm)</code> che converte un orario <code>'HH:MM'</code> (0–23) nel formato a 12 ore: <code>'13:05'</code> → <code>'1:05 PM'</code>, <code>'00:30'</code> → <code>'12:30 AM'</code>, <code>'12:00'</code> → <code>'12:00 PM'</code>.</p>", '''
def ora12(hhmm):
    h, m = hhmm.split(':')
    h = int(h)
    suff = 'AM' if h < 12 else 'PM'
    h = h % 12 or 12
    return f'{h}:{m} {suff}'
''', ts("13:05", "00:30", "12:00"), ts("23:59", "11:11", "09:00"))

E("distanza", "Distanza tra due punti", "facile", "<p>Scrivi <code>distanza(x1, y1, x2, y2)</code> che restituisce la distanza euclidea tra i due punti, arrotondata a 3 decimali.</p>", '''
def distanza(x1, y1, x2, y2):
    return round(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5, 3)
''', ts((0, 0, 3, 4), (1, 1, 1, 1), (-1, 2, 3, -2)), ts((0.5, 0.5, 1.5, 2.5),))

E("interesse", "Interesse composto", "facile", "<p>Scrivi <code>montante(capitale, tasso, anni)</code> che restituisce <code>capitale · (1 + tasso/100)<sup>anni</sup></code> arrotondato a 2 decimali.</p>", '''
def montante(capitale, tasso, anni):
    return round(capitale * (1 + tasso / 100) ** anni, 2)
''', ts((1000, 5, 2), (100, 0, 10), (500, 3.5, 1)), ts((1, 100, 10), (2500, 2, 0)))

E("bmi", "Indice di massa corporea", "facile", "<p>Scrivi <code>bmi(peso, altezza_cm)</code> che restituisce peso / altezza² (altezza in <b>metri</b>) arrotondato a 1 decimale.</p>", '''
def bmi(peso, altezza_cm):
    return round(peso / (altezza_cm / 100) ** 2, 1)
''', ts((70, 175), (50, 160), (90, 190)), ts((100, 200),))

E("estensione", "Estensione del file", "facile", "<p>Scrivi <code>estensione(nome)</code> che restituisce ciò che segue l'<b>ultimo</b> punto del nome del file (stringa vuota se non c'è un punto). Usa <code>rfind</code> o <code>rsplit</code>.</p>", '''
def estensione(nome):
    i = nome.rfind('.')
    return nome[i + 1:] if i >= 0 else ''
''', ts("foto.jpg", "archivio.tar.gz", "README"), ts(".bashrc", "punto.", "a.b.c.d"))

E("dominio", "Dominio della email", "facile", "<p>Scrivi <code>dominio(email)</code> che restituisce la parte dopo la <code>@</code>, in minuscolo.</p>", '''
def dominio(email):
    return email.split('@')[1].lower()
''', ts("Mario.Rossi@UniRoma1.IT", "a@b.c", "x@Gmail.com"), ts("nome.cognome@studenti.uniroma1.it",))

E("raddoppia", "Doppie dappertutto", "facile", "<p>Scrivi <code>raddoppia(s)</code> che restituisce la stringa con ogni carattere ripetuto due volte (<code>'ciao'</code> → <code>'cciiaaoo'</code>).</p>", '''
def raddoppia(s):
    return ''.join(c * 2 for c in s)
''', ts("ciao", "", "a b"), ts("12", "!"))

E("sovrapposte", "Occorrenze sovrapposte", "medio", "<p>Il metodo <code>count</code> non conta le occorrenze che si sovrappongono (<code>'aaaa'.count('aa')</code> vale 2). Scrivi <code>conta_sovrapposte(s, t)</code> che invece le conta tutte (<code>'aaaa'</code>, <code>'aa'</code> → 3). <code>t</code> non è vuota.</p>", '''
def conta_sovrapposte(s, t):
    return sum(1 for i in range(len(s) - len(t) + 1) if s[i:i + len(t)] == t)
''', ts(("aaaa", "aa"), ("banana", "ana"), ("abc", "d")), ts(("", "a"), ("ababababa", "aba"), ("xxxxx", "x")))

E("anagramma", "Anagrammi", "facile", "<p>Scrivi <code>anagrammi(a, b)</code> che restituisce <code>True</code> se le due parole sono una l'anagramma dell'altra, ignorando maiuscole e minuscole.</p>", '''
def anagrammi(a, b):
    return sorted(a.lower()) == sorted(b.lower())
''', ts(("Roma", "amor"), ("ciao", "caio"), ("abc", "abd")), ts(("", ""), ("aab", "abb"), ("Listen", "Silent")))

E("tronca", "Tronca con i puntini", "facile", "<p>Scrivi <code>tronca(s, n)</code>: se <code>s</code> è lunga al massimo <code>n</code> restituiscila uguale, altrimenti restituisci i primi <code>n</code> caratteri seguiti da <code>'...'</code>.</p>", '''
def tronca(s, n):
    return s if len(s) <= n else s[:n] + '...'
''', ts(("ciao mondo", 4), ("ok", 5), ("abc", 3)), ts(("", 0), ("abcdef", 0)))

E("codici-ascii", "Somma dei codici", "facile", "<p>Scrivi <code>somma_codici(s)</code> che restituisce la somma dei codici Unicode (<code>ord</code>) di tutti i caratteri.</p>", '''
def somma_codici(s):
    return sum(ord(c) for c in s)
''', ts("abc", "", "A"), ts("Python 3", "€"))

E("lettera-successiva", "Una lettera avanti", "medio", "<p>Scrivi <code>avanti(s)</code> che sostituisce ogni lettera con la successiva nell'alfabeto inglese, mantenendo maiuscole/minuscole (<code>z</code> → <code>a</code>, <code>Z</code> → <code>A</code>); gli altri caratteri restano invariati.</p>", '''
def avanti(s):
    out = ''
    for c in s:
        if c.islower():
            c = chr((ord(c) - 97 + 1) % 26 + 97)
        elif c.isupper():
            c = chr((ord(c) - 65 + 1) % 26 + 65)
        out += c
    return out
''', ts("abc", "Zebra!", ""), ts("HAL", "xyz 123"))

E("percentuale", "Percentuale", "facile", "<p>Scrivi <code>percentuale(parte, totale)</code> che restituisce una stringa con la percentuale e <b>un</b> decimale: <code>(3, 8)</code> → <code>'37.5%'</code>.</p>", '''
def percentuale(parte, totale):
    return f'{parte / totale * 100:.1f}%'
''', ts((3, 8), (1, 3), (5, 5)), ts((0, 7), (2, 3)))

E("retta", "Retta per due punti", "medio", "<p>Scrivi <code>retta(x1, y1, x2, y2)</code> che restituisce la tupla <code>(m, q)</code> della retta <code>y = mx + q</code> passante per i due punti (con <code>x1 ≠ x2</code>), come float.</p>", '''
def retta(x1, y1, x2, y2):
    m = (y2 - y1) / (x2 - x1)
    return m, y1 - m * x1
''', ts((0, 0, 1, 1), (1, 3, 3, 7), (0, 5, 2, 5)), ts((-1, -1, 1, 3), (2, 0, 4, -4)))

E("titolo", "Ogni parola maiuscola", "facile", "<p>Scrivi <code>titolo(frase)</code> che mette in maiuscolo la prima lettera di ogni parola e in minuscolo le altre, con le parole separate da un solo spazio.</p>", '''
def titolo(frase):
    return ' '.join(p.capitalize() for p in frase.split())
''', ts("il nome della rosa", "PYTHON è BELLO", ""), ts("  doppi   spazi ", "a"))

E("binario-str", "In binario", "facile", "<p>Scrivi <code>binario(n)</code> che restituisce la rappresentazione binaria di <code>n ≥ 0</code> come stringa <b>senza</b> il prefisso <code>0b</code> (puoi usare <code>bin</code> e lo slicing).</p>", '''
def binario(n):
    return bin(n)[2:]
''', ts(5, 0, 255), ts(1, 1024))

E("pad-zeri", "Zeri davanti", "facile", "<p>Scrivi <code>codice(n, cifre)</code> che restituisce <code>n</code> come stringa con zeri davanti fino a <code>cifre</code> caratteri (<code>(42, 5)</code> → <code>'00042'</code>).</p>", '''
def codice(n, cifre):
    return str(n).zfill(cifre)
''', ts((42, 5), (12345, 3), (0, 2)), ts((7, 1), (999, 6)))

E("sostituisci-parola", "Sostituisci una parola", "facile", "<p>Scrivi <code>sostituisci(frase, vecchia, nuova)</code> che sostituisce <b>tutte</b> le occorrenze di <code>vecchia</code> con <code>nuova</code>.</p>", '''
def sostituisci(frase, vecchia, nuova):
    return frase.replace(vecchia, nuova)
''', ts(("il gatto e il topo", "il", "un"), ("aaa", "a", "bb"), ("niente", "x", "y")), ts(("", "a", "b"),))

E("numero-stringa", "Somma di stringhe", "facile", "<p>Scrivi <code>somma_stringhe(a, b)</code> che riceve due numeri interi scritti come stringhe e restituisce la loro somma come <b>stringa</b> (<code>('12', '30')</code> → <code>'42'</code>).</p>", '''
def somma_stringhe(a, b):
    return str(int(a) + int(b))
''', ts(("12", "30"), ("-5", "5"), ("0", "0")), ts(("999999999999", "1"),))

E("divisione", "Quoziente e resto", "facile", "<p>Scrivi <code>divisione(a, b)</code> che restituisce la stringa <code>'a = b * q + r'</code> con quoziente <code>q</code> e resto <code>r</code> della divisione intera (usa <code>//</code> e <code>%</code>).</p>", '''
def divisione(a, b):
    return f'{a} = {b} * {a // b} + {a % b}'
''', ts((17, 5), (10, 2), (3, 7)), ts((-7, 2), (100, 1)))

E("arrotonda-5", "Arrotonda a 5 centesimi", "medio", "<p>Scrivi <code>arrotonda5(centesimi)</code> che arrotonda un importo intero in centesimi al multiplo di 5 <b>più vicino</b> (se è esattamente a metà… non può succedere con gli interi: 2 → 0, 3 → 5).</p>", '''
def arrotonda5(centesimi):
    return (centesimi + 2) // 5 * 5
''', ts(12, 13, 0), ts(1, 2, 3, 99, 102))

E("ipotenusa", "Ipotenusa", "facile", "<p>Scrivi <code>ipotenusa(a, b)</code> che restituisce l'ipotenusa del triangolo rettangolo di cateti <code>a</code> e <code>b</code> usando <code>math.sqrt</code>.</p>", '''
import math

def ipotenusa(a, b):
    return math.sqrt(a * a + b * b)
''', ts((3, 4), (1, 1), (5, 12)), ts((0, 7), (0.3, 0.4)))

E("sconto", "Prezzo scontato", "facile", "<p>Scrivi <code>scontato(prezzo, sconto_percento)</code> che restituisce il prezzo scontato arrotondato a 2 decimali.</p>", '''
def scontato(prezzo, sconto_percento):
    return round(prezzo * (1 - sconto_percento / 100), 2)
''', ts((100, 20), (59.99, 15), (10, 0)), ts((3, 100), (19.9, 33)))

E("cifre-lettere", "Lettere e numeri", "medio", "<p>Scrivi <code>separa(s)</code> che restituisce la tupla <code>(lettere, cifre)</code>: due stringhe con, rispettivamente, le lettere e le cifre di <code>s</code> nell'ordine originale.</p>", '''
def separa(s):
    return ''.join(c for c in s if c.isalpha()), ''.join(c for c in s if c.isdigit())
''', ts("a1b2c3", "", "Ciao 2026!"), ts("12345", "abc"))

E("parole-inverse", "Parole al contrario", "facile", "<p>Scrivi <code>inverti_parole(frase)</code> che restituisce le parole della frase in ordine inverso, separate da un solo spazio.</p>", '''
def inverti_parole(frase):
    return ' '.join(frase.split()[::-1])
''', ts("uno due tre", "ciao", ""), ts("  a   b  ", "Python è un linguaggio"))

E("ogni-parola-rovescia", "Ogni parola rovesciata", "facile", "<p>Scrivi <code>rovescia_parole(frase)</code> che rovescia ogni parola ma lascia le parole nello stesso ordine, separate da un solo spazio.</p>", '''
def rovescia_parole(frase):
    return ' '.join(p[::-1] for p in frase.split())
''', ts("ciao mondo", "abc", ""), ts("Python è bello", "  x  yz "))

E("conta-parola", "Quante volte la parola", "facile", "<p>Scrivi <code>conta_parola(testo, parola)</code> che conta quante parole del testo (separate da spazi) sono <b>uguali</b> a <code>parola</code>, ignorando maiuscole/minuscole.</p>", '''
def conta_parola(testo, parola):
    return [p.lower() for p in testo.split()].count(parola.lower())
''', ts(("Il gatto e il cane e IL topo", "il"), ("abc", "ab"), ("", "x")), ts(("uno uno Uno UNO", "uno"),))

E("centro", "Il carattere centrale", "facile", "<p>Scrivi <code>centro(s)</code> che restituisce il carattere centrale se la lunghezza è dispari, i due caratteri centrali se è pari (stringa vuota per la stringa vuota).</p>", '''
def centro(s):
    n = len(s)
    return s[(n - 1) // 2: n // 2 + 1]
''', ts("abcde", "abcd", ""), ts("x", "xy", "programma"))

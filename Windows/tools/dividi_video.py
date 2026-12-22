# PYTHONLE — divide il video del corso Python (12 ore, 2,3 GB) in un file per lezione, senza ricodificare.
# Il sito li mostra nello stesso lettore come un unico video (app.js, PARTI): pesa molto meno sul browser.
# Uso:  python3 tools/dividi_video.py  [video.mp4]
# Crea media/parti/NN.mp4 e NN.vtt (sottotitoli spostati) e stampa gli inizi veri da mettere in corso.js (VIDEO.parti).
import csv, json, os, re, subprocess, sys

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(QUI, "media", "corso.mp4")
VTT = os.path.join(QUI, "media", "corso.it.vtt")
OUT = os.path.join(QUI, "media", "parti")


def secondi(s):
    p = [float(x) for x in s.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def vtt_ora(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


# inizi delle lezioni, dall'elenco LEZIONI di corso.js
js = open(os.path.join(QUI, "corso.js"), encoding="utf-8").read()
lez = js.split("const LEZIONI")[1].split("];")[0]
inizi = [secondi(x) for x in re.findall(r'\["(\d+:\d\d:\d\d)"', lez)]

os.makedirs(OUT, exist_ok=True)
lista = os.path.join(OUT, "elenco.csv")
# il taglio avviene sul primo fotogramma chiave dopo ogni inizio: niente buchi e niente sovrapposizioni
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-map", "0:v:0", "-map", "0:a:0", "-c", "copy",
                "-f", "segment", "-segment_times", ",".join(f"{t:.3f}" for t in inizi[1:]),
                "-reset_timestamps", "1", "-segment_format_options", "movflags=+faststart",
                "-segment_list", lista, os.path.join(OUT, "%02d.mp4")], check=True)
parti = [(r[0], float(r[1]), float(r[2])) for r in csv.reader(open(lista))]
os.remove(lista)

# sottotitoli: ogni pezzo ha i suoi, con gli orari spostati all'inizio del pezzo
cue = []
for blocco in re.split(r"\n\s*\n", open(VTT, encoding="utf-8").read().replace("\r", "")):
    righe = blocco.strip().split("\n")
    i = next((k for k, r in enumerate(righe) if "-->" in r), None)
    if i is None:
        continue
    a, b = [secondi(x.strip().split(" ")[0]) for x in righe[i].split("-->")]
    cue.append((a, b, "\n".join(righe[i + 1:])))
for nome, a, b in parti:
    with open(os.path.join(OUT, nome.replace(".mp4", ".vtt")), "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for x, y, testo in cue:
            if y > a and x < b:
                f.write(f"{vtt_ora(x - a)} --> {vtt_ora(min(y, b) - a)}\n{testo}\n\n")

print(json.dumps([round(a, 3) for _, a, _ in parti]))
print(f"{len(parti)} pezzi in {OUT}", file=sys.stderr)

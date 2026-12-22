#!/bin/zsh
# Pubblica PYTHONLE su GitHub con la struttura per chi scarica:
#   README.md        istruzioni
#   Mac/             il sito + "Apri PYTHONLE.command"
#   Windows/         il sito + "Avvia PYTHONLE.bat"
# Le due cartelle sono identiche tranne il file di avvio. Si copiano solo i file tracciati da git
# (quindi niente video, niente sezione Programmi, niente appunti personali).
# Uso:  zsh tools/pubblica.sh "messaggio"
set -e
SRC="$(cd "$(dirname "$0")/.." && pwd)"
PUB="$SRC/../PYTHONLE-github"
[ -d "$PUB/.git" ] || { echo "Manca la copia di pubblicazione in $PUB"; exit 1; }
cd "$PUB"
git pull -q --rebase --autostash 2>/dev/null || true
rm -rf Mac Windows
for OS in Mac Windows; do
  mkdir -p "$OS"
  (cd "$SRC" && git ls-files -z | grep -zv -e '^Mac/' -e '^Windows/' -e '^README.md$' -e '^avvia.sh$' -e '^\.gitattributes$' -e '^\.gitignore$' \
     | xargs -0 tar cf -) | tar xf - -C "$OS"
done
cp "$SRC/Mac/Apri PYTHONLE.command" Mac/ && chmod +x "Mac/Apri PYTHONLE.command"
cp "$SRC/Windows/Avvia PYTHONLE.bat" Windows/
cp "$SRC/README.md" "$SRC/.gitattributes" .
printf ".DS_Store\n__pycache__/\n*.pyc\n**/*.mp4\n" > .gitignore
git add -A
if git diff --cached --quiet; then echo "Niente da pubblicare"; exit 0; fi
git commit -q -m "${1:-Aggiornamento}" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -q
echo "Pubblicato: $(git log -1 --format=%s)"

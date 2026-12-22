#!/bin/sh
# Doppio clic su questo file per aprire PYTHONLE: accende il server del sito (se non è già acceso) e apre il browser.
# Lascia aperta la finestra del Terminale finché usi il sito; per spegnerlo chiudila.
cd "$(dirname "$0")" || exit 1
[ -f serve.py ] || cd .. || exit 1   # il sito è nella stessa cartella (o in quella sopra)
URL=http://localhost:8778/
if /usr/bin/curl -s -o /dev/null "$URL"; then
  open "$URL"
  exit 0
fi
PY=$(command -v python3)
if [ -z "$PY" ]; then
  echo "Serve Python 3: scaricalo da https://www.python.org/downloads/ e poi riapri questo file."
  read -r _
  exit 1
fi
( sleep 1.5; open "$URL" ) &
echo "PYTHONLE è acceso su $URL"
echo "Lascia aperta questa finestra mentre usi il sito. Per spegnerlo: chiudila (o premi Ctrl+C)."
exec "$PY" serve.py 8778

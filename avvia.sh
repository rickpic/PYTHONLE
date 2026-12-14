#!/bin/sh
# PYTHONLE — avvia il server locale (se non è già acceso) e apre il sito nel browser.
# Lo usa l'app PYTHONLE nel Dock (~/Applications/PYTHONLE.app).
cd "$(dirname "$0")" || exit 1
URL=http://localhost:8778/
if ! /usr/bin/curl -s -o /dev/null "$URL"; then
  for PY in /Library/Frameworks/Python.framework/Versions/3.14/bin/python3 /usr/local/bin/python3 /opt/anaconda3/bin/python3 /usr/bin/python3; do
    [ -x "$PY" ] && break
  done
  nohup "$PY" serve.py 8778 > /dev/null 2>&1 &
  for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
    sleep 0.3
    /usr/bin/curl -s -o /dev/null "$URL" && break
  done
fi
open "$URL"

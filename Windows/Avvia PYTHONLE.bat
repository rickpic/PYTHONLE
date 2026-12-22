@echo off
rem PYTHONLE per Windows: doppio clic su questo file per aprire il sito.
rem Accende il server del sito (se non e' gia' acceso) e apre il browser.
rem Lascia aperta questa finestra finche' usi il sito; per spegnerlo chiudila.
chcp 65001 >nul
cd /d "%~dp0"
rem il sito e' nella stessa cartella (o in quella sopra)
if not exist serve.py cd ..
set "URL=http://localhost:8778/"

rem se il sito e' gia' acceso, apro solo il browser
curl -s -o nul "%URL%" >nul 2>nul
if not errorlevel 1 (
  start "" "%URL%"
  exit /b 0
)

rem cerco Python 3: prima il launcher "py", poi "python"
set "PY="
py -3 --version >nul 2>nul
if not errorlevel 1 set "PY=py -3"
if not defined PY (
  python --version >nul 2>nul
  if not errorlevel 1 set "PY=python"
)
if not defined PY (
  echo Serve Python 3: scaricalo da https://www.python.org/downloads/
  echo Durante l'installazione spunta "Add python.exe to PATH", poi riapri questo file.
  pause
  exit /b 1
)

rem apro il browser dopo 2 secondi, mentre il server parte
start "" /b cmd /c "timeout /t 2 /nobreak >nul & start "" "%URL%""
echo PYTHONLE e' acceso su %URL%
echo Lascia aperta questa finestra mentre usi il sito. Per spegnerlo: chiudila (o premi Ctrl+C).
%PY% serve.py 8778
pause

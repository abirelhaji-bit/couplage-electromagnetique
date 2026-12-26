@echo off
REM ============================================================
REM  WaveCouple - lancement en un double-clic (Windows)
REM  A) Si WaveCouple.exe est present (a cote de ce fichier ou dans dist) :
REM     il est lance directement, SANS Python.
REM  B) Sinon, avec Python 3.11+ : cree l'environnement virtuel .venv (1re fois),
REM     installe requirements.txt, puis ouvre l'application (desktop.py).
REM     Mode navigateur :  run.cmd --browser
REM ============================================================
setlocal
cd /d "%~dp0"
title WaveCouple
chcp 65001 >nul

REM --- A. executable deja construit : aucun Python necessaire --
if exist "WaveCouple.exe" (
  start "" "WaveCouple.exe" %*
  exit /b 0
)
if exist "dist\WaveCouple.exe" (
  start "" "dist\WaveCouple.exe" %*
  exit /b 0
)
if exist "dist\WaveCouple\WaveCouple.exe" (
  start "" "dist\WaveCouple\WaveCouple.exe" %*
  exit /b 0
)

REM --- B. version Python : trouver Python ----------------------
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (
  where python >nul 2>nul && set "PY=python"
)
if not defined PY (
  echo.
  echo  Python n'est pas installe sur cet ordinateur - ce n'est pas grave.
  echo.
  echo  Telechargez simplement WaveCouple.exe : il n'a besoin d'aucun Python.
  echo    - sur GitHub : onglet "Releases"  ^(ou Actions, puis Artifacts, puis WaveCouple-exe^)
  echo  Placez WaveCouple.exe a cote de ce fichier, puis relancez run.cmd
  echo  ^(ou double-cliquez directement sur WaveCouple.exe^).
  echo.
  pause
  exit /b 1
)

REM --- environnement virtuel ------------------------------------
if not exist ".venv\Scripts\python.exe" (
  echo Creation de l'environnement virtuel .venv ...
  %PY% -m venv .venv
  if errorlevel 1 (
    echo [ERREUR] Impossible de creer l'environnement virtuel.
    pause
    exit /b 1
  )
)

REM --- dependances ----------------------------------------------
echo Verification des bibliotheques ...
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 (
  echo [ERREUR] Installation des bibliotheques impossible. Verifiez votre connexion Internet.
  pause
  exit /b 1
)

REM --- lancer l'application (fenetre native) --------------------
echo.
echo  WaveCouple demarre dans sa propre fenetre ...
echo  (fermez la fenetre de l'application pour tout arreter)
echo.
".venv\Scripts\python.exe" desktop.py %*

echo.
echo WaveCouple s'est arrete.
pause

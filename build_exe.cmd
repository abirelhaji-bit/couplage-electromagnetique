@echo off
REM ============================================================
REM  WaveCouple - construit WaveCouple.exe (un seul fichier)
REM  Double-clic, ou en ligne de commande :
REM      build_exe.cmd              -> dist\WaveCouple.exe
REM      build_exe.cmd --onedir     -> dist\WaveCouple\  (demarrage plus rapide)
REM      build_exe.cmd --console    -> avec console (pour deboguer)
REM ============================================================
setlocal
cd /d "%~dp0"
title WaveCouple - construction du .exe
chcp 65001 >nul

REM --- 1. trouver Python -------------------------------------
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (
  where python >nul 2>nul && set "PY=python"
)
if not defined PY (
  echo.
  echo [ERREUR] Python est introuvable.
  echo Installez Python 3.11 ou plus recent depuis https://www.python.org/downloads/
  echo et cochez "Add python.exe to PATH" pendant l'installation.
  echo.
  pause
  exit /b 1
)

REM --- 2. environnement virtuel (le meme que run.cmd) --------
if not exist ".venv\Scripts\python.exe" (
  echo Creation de l'environnement virtuel .venv ...
  %PY% -m venv .venv
  if errorlevel 1 (
    echo [ERREUR] Impossible de creer l'environnement virtuel.
    pause
    exit /b 1
  )
)

REM --- 3. bibliotheques + PyInstaller ------------------------
echo Installation des bibliotheques (la premiere fois : quelques minutes) ...
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -q -r requirements-build.txt
if errorlevel 1 (
  echo [ERREUR] Installation impossible. Verifiez votre connexion Internet.
  pause
  exit /b 1
)

REM --- 4. construction ---------------------------------------
echo.
echo Construction de l'executable - compter 2 a 5 minutes ...
echo.
".venv\Scripts\python.exe" build_exe.py %*
if errorlevel 1 (
  echo.
  echo [ERREUR] La construction a echoue. Lisez les messages ci-dessus.
  pause
  exit /b 1
)

echo.
echo ============================================================
echo  Termine !  Votre application est dans le dossier  dist
echo  (WaveCouple.exe : double-clic pour la lancer)
echo ============================================================
explorer "%~dp0dist"
pause

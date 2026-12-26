#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construit WaveCouple.exe avec PyInstaller : un seul fichier, sans console.

    python build_exe.py              ->  dist\\WaveCouple.exe     (un seul fichier)
    python build_exe.py --onedir     ->  dist\\WaveCouple\\        (dossier : demarrage plus rapide)
    python build_exe.py --console    ->  avec une console (pour voir les messages d'erreur)
    python build_exe.py --out DIR    ->  construit dans DIR (build/, dist/, WaveCouple.spec)

Prerequis :  pip install -r requirements-build.txt      (build_exe.cmd le fait pour vous)

PyInstaller ne sait pas "cross-compiler" : l'executable est construit pour le systeme sur
lequel ce script tourne. Lancez-le SOUS WINDOWS pour obtenir un .exe.

Contenu embarque : desktop.py (point d'entree), app.py (moteur + serveur Flask), index.html,
dossier vendor/ (Plotly, KaTeX, polices), numpy, scipy, flask, pywebview.
"""
from __future__ import annotations

import argparse
import os
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "WaveCouple"

# Modules inutiles ici : les exclure reduit la taille et evite d'embarquer par erreur
# des bibliotheques graphiques presentes sur la machine (pywebview utilise WebView2 sous Windows).
EXCLUDES = ["tkinter", "matplotlib", "pandas", "IPython", "pytest", "PIL",
            "PyQt5", "PyQt6", "PySide2", "PySide6", "qtpy", "gi", "cefpython3"]


def main() -> int:
    ap = argparse.ArgumentParser(description="Construit WaveCouple.exe (PyInstaller)")
    ap.add_argument("--onedir", action="store_true", help="dossier au lieu d'un seul .exe (demarrage plus rapide)")
    ap.add_argument("--console", action="store_true", help="garde une fenetre console (deboggage)")
    ap.add_argument("--out", help="dossier de construction (defaut : dossier du projet)")
    args = ap.parse_args()

    try:
        import PyInstaller.__main__ as pyinstaller
    except ImportError:
        print("PyInstaller est absent. Installez-le :  pip install -r requirements-build.txt")
        return 1

    needed = ["desktop.py", "app.py", "index.html", os.path.join("vendor", "plotly.min.js"),
              os.path.join("vendor", "katex", "katex.min.js"), os.path.join("vendor", "fonts", "fonts.css")]
    missing = [n for n in needed if not os.path.exists(os.path.join(ROOT, n))]
    if missing:
        print("Fichiers manquants dans le projet :", ", ".join(missing))
        return 1

    out = os.path.abspath(args.out) if args.out else ROOT
    sep = os.pathsep                        # ';' sous Windows, ':' ailleurs  (format "source<sep>destination")
    cmd = [
        os.path.join(ROOT, "desktop.py"),
        "--name", NAME,
        "--noconfirm", "--clean",
        "--onedir" if args.onedir else "--onefile",
        "--console" if args.console else "--windowed",
        "--paths", ROOT,
        "--hidden-import", "app",           # importe tardivement par desktop.py (apres l'ecran d'attente)
        "--add-data", f"{os.path.join(ROOT, 'index.html')}{sep}.",
        "--add-data", f"{os.path.join(ROOT, 'vendor')}{sep}vendor",
        "--distpath", os.path.join(out, "dist"),
        "--workpath", os.path.join(out, "build"),
        "--specpath", out,
    ]
    for mod in EXCLUDES:
        cmd += ["--exclude-module", mod]
    if sys.platform == "win32":
        icon = os.path.join(ROOT, "icon.ico")
        if os.path.exists(icon):
            cmd += ["--icon", icon]
        cmd += ["--hidden-import", "webview.platforms.winforms", "--hidden-import", "webview.platforms.edgechromium"]
    else:
        print("Attention : ce n'est pas Windows -> l'executable produit ne sera PAS un .exe.\n")

    print("PyInstaller :", " ".join(f'"{c}"' if " " in c else c for c in cmd[1:]), "\n")
    t0 = time.time()
    pyinstaller.run(cmd)

    exe = NAME + (".exe" if sys.platform == "win32" else "")
    target = os.path.join(out, "dist", NAME if args.onedir else exe)
    if args.onedir:
        target = os.path.join(target, exe)
    if not os.path.exists(target):
        print("\nECHEC : executable introuvable :", target)
        return 1
    size = os.path.getsize(target) / 1e6
    print(f"\nTermine en {time.time() - t0:.0f} s  ->  {target}  ({size:.0f} Mo)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

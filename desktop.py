#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WaveCouple - lanceur "application de bureau" (fenetre native avec pywebview)

    python desktop.py             fenetre native (Edge WebView2 sous Windows)
    python desktop.py --browser   ouvre le navigateur par defaut a la place
    python desktop.py --debug     fenetre native + outils de developpement (clic droit > Inspecter)
    python desktop.py --port 5000 impose le port (par defaut : un port libre choisi par le systeme)

Principe
  * le serveur Flask de app.py tourne dans un thread, sur 127.0.0.1 uniquement ;
  * pywebview affiche cette adresse dans une fenetre native ; un ecran d'attente
    est visible pendant le chargement du moteur de calcul (numpy / scipy) ;
  * fermer la fenetre arrete tout ;
  * si la fenetre native est impossible (WebView2 absent, bibliotheque manquante...),
    l'application bascule automatiquement sur le navigateur par defaut.

Une fois empaquete en .exe (build_exe.cmd), ce fichier est le point d'entree : il n'y a
pas de console, donc les messages sont ecrits dans
    %LOCALAPPDATA%\\WaveCouple\\wavecouple.log
"""
from __future__ import annotations

import argparse
import html
import logging
import os
import sys
import threading
import time
import traceback
import urllib.request
import webbrowser

APP_TITLE = "WaveCouple — Couplage entre guides d'ondes"
LOG_PATH = None            # renseigne si on doit ecrire dans un fichier (pas de console)

SPLASH = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>WaveCouple</title>
<style>
html,body{height:100%;margin:0}
body{display:grid;place-items:center;color:#e8f0ff;font-family:'Segoe UI',system-ui,sans-serif;
  background:radial-gradient(900px 600px at 15% 0%,rgba(37,99,235,.40),transparent 60%),
             radial-gradient(800px 600px at 100% 100%,rgba(124,58,237,.34),transparent 60%),#030816}
.box{text-align:center}
svg{width:170px;height:70px;overflow:visible}
path{fill:none;stroke-width:4.5;stroke-linecap:round;stroke-dasharray:320;animation:d 1.7s ease-in-out infinite}
path:nth-child(1){stroke:#22d3ee}
path:nth-child(2){stroke:#a78bfa;animation-delay:.18s;transform:translateY(7px)}
path:nth-child(3){stroke:#f472b6;animation-delay:.36s;transform:translateY(14px)}
@keyframes d{0%{stroke-dashoffset:320;opacity:.15}50%{opacity:1}100%{stroke-dashoffset:-320;opacity:.15}}
h1{margin:26px 0 6px;font-size:36px;letter-spacing:.3px;background:linear-gradient(90deg,#67e8f9,#a78bfa 55%,#f472b6);
  -webkit-background-clip:text;background-clip:text;color:transparent}
p{margin:0;color:#93a8d8;font-size:14px}
</style></head><body><div class="box">
<svg viewBox="0 0 170 60"><path d="M0 30C20-4 38-4 56 30S92 64 113 30 150-4 170 30"/><path d="M0 30C20-4 38-4 56 30S92 64 113 30 150-4 170 30"/><path d="M0 30C20-4 38-4 56 30S92 64 113 30 150-4 170 30"/></svg>
<h1>WaveCouple</h1><p>Chargement du moteur de calcul…</p></div></body></html>"""


def error_page(details: str) -> str:
    log = f"<p>Journal : <code>{html.escape(LOG_PATH)}</code></p>" if LOG_PATH else ""
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>WaveCouple - erreur</title>
<style>body{{margin:0;padding:40px;background:#030816;color:#e8f0ff;font-family:'Segoe UI',system-ui,sans-serif}}
h1{{color:#f87171}}pre{{background:#0b1b4d;padding:14px;border-radius:10px;white-space:pre-wrap;color:#fecaca}}
code{{background:#0b1b4d;padding:2px 6px;border-radius:6px}}</style></head><body>
<h1>WaveCouple n'a pas pu démarrer le moteur de calcul</h1>{log}<pre>{html.escape(details)}</pre></body></html>"""


# =============================================================================
# Utilitaires
# =============================================================================
def setup_streams() -> None:
    """.exe 'fenetre' : pas de console, donc sys.stdout / sys.stderr valent None.
    On les redirige vers un fichier journal pour ne jamais perdre un message d'erreur."""
    global LOG_PATH
    if sys.stdout is not None and sys.stderr is not None:
        return
    folder = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "WaveCouple")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "wavecouple.log")
        mode = "w" if os.path.exists(path) and os.path.getsize(path) > 500_000 else "a"
        stream = open(path, mode, encoding="utf-8", buffering=1)
        LOG_PATH = path
    except OSError:
        stream = open(os.devnull, "w", encoding="utf-8")
    if sys.stdout is None:
        sys.stdout = stream
    if sys.stderr is None:
        sys.stderr = stream
    print(f"\n--- {time.strftime('%Y-%m-%d %H:%M:%S')} - WaveCouple ---")


def message_box(text: str, icon: int = 0x40) -> int:
    """Boite de dialogue Windows (bloquante). Renvoie le bouton choisi, ou 0 si la boite n'a pas pu s'afficher
    (session sans bureau, par ex.). Ailleurs : simple message dans la console."""
    print(text)
    if sys.platform == "win32":
        try:
            import ctypes
            return int(ctypes.windll.user32.MessageBoxW(0, text, "WaveCouple", icon))
        except Exception:
            pass
    return 0


def _prewarm(engine) -> None:
    """Prepare le premier calcul (configuration par defaut) pendant que la page se charge."""
    try:
        engine._circ_zeros()
        engine.get_junction("GOR", (22.86e-3, 10.16e-3), (18e-3, 8e-3), engine.LEVELS["GOR"][3])
    except Exception:
        pass


# =============================================================================
# Serveur local
# =============================================================================
class Backend:
    """Serveur HTTP local (Flask + werkzeug) execute dans un thread."""

    def __init__(self, port: int = 0):
        self.port = port
        self.url: str | None = None
        self.httpd = None
        self._lock = threading.Lock()

    def start(self) -> str:
        with self._lock:
            if self.httpd is not None:
                return self.url
            import app as engine                    # importe numpy / scipy : partie la plus lente
            from werkzeug.serving import make_server
            logging.getLogger("werkzeug").setLevel(logging.ERROR)
            self.httpd = make_server("127.0.0.1", self.port, engine.app, threaded=True)
            self.port = self.httpd.server_port
            self.url = f"http://127.0.0.1:{self.port}/"
            threading.Thread(target=self.httpd.serve_forever, name="wavecouple-http", daemon=True).start()
            self._wait_ready()
            threading.Thread(target=_prewarm, args=(engine,), name="wavecouple-prewarm", daemon=True).start()
            print(f"Serveur local : {self.url}", flush=True)
            return self.url

    def _wait_ready(self, timeout: float = 20.0) -> None:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # ignore le proxy systeme
        end, last = time.time() + timeout, None
        while time.time() < end:
            try:
                with opener.open(self.url + "health", timeout=2) as r:
                    if r.status == 200:
                        return
            except Exception as e:                  # serveur pas encore pret
                last = e
                time.sleep(0.1)
        raise RuntimeError(f"Le serveur local ne repond pas ({last})")

    def stop(self) -> None:
        if self.httpd is not None:
            try:
                self.httpd.shutdown()
            except Exception:
                pass


# =============================================================================
# Modes d'affichage
# =============================================================================
def run_window(args, backend: Backend) -> bool:
    """Fenetre native. Renvoie True si l'interface graphique a pu demarrer
    (meme si la fenetre a ete fermee ensuite), False sinon."""
    import webview

    try:
        webview.settings["ALLOW_DOWNLOADS"] = True          # bouton "telecharger en PNG" des graphiques
    except Exception:
        pass

    window = webview.create_window(
        APP_TITLE, html=SPLASH, width=1500, height=940, min_size=(1100, 720),
        maximized=True, background_color="#030816", text_select=True, zoomable=True)
    state = {"gui": False}

    def boot() -> None:                                     # execute dans un thread, une fois la fenetre ouverte
        state["gui"] = True
        try:
            window.load_url(backend.start())
        except Exception:
            traceback.print_exc()
            try:
                window.load_html(error_page(traceback.format_exc()))
            except Exception:
                pass

    try:
        # Sous Windows on impose WebView2 (Chromium) : l'ancien moteur MSHTML afficherait mal la page.
        webview.start(boot, debug=args.debug, gui="edgechromium" if sys.platform == "win32" else None)
    except Exception:
        traceback.print_exc()
    return state["gui"]


def run_browser(args, backend: Backend, reason: str | None = None) -> None:
    """Navigateur par defaut ; le serveur tourne jusqu'a Ctrl+C (ou OK dans la boite de dialogue)."""
    url = backend.start()
    if not args.no_open:
        webbrowser.open(url)
    print(f"WaveCouple : {url}", flush=True)
    if LOG_PATH and sys.platform == "win32" and not args.no_dialog:     # .exe sans console : on garde le processus avec une boite OK
        shown = message_box(f"{reason + chr(10) + chr(10) if reason else ''}WaveCouple s'exécute dans votre navigateur :\n{url}\n\n"
                            "Cliquez sur OK pour arrêter l'application.")
        if shown:                                           # 0 = la boite n'a pas pu s'afficher : on continue de servir
            return
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="WaveCouple - application de bureau")
    ap.add_argument("--browser", action="store_true", help="ouvre le navigateur par defaut au lieu d'une fenetre native")
    ap.add_argument("--no-open", action="store_true", help="avec --browser : n'ouvre pas le navigateur (affiche seulement l'adresse)")
    ap.add_argument("--no-dialog", action="store_true", help="mode navigateur : pas de boite de dialogue, le serveur tourne jusqu'a ce qu'on l'arrete (tests automatiques)")
    ap.add_argument("--debug", action="store_true", help="active les outils de developpement dans la fenetre")
    ap.add_argument("--port", type=int, default=0, help="port du serveur local (0 = automatique)")
    args = ap.parse_args(argv)

    setup_streams()
    backend, code = Backend(args.port), 0
    try:
        use_window = not args.browser
        if use_window:
            try:
                import webview  # noqa: F401
            except Exception as e:
                print(f"pywebview indisponible : {e}")
                use_window = False
        if use_window:
            if not run_window(args, backend):
                run_browser(args, backend, "La fenêtre native n'a pas pu s'ouvrir (Microsoft Edge WebView2 est-il installé ?).")
        else:
            run_browser(args, backend)
    except KeyboardInterrupt:
        pass
    except Exception:
        traceback.print_exc()
        message_box("WaveCouple n'a pas pu démarrer.\n\n" + traceback.format_exc(limit=3)
                    + (f"\nJournal : {LOG_PATH}" if LOG_PATH else ""), 0x10)
        code = 1
    finally:
        backend.stop()
    return code


if __name__ == "__main__":
    rc = main()
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except Exception:
            pass
    os._exit(rc)        # sortie immediate : pas d'attente d'un thread de calcul encore en cours apres fermeture de la fenetre

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test automatique de l'application construite (utilise par .github/workflows/build-windows.yml).

    python ci_smoke_test.py --mode server -- dist\\WaveCouple.exe
    python ci_smoke_test.py --mode window -- dist\\WaveCouple.exe
    python ci_smoke_test.py --mode window -- python desktop.py          (test depuis les sources)

  --mode server : lance l'application en mode navigateur (sans l'ouvrir), puis verifie la page,
                  les bibliotheques embarquees et tous les calculs (GOR et GOC, bilan d'energie).
  --mode window : lance l'application normalement (fenetre native WebView2) et attend que la PAGE,
                  chargee dans la fenetre, appelle le moteur de calcul. Cela prouve que la fenetre
                  s'est ouverte et que le JavaScript de l'interface fonctionne.

Code de sortie : 0 = tout est bon, 1 = probleme (le journal de l'application est affiche).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))      # ignore tout proxy systeme


def http(url: str, body: dict | None = None, timeout: float = 120):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
    with OPENER.open(req, timeout=timeout) as r:
        return r.status, r.read()


def kill_tree(p: subprocess.Popen) -> None:
    """Arrete le processus ET ses enfants (le .exe 'un seul fichier' lance un processus fils)."""
    try:
        if sys.platform == "win32":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True, timeout=30)
        else:
            p.terminate()
        p.wait(timeout=20)
    except Exception:
        try:
            p.kill()
        except Exception:
            pass


def show_log() -> None:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    path = os.path.join(base, "WaveCouple", "wavecouple.log")
    print(f"::group::Journal de l'application ({path})")
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            print(f.read()[-6000:] or "(vide)")
    except OSError:
        print("(aucun journal)")
    print("::endgroup::")


def wait_health(base: str, p: subprocess.Popen, timeout: float, need_calls: int = 0):
    """Attend /health (et, si need_calls > 0, que la page ait appele l'API). Renvoie (ok, secondes, derniere_reponse)."""
    t0, last = time.time(), None
    while time.time() - t0 < timeout:
        if p.poll() is not None:
            return False, time.time() - t0, f"le processus s'est arrete (code {p.returncode})"
        try:
            s, b = http(base + "health", timeout=3)
            last = json.loads(b)
            if s == 200 and last.get("ok") and last.get("api_calls", 0) >= need_calls:
                return True, time.time() - t0, last
        except Exception as e:
            last = str(e)
        time.sleep(0.5)
    return False, time.time() - t0, last


def check_server(base: str) -> bool:
    ok = True
    for path in ("", "vendor/plotly.min.js", "vendor/katex/katex.min.js", "vendor/fonts/fonts.css",
                 "vendor/katex/fonts/KaTeX_Main-Regular.woff2"):
        try:
            s, b = http(base + path)
            good = s == 200 and len(b) > 100
        except Exception as e:
            s, b, good = str(e), b"", False
        ok &= good
        print(f"  {'OK ' if good else 'ERR'} GET  /{path:50s} {s} {len(b) // 1024} Ko")

    cases = {"GOR": dict(type="GOR", f=10, a1=22.86, b1=10.16, a2=18, b2=8, level=3),
             "GOC": dict(type="GOC", f=8, R1=13, R2=11.5, level=3)}
    for kind, body in cases.items():
        for ep in ("compute", "fields", "sweep", "map", "compare", "validate"):
            t1 = time.time()
            try:
                s, b = http(f"{base}api/{ep}", body)
                j = json.loads(b)
                good, extra = s == 200 and "error" not in j, ""
                if ep == "compute":
                    sc = j["s"]
                    good &= sc["balance_err"] < 1e-6 and 0 < sc["T_pct"] <= 100
                    extra = f"ROS={sc['ros']} T={sc['T_pct']} %  erreur de bilan={sc['balance_err']:.1e}"
                if ep == "validate":
                    err = max(r["balance_err"] for r in j["convergence"])
                    good &= err < 1e-6
                    extra = f"erreur de bilan max={err:.1e}"
            except Exception as e:
                good, extra, s = False, f"{type(e).__name__}: {e}", "-"
            ok &= good
            print(f"  {'OK ' if good else 'ERR'} POST /api/{ep:9s} {kind}  {s}  {time.time() - t1:4.1f} s  {extra}")
    return bool(ok)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=("server", "window"), default="server")
    ap.add_argument("--port", type=int, default=5057)
    ap.add_argument("--timeout", type=float, default=180, help="secondes d'attente du demarrage / de la fenetre")
    ap.add_argument("command", nargs="+", help="programme a lancer (apres --), par ex. dist\\WaveCouple.exe")
    args = ap.parse_args()

    cmd = list(args.command) + ["--port", str(args.port)]
    if args.mode == "server":
        cmd += ["--browser", "--no-open", "--no-dialog"]
    base = f"http://127.0.0.1:{args.port}/"
    print(f"Lancement ({args.mode}) : {' '.join(cmd)}", flush=True)
    p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ok = False
    try:
        if args.mode == "server":
            up, secs, last = wait_health(base, p, args.timeout)
            print(f"Serveur pret en {secs:.1f} s" if up else f"ECHEC : le serveur ne repond pas ({last})", flush=True)
            ok = up and check_server(base)
        else:
            up, secs, last = wait_health(base, p, args.timeout)
            if not up:
                print(f"ECHEC : le serveur local ne repond pas ({last})")
            else:
                print(f"Serveur pret en {secs:.1f} s ; attente de la page dans la fenetre ...", flush=True)
                ok, secs2, last = wait_health(base, p, args.timeout, need_calls=1)
                if ok:
                    print(f"OK : la fenetre a charge l'interface, qui a appele le moteur de calcul "
                          f"({last['api_calls']} appels apres {secs + secs2:.1f} s).")
                else:
                    print("ECHEC : le serveur tourne mais aucune page ne l'a appele "
                          f"({last}). La fenetre native ne s'est pas ouverte (WebView2 absent ?) "
                          "ou la page n'a pas demarre.")
    finally:
        kill_tree(p)
    if not ok:
        show_log()
    print("RESULTAT :", "TOUT EST BON" if ok else "PROBLEME")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

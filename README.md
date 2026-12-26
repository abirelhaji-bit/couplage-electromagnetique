# WaveCouple — couplage électromagnétique entre guides d'ondes

Mini-projet **M115 · Propagation électromagnétique** — GSR1 · S1 — 2026–2027

Application interactive (moteur de calcul Python + Flask, interface HTML/JavaScript + Plotly) qui étudie
le raccordement brusque de deux guides d'ondes de sections différentes :

- **GOR – GOR** : guides rectangulaires, mode fondamental TE₁₀
- **GOC – GOC** : guides circulaires, mode fondamental TE₁₁

Elle calcule fréquences de coupure, constantes de propagation, longueurs d'onde guidées, impédances d'onde,
coefficients de réflexion/transmission, puissances en %, ROS, et trace les cartes de champs E et H
(sections transverses + plan longitudinal, avec animation), les courbes en fonction de f et de ρ = S₂/S₁,
la carte 2D de puissance transmise, les voyants bon / moyen / mauvais couplage et la comparaison GOR vs GOC.

Elle s'utilise **dans une fenêtre d'application native** (pywebview), peut être empaquetée en **un seul `WaveCouple.exe`**
et fonctionne **hors ligne** (Plotly, KaTeX et polices sont embarqués dans `vendor/`).

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `index.html` | Interface : commandes, voyants, cartes de champs, courbes, thème bleu nuit |
| `app.py` | Moteur physique (raccordement modal avec modes évanescents) + serveur Flask |
| `desktop.py` | Lanceur : ouvre l'application dans une fenêtre native (pywebview), avec écran d'attente |
| `vendor/` | Plotly, KaTeX et polices embarqués (licences dans `vendor/LICENSES.txt`) |
| `requirements.txt` | Bibliothèques nécessaires à l'exécution (`flask`, `numpy`, `scipy`, `pywebview`) |
| `requirements-build.txt` | Idem + `pyinstaller` (pour fabriquer le `.exe`) |
| `run.cmd` | Lancement en un double-clic sous Windows : lance `WaveCouple.exe` s'il est là (sans Python), sinon crée `.venv`, installe et ouvre la fenêtre |
| `build_exe.cmd` / `build_exe.py` | Fabrication de `dist\WaveCouple.exe` avec PyInstaller (sur votre PC) |
| `.github/workflows/build-windows.yml` | GitHub construit et teste `WaveCouple.exe` pour vous (aucune installation sur votre PC) |
| `ci_smoke_test.py` | Test automatique de l'application construite (utilisé par le workflow) |
| `icon.ico` | Icône de l'application |
| `verification_fd.py` | Validation indépendante par volumes finis 2D |
| `.gitignore` | Fichiers à ne pas envoyer sur GitHub (`.venv`, `build/`, `dist/`…) |

## Utiliser l'application sans installer Python (recommandé)

Le sujet impose Python : le code (moteur de calcul, serveur) **reste donc en Python**. Mais la personne qui *utilise*
l'application n'a pas besoin de Python : GitHub fabrique pour vous un **`WaveCouple.exe`** qui contient déjà Python,
numpy et scipy. Vous n'installez rien sur votre PC et le message « Python est introuvable » n'apparaît plus.

1. Envoyer le projet sur GitHub (voir la fin de ce fichier). Le fichier `.github/workflows/build-windows.yml` lance la
   construction tout seul à chaque `git push` (compter 5 à 10 minutes).
2. Sur la page du dépôt : onglet **Actions** → cliquer sur la dernière exécution **Build Windows exe** (coche verte).
3. En bas de la page, section **Artifacts** : télécharger **`WaveCouple-exe`**, extraire le zip, double-cliquer sur
   **`WaveCouple.exe`**. C'est tout.

Pour un **lien de téléchargement permanent** (onglet **Releases**) : créer une étiquette de version,

```bash
git tag v1.0
git push origin v1.0
```

et le workflow dépose `WaveCouple.exe` (et `WaveCouple-folder.zip`, la version « dossier ») dans **Releases → v1.0**.
On peut aussi relancer une construction à la main : **Actions → Build Windows exe → Run workflow**.

Astuces :

- Posez `WaveCouple.exe` **à côté de `run.cmd`** : `run.cmd` le lance directement, sans chercher Python.
- Le workflow ne publie le `.exe` que si les tests passent (moteur de calcul, tous les calculs de l'API, bilan d'énergie) ;
  il essaie aussi d'ouvrir la vraie fenêtre WebView2 et l'indique dans le résumé de l'exécution.
- Dépôt public : gratuit. Dépôt privé : la construction consomme des minutes du quota gratuit mensuel de GitHub Actions.
- Si Windows SmartScreen ou l'antivirus se plaint du fichier non signé : *Informations complémentaires → Exécuter quand même*,
  ou utiliser `WaveCouple-folder.zip` (même application en dossier).

## Lancer l'application (avec Python)

**Fenêtre native — Windows (le plus simple)** : double-cliquer sur `run.cmd`.

**À la main (Windows / macOS / Linux)**, dans le terminal de VS Code :

```bash
python -m venv .venv
# Windows :   .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python desktop.py              # fenêtre native
python desktop.py --browser    # navigateur par défaut à la place
python desktop.py --debug      # fenêtre + outils de développement (clic droit > Inspecter)
python app.py                  # serveur seul : ouvrir http://127.0.0.1:5000 (aussi utilisable avec Live Server)
```

Sous Windows, la fenêtre utilise **Microsoft Edge WebView2** (déjà présent sur Windows 11 et sur Windows 10 à jour ;
sinon : « WebView2 Runtime » sur le site de Microsoft). Si la fenêtre native ne peut pas s'ouvrir, l'application
bascule automatiquement sur le navigateur par défaut.

## Fabriquer `WaveCouple.exe` soi-même (Windows, avec Python)

Inutile si vous utilisez le workflow GitHub ci-dessus.

1. Installer **Python 3.11 ou plus récent (64 bits)** depuis <https://www.python.org/downloads/> (cocher *Add python.exe to PATH*).
2. Double-cliquer sur **`build_exe.cmd`** (ou, dans le terminal de VS Code : `python -m pip install -r requirements-build.txt` puis `python build_exe.py`).
3. Récupérer **`dist\WaveCouple.exe`** : un seul fichier, sans console, avec l'icône ; il ne nécessite ni Python ni Internet.

Options (`build_exe.cmd --onedir`, etc.) :

| Option | Effet |
|---|---|
| *(aucune)* | un seul fichier `dist\WaveCouple.exe` |
| `--onedir` | dossier `dist\WaveCouple\` : démarrage plus rapide et moins de faux positifs antivirus |
| `--console` | garde une console (pour voir les messages en cas de problème) |

À savoir :

- **Un `.exe` PyInstaller se construit sur Windows** (il n'y a pas de compilation croisée depuis macOS / Linux) : c'est exactement ce que fait le serveur Windows de GitHub dans le workflow.
- **Premier lancement plus lent** (quelques secondes) : en mode « un seul fichier », l'exécutable se décompresse dans un dossier temporaire à chaque démarrage. Un écran d'attente s'affiche pendant ce temps.
- **Windows SmartScreen / antivirus** : un `.exe` non signé produit par PyInstaller est parfois signalé à tort. Choisir « Informations complémentaires » puis « Exécuter quand même », ou utiliser `--onedir`.
- **Journal** : l'application n'a pas de console ; en cas de problème, lire `%LOCALAPPDATA%\WaveCouple\wavecouple.log`.
- **Taille** : de l'ordre de 70 à 100 Mo (numpy + scipy + moteur de fenêtre). Le dossier `dist\` n'est pas versionné ; GitHub refuse les fichiers de plus de 100 Mo dans le dépôt : publier le `.exe` dans l'onglet **Releases** du dépôt.

## Dépannage

**« la page est vide » / « Réponse invalide du serveur »** (uniquement si la page est ouverte hors de l'application) :
tous les calculs sont faits par `app.py`. Démarrer `run.cmd` (ou `python app.py`) puis ouvrir <http://127.0.0.1:5000>.
Ne fonctionnent **pas** seuls : double-clic sur `index.html`, GitHub Pages. L'extension *Live Server* de VS Code
fonctionne seulement si `app.py` tourne en même temps ; la page affiche alors un message explicatif et se remplit
toute seule dès que le serveur répond.

**La fenêtre ne s'ouvre pas, l'application s'ouvre dans le navigateur** : WebView2 est absent ou bloqué (voir plus haut).
Le détail est dans le journal (`wavecouple.log`) pour le `.exe`, ou dans le terminal avec `python desktop.py`.

## Tests et validation

```bash
python app.py --selftest      # orthonormalité des modes, ρ = 1, bilan R+T=1, réciprocité, convergence
python verification_fd.py     # comparaison avec une résolution indépendante par volumes finis 2D
```

Résultats de référence (WR-90, 11 GHz) : écart de |Γ| avec les volumes finis d'environ 0,2 %, bilan énergétique
vérifié à la précision machine (~10⁻¹⁶).

## Modèle en bref

Raccordement modal (*mode matching*) en z = 0 : développement des champs sur la base complète des modes TE/TM de
chaque guide (modes évanescents inclus), continuité de **E** dans l'ouverture commune et de **H** dans l'ouverture,
champ nul sur la bride métallique. Hypothèses : conducteurs parfaits, air, guides coaxiaux, discontinuité abrupte,
excitation par le fondamental. Détails, seuils des voyants et limites : onglet **Modèle & validation** de l'application.

## Mettre le projet sur GitHub

```bash
git init
git add .
git commit -m "WaveCouple : couplage entre guides d'ondes"
git branch -M main
git remote add origin https://github.com/<votre-compte>/<votre-depot>.git
git push -u origin main
```

**Important** : GitHub Pages n'héberge que des pages statiques et ne peut pas exécuter `app.py`. Pour mettre le site en
ligne, utiliser un hébergeur Python (par exemple Render ou PythonAnywhere) :

- Build : `pip install -r requirements.txt gunicorn`
- Start : `gunicorn app:app`

Pour la démonstration orale (livrable L6), le plus fiable est de lancer l'application en local (`run.cmd` ou `WaveCouple.exe`).

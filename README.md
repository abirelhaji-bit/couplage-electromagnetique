# WaveCouple — Couplage électromagnétique entre guides d'ondes de sections différentes

**Mini-projet M115 · Propagation électromagnétique · GSR1 – S1 · 2026–2027**

*Étude et simulation du couplage électromagnétique entre guides d'ondes de sections différentes : influence de la fréquence et de la géométrie.*

> Équipe : *(noms des membres du groupe)* · Encadrant : *(nom de l'enseignant)*

---

## Résumé

On étudie le raccordement brusque, en un plan unique, de deux guides d'ondes métalliques de sections différentes et de même axe :
deux guides **rectangulaires** (GOR – GOR, mode fondamental TE₁₀) puis deux guides **circulaires** (GOC – GOC, mode fondamental TE₁₁).
Le problème est résolu par **raccordement modal** (*mode matching*) : les champs de part et d'autre de la jonction sont développés
sur la base complète des modes TE et TM de chaque guide, **modes évanescents compris**, puis raccordés dans l'ouverture commune.
Le moteur de calcul est écrit en Python (NumPy, SciPy) ; l'application interactive **WaveCouple** (interface HTML / Plotly dans une fenêtre native)
en tire les fréquences de coupure, constantes de propagation, longueurs d'onde guidées, impédances d'onde, coefficients de réflexion
et de transmission, puissances, ROS, cartes de champs animées, courbes en fonction de la fréquence et du rapport des sections,
carte 2D de la puissance transmise, voyants *bon / moyen / mauvais couplage* et comparaison GOR / GOC.

Principaux résultats (détails en partie IV) :

- cas de référence GOR (22,86 × 10,16 mm → 18 × 8 mm, 10 GHz, ρ = S₂/S₁ = 0,62) : **|Γ| = 0,052 ; ROS = 1,110 ; T = 99,73 %** ;
- le couplage est dominé par la **proximité de la coupure du guide 2** : le critère ROS ≤ 1,5 est atteint dès que f ≳ 1,07·f_c2, quelle que soit la façon (fréquence ou rapport des sections) dont on s'approche de cette coupure ;
- pour une même fréquence de coupure du guide 1 et un même ρ, le GOR et le GOC ont des qualités de transmission voisines (T = 99,73 % et 99,83 % à 10 GHz), mais la **bande monomode** du GOR est bien plus large (rapport 2:1 contre 1,31:1) et, en expansion, le GOC perd de la puissance par **conversion vers le mode TM₁₁** dès ρ ≳ 1,86 (T = 62,8 % pour ρ = 2) ;
- les **modes évanescents** ne sont pas négligeables pour le GOR : le modèle du fondamental seul sous-estime |Γ| d'un facteur 5 (cas de référence) ;
- bilan énergétique vérifié à la précision machine (≈ 10⁻¹⁵), réciprocité |S₂₁| = |S₁₂| vérifiée, accord de ≈ 0,2 % avec une résolution indépendante par volumes finis.

### Où trouver quoi (livrables du cahier des charges)

| Livrable | Contenu demandé | Où |
|---|---|---|
| **L1** | Étude théorique et recherche bibliographique | [Partie I](#partie-i--étude-théorique-l1) et [Bibliographie](#bibliographie) |
| **L2** | Application interactive sous Python | `app.py`, `index.html`, `desktop.py` — [Partie III](#partie-iii--lapplication-l2--l3) et [Annexe A](#annexe-a--installer-et-lancer-lapplication) |
| **L3** | Code source commenté et exécutable | `app.py` (moteur), `desktop.py`, `verification_fd.py`, `ci_smoke_test.py` — [Partie II](#partie-ii--méthode-numérique) |
| **L4** | Cartes des champs, animations, courbes caractéristiques | [Partie IV](#partie-iv--résultats-et-interprétation-l4--l5) et dossier [`docs/figures/`](docs/figures) (15 figures + animation) |
| **L5** | Rapport scientifique avec interprétation | Ce fichier, parties I à VII |
| **L6** | Présentation orale et démonstration | [Scénario de démonstration](#annexe-c--scénario-de-démonstration-5-minutes) ; l'application se lance sans installation (voir Annexe A) |

**Démarrage rapide** (Windows) : télécharger `WaveCouple.exe` (onglet *Actions* ou *Releases* du dépôt, [Annexe A](#annexe-a--installer-et-lancer-lapplication)) et le double-cliquer,
ou double-cliquer sur `run.cmd` si Python est installé.

---

## Sommaire

1. [Partie I – Étude théorique (L1)](#partie-i--étude-théorique-l1)
2. [Partie II – Méthode numérique](#partie-ii--méthode-numérique)
3. [Partie III – L'application (L2 / L3)](#partie-iii--lapplication-l2--l3)
4. [Partie IV – Résultats et interprétation (L4 / L5)](#partie-iv--résultats-et-interprétation-l4--l5)
5. [Partie V – Bilan énergétique et validation](#partie-v--bilan-énergétique-et-validation)
6. [Partie VI – Limites des approximations](#partie-vi--limites-des-approximations)
7. [Partie VII – Conclusion](#partie-vii--conclusion)
8. [Bibliographie](#bibliographie)
9. [Annexes](#annexes) : A installation et lancement · B contenu du dépôt · C scénario de démonstration · D dépannage · E GitHub

---

# Partie I – Étude théorique (L1)

## I.1 Hypothèses de travail

Elles reprennent le cahier des charges (§ 4) :

- **H1** – conducteurs parfaits, guides remplis d'air ($\varepsilon_0,\ \mu_0$) : pas de pertes ; $c = 299\,792\,458$ m/s, $\eta_0 = \sqrt{\mu_0/\varepsilon_0} \approx 376{,}73\ \Omega$ ;
- **H2** – guides **coaxiaux** (même axe de propagation $z$) ;
- **H3** – discontinuité **brusque** dans le plan $z = 0$ ; la partie plane qui dépasse (bride) est métallique, d'épaisseur nulle ;
- **H4** – régime harmonique en $e^{j\omega t}$ ; guides **semi-infinis** (le guide 2 est supposé chargé par une charge adaptée : aucune onde ne revient de $z \to +\infty$) ;
- **H5** – excitation par le **mode fondamental** d'amplitude unité, venant de $z < 0$ (TE₁₀ pour les GOR, TE₁₁ pour les GOC) ;
- **H6** – fonctionnement dans le **domaine monomode** (voir I.4). Le cahier laisse à l'étudiant le choix de prendre ou non en compte les modes évanescents : nous les prenons en compte (I.6 et IV.7).

## I.2 Modes d'un guide rectangulaire (GOR)

Guide de section $a \times b$ ($a$ selon $x$, $b$ selon $y$, $a \ge b$). Les modes se classent en TE$_{mn}$ et TM$_{mn}$ ; leur nombre d'onde de coupure et leur fréquence de coupure sont

$$k_c = \sqrt{\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2},\qquad f_c = \frac{c}{2}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}.$$

Pour le fondamental TE₁₀, avec l'origine sur un coin de la section :

$$E_y = E_0\,\sin\frac{\pi x}{a}\,e^{-j\beta z},\qquad H_x = -\frac{E_y}{Z_{TE}},\qquad H_z = \frac{j\pi}{k_0\eta_0 a}\,E_0\cos\frac{\pi x}{a}\,e^{-j\beta z},$$

le champ $E$ est donc **purement transverse**, polarisé selon $y$, nul sur les parois verticales ($x=0$ et $x=a$) et maximal au centre (figure 6).

## I.3 Modes d'un guide circulaire (GOC)

Guide de rayon $R$. Les modes TE$_{np}$ et TM$_{np}$ ($n$ : ordre azimutal, $p$ : ordre radial) ont pour fréquences de coupure

$$f_c^{TE_{np}} = \frac{c\,p'_{np}}{2\pi R},\qquad f_c^{TM_{np}} = \frac{c\,p_{np}}{2\pi R},$$

où $p_{np}$ est le $p$-ième zéro de $J_n$ et $p'_{np}$ le $p$-ième zéro de $J_n'$ (valeurs tabulées, [7]). Les valeurs utiles ici sont

| Mode | TE₁₁ | TM₀₁ | TE₂₁ | TE₀₁ = TM₁₁ | TE₁₂ |
|---|---|---|---|---|---|
| Zéro de Bessel | $p'_{11} = 1{,}8412$ | $p_{01} = 2{,}4048$ | $p'_{21} = 3{,}0542$ | $p_{11} = 3{,}8317$ | $p'_{12} = 5{,}3314$ |
| $f_c / f_c^{TE_{11}}$ | 1 | 1,306 | 1,659 | 2,081 | 2,896 |

Le fondamental est **TE₁₁**. Pour la famille $\varphi$-dépendante en $\sin\varphi$ / $\cos\varphi$ (celle qu'excite un TE₁₁ centré, voir II.3), le champ transverse s'écrit, avec $x = k_c r$,

$$\text{TE}_{1p}:\ E_r \propto \frac{J_1(x)}{x}\sin\varphi,\ \ E_\varphi \propto J_1'(x)\cos\varphi\qquad\qquad \text{TM}_{1p}:\ E_r \propto -J_1'(x)\sin\varphi,\ \ E_\varphi \propto -\frac{J_1(x)}{x}\cos\varphi .$$

## I.4 Grandeurs de propagation et domaine monomode

Pour un mode de coupure $f_c$ à la fréquence $f$ ($k_0 = 2\pi f/c$, $k_c = 2\pi f_c/c$) :

$$\beta = \sqrt{k_0^2 - k_c^2},\qquad \lambda_g = \frac{2\pi}{\beta},\qquad v_\varphi = \frac{\omega}{\beta},\qquad v_g = \frac{c^2}{v_\varphi},$$

$$Z_{TE} = \eta_0\,\frac{k_0}{\beta},\qquad Z_{TM} = \eta_0\,\frac{\beta}{k_0}.$$

Au-dessous de la coupure, $\beta = -j\alpha$ avec $\alpha = \sqrt{k_c^2 - k_0^2}$ : le mode est **évanescent** (amplitude en $e^{-\alpha |z|}$, impédance imaginaire pure : il emmagasine de l'énergie réactive mais ne transporte aucune puissance).
L'impédance d'onde $Z_{TE}$ **diverge à la coupure** ($\beta \to 0$) : c'est l'origine physique de la mauvaise adaptation quand on approche de $f_c$ du guide le plus étroit.

Le **domaine monomode** d'un guide est l'intervalle $f_c^{(1)} < f < f_c^{(2)}$ entre la coupure du fondamental et celle du mode suivant, qu'il soit excité ou non :

- GOR ($a \ge 2b$) : TE₁₀ → TE₂₀, soit $c/(2a) < f < c/a$ (rapport 2:1) ;
- GOC : TE₁₁ → TM₀₁, soit un rapport de seulement **1,306:1**.

Pour la jonction, il faut que ces deux conditions soient réunies dans les deux guides. L'application distingue quatre **régimes** :

| Régime | Situation |
|---|---|
| 0 | le fondamental est coupé dans le guide 1 : aucune propagation |
| 1 | propagatif dans le guide 1, coupé dans le guide 2 : réflexion totale, $\lvert\Gamma\rvert = 1$ |
| 2 | **monomode** dans les deux guides : cadre d'étude du cahier des charges |
| 3 | multimode : un mode supérieur peut se propager dans l'un des guides |

## I.5 Le problème de la discontinuité brusque

Le guide 1 (section $S_1$) occupe $z < 0$ et le guide 2 (section $S_2$) occupe $z > 0$. Les sections étant concentriques, l'**ouverture** $S_c = S_1 \cap S_2$ est la plus petite des deux sections. Dans le plan $z = 0$ :

1. $\mathbf{E}_t = \mathbf{0}$ sur la partie métallique du plan (la bride, $S_1 \setminus S_c$ ou $S_2 \setminus S_c$) ;
2. $\mathbf{E}_t$ est **continu** dans l'ouverture $S_c$ ;
3. $\mathbf{H}_t$ est **continu** dans l'ouverture $S_c$ (aucun courant de surface n'y circule).

Aucun mode isolé ne satisfait ces conditions : le champ doit être cherché comme **superposition de tous les modes** des deux guides.

## I.6 Raccordement modal (*mode matching*)

Chaque guide possède une base de modes (TE et TM) orthonormés : $\iint_S \mathbf{e}_k\cdot\mathbf{e}_l\,\mathrm{d}S = \delta_{kl}$, de sorte que l'amplitude $A_k$ d'un mode donne directement une puissance $\propto \mathrm{Re}(Y_k)\,\lvert A_k\rvert^2$.
Avec $Y_k$ l'admittance modale normalisée ($Y_{TE} = \beta/k_0$ et $Y_{TM} = k_0/\beta$, au facteur commun $1/\eta_0$ près), les champs transverses valent

$$\mathbf{E}_t^{(1)} = \sum_k \left(a_k e^{-j\beta_k z} + b_k e^{+j\beta_k z}\right)\mathbf{e}_k^{(1)},\qquad \mathbf{H}_t^{(1)} = \sum_k Y_k^{(1)}\left(a_k e^{-j\beta_k z} - b_k e^{+j\beta_k z}\right)\hat{z}\times\mathbf{e}_k^{(1)}\quad (z<0),$$

$$\mathbf{E}_t^{(2)} = \sum_p c_p\, e^{-j\beta_p z}\,\mathbf{e}_p^{(2)},\qquad \mathbf{H}_t^{(2)} = \sum_p Y_p^{(2)}\, c_p\, e^{-j\beta_p z}\,\hat{z}\times\mathbf{e}_p^{(2)}\quad (z>0).$$

L'excitation est le fondamental seul : $a_1 = 1$, $a_{k>1} = 0$.

On écrit le champ **dans l'ouverture** sur la base $\{\mathbf{e}_p^{(c)}\}$ des modes d'un guide virtuel de section $S_c$, $\mathbf{E}_{ap} = \sum_p x_p\,\mathbf{e}_p^{(c)}$ : cette écriture impose automatiquement la condition (1) (le champ est nul hors de l'ouverture) et la continuité de $\mathbf{E}_t$ (condition 2).
Avec les intégrales de recouvrement

$$M^{(i)}_{kp} = \iint_{S_c} \mathbf{e}_k^{(i)}\cdot\mathbf{e}_p^{(c)}\,\mathrm{d}S\qquad (i = 1, 2),$$

la projection de $\mathbf{E}_t$ sur chaque mode donne $\mathbf{a} + \mathbf{b} = M^{(1)}\mathbf{x}$ et $\mathbf{c} = M^{(2)}\mathbf{x}$.
La continuité de $\mathbf{H}_t$ (condition 3), projetée sur les modes de l'ouverture, donne $M^{(1)T}Y^{(1)}(\mathbf{a}-\mathbf{b}) = M^{(2)T}Y^{(2)}\mathbf{c}$.
En éliminant $\mathbf{b}$ et $\mathbf{c}$ on obtient un **système linéaire unique** sur les amplitudes d'ouverture :

$$\left(M^{(1)T}Y^{(1)}M^{(1)} + M^{(2)T}Y^{(2)}M^{(2)}\right)\mathbf{x} = 2\,M^{(1)T}Y^{(1)}\mathbf{a}\qquad\text{puis}\qquad \mathbf{b} = M^{(1)}\mathbf{x} - \mathbf{a},\quad \mathbf{c} = M^{(2)}\mathbf{x}.$$

Les modes évanescents interviennent par leurs admittances $Y_k$ imaginaires pures. Dans la matrice, ils jouent le rôle d'un **élément réactif localisé** à la jonction (capacité ou inductance selon la géométrie, voir [3]).

## I.7 Grandeurs de sortie

Seul le fondamental transporte la puissance « utile » :

$$\Gamma = b_1,\qquad S_{21} = c_1\sqrt{\frac{\mathrm{Re}\,Y_1^{(2)}}{\mathrm{Re}\,Y_1^{(1)}}},\qquad R = \lvert\Gamma\rvert^2,\qquad T = \lvert S_{21}\rvert^2,$$

$$\mathrm{ROS} = \frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert},\qquad \mathrm{RL} = -20\log_{10}\lvert\Gamma\rvert\ \text{(dB)},\qquad \mathrm{IL} = -10\log_{10}T\ \text{(dB)}.$$

Si, à la fréquence considérée, un mode supérieur est **propagatif** dans l'un des guides, il emporte une puissance $P_{hm}$ (modes supérieurs, réfléchis ou transmis). Le **bilan énergétique** s'écrit

$$R + T + P_{hm} = 1 \qquad (P_{hm} = 0\ \text{en régime monomode}).$$

Le rapport d'ondes stationnaires est aussi le rapport $E_{max}/E_{min}$ le long du guide 1, où l'onde incidente et l'onde réfléchie forment des ondes stationnaires de période $\lambda_g/2$ (figure 3).

## I.8 Modèle du fondamental seul et rôle des modes évanescents

Si l'on ne garde que le fondamental dans chaque guide (matrices réduites à $1\times 1$), le système donne une formule fermée :

$$\Gamma_1 = \frac{\left(M^{(1)}\right)^2 Y^{(1)} - \left(M^{(2)}\right)^2 Y^{(2)}}{\left(M^{(1)}\right)^2 Y^{(1)} + \left(M^{(2)}\right)^2 Y^{(2)}},$$

qui s'interprète comme la continuité du flux de puissance à travers l'ouverture : l'adaptation est parfaite lorsque $\left(M^{(1)}\right)^2 Y^{(1)} = \left(M^{(2)}\right)^2 Y^{(2)}$. Ce modèle est **réel** (pas de partie réactive) et ne dépend que de trois nombres : le recouvrement des champs et les deux admittances.

*Exemple (cas de référence, GOR, 10 GHz, réduction 22,86 × 10,16 → 18 × 8 mm).* L'ouverture est le guide 2, donc $M^{(2)} = 1$ ; l'intégrale de recouvrement (calculée à part par quadrature) vaut $M^{(1)} = 0{,}8648$, soit $\left(M^{(1)}\right)^2 = 0{,}7478$ ; $Y^{(1)} = \beta_1/k_0 = 0{,}7550$ et $Y^{(2)} = \beta_2/k_0 = 0{,}5536$. D'où

$$\Gamma_1 = \frac{0{,}7478\times 0{,}7550 - 0{,}5536}{0{,}7478\times 0{,}7550 + 0{,}5536} = 0{,}00982 .$$

Le moteur complet, au niveau « fondamental seul », redonne exactement 0,009819 (de même 0,048404 pour WR-90 → 15,8 × 7,9 mm à 11 GHz). Mais **le modèle complet donne $\lvert\Gamma\rvert = 0{,}0523$** : les modes évanescents créés par la discontinuité contribuent donc pour l'essentiel à la réflexion dans ce cas (partie IV.7).

---

# Partie II – Méthode numérique

## II.1 Choix de la méthode

Le raccordement modal a été retenu pour trois raisons : (i) il traite **exactement** les conditions aux limites sur la bride (contrairement à une approche purement « impédance » du fondamental), (ii) il donne directement Γ, $S_{21}$, puissances, et les **champs** de part et d'autre de la jonction (nécessaires aux cartes), (iii) il est rapide : pour le cas de référence au niveau 3, construire la jonction prend ≈ 16 ms et chaque fréquence ≈ 0,2 ms (≈ 2 ms au niveau 4), ce qui permet les balayages, la carte 2D et l'actualisation en temps réel de l'interface (mesures sur la machine de développement, à titre indicatif). Le choix du modèle et de l'algorithme est laissé à l'étudiant par le cahier des charges (§ 9).

## II.2 Algorithme (fonction `solve` de `app.py`)

1. **Construction des bases** : modes TE et TM (orthonormés, $\iint\lvert\mathbf{e}\rvert^2\,\mathrm{d}S = 1$) du guide 1, du guide 2 et du guide virtuel d'ouverture, jusqu'à un même nombre d'onde de coupure maximal $k_{max}$ (voir II.4).
2. **Intégrales de recouvrement** $M^{(1)}$ et $M^{(2)}$ : quadrature de Gauss-Legendre. En GOR, les modes sont des produits de fonctions de $x$ et de $y$ : l'intégrale se factorise en produit de deux intégrales 1D. En GOC, la dépendance azimutale est intégrée analytiquement (facteur $\pi$) et seule l'intégrale radiale est faite numériquement.
3. **Constantes de propagation et admittances** de chaque mode à la fréquence $f$ ; pour les modes sous la coupure, $\beta = -j\alpha$.
4. **Système linéaire** $\left(M^{(1)T}Y^{(1)}M^{(1)} + M^{(2)T}Y^{(2)}M^{(2)}\right)\mathbf{x} = 2M^{(1)T}Y^{(1)}\mathbf{a}$, matrice complexe dense résolue par `numpy.linalg.solve`.
5. **Post-traitement** : $\mathbf{b}$, $\mathbf{c}$, Γ, $S_{21}$, puissances par mode (seuls les modes propagatifs comptent), ROS, RL, IL, bilan $R+T+P_{hm}$.
6. **Champs** (`fields_payload`) : reconstruction des champs $\mathbf{E}$ et $\mathbf{H}$ dans les plans choisis par sommation modale, avec leurs parties réelle et imaginaire. L'interface en prend la partie réelle à la phase $\omega t$ choisie : c'est ce qui permet l'**animation** sans nouveau calcul.

Les jonctions déjà construites sont conservées en mémoire (`lru_cache`) : changer seulement la fréquence ne recalcule pas les intégrales de recouvrement.

## II.3 Symétrie et modes retenus

Les deux guides étant centrés et le fondamental étant symétrique, le problème est invariant par les symétries du fondamental : **seuls les modes de même symétrie sont excités**. Cela divise fortement le nombre d'inconnues :

- **GOR** : modes TE$_{mn}$ / TM$_{mn}$ avec $m$ impair et $n$ pair ;
- **GOC** : modes TE$_{1p}$ / TM$_{1p}$ (dépendance azimutale en $\sin\varphi$ / $\cos\varphi$).

Conséquence à connaître : TE₂₀ (GOR) et TM₀₁ (GOC) ne sont **pas excités** par un fondamental centré, même quand leur fréquence de coupure est dépassée. Le « domaine monomode » de l'application suit pourtant la définition usuelle de I.4 (aucun mode supérieur *possible*), plus prudente ; on le retrouvera au paragraphe IV.6.

## II.4 Niveaux de précision et critère de troncature

Le curseur **Précision** (niveau 1 à 4) fixe le nombre d'harmoniques de l'ouverture $N$ :

| Niveau | 1 | 2 | 3 (par défaut) | 4 |
|---|---|---|---|---|
| $N$ GOR | 1 | 3 | 5 | 8 |
| $N$ GOC | 1 | 4 | 8 | 14 |

Le niveau 1 réduit chaque base au fondamental (modèle de I.8, sans modes évanescents). Pour les niveaux supérieurs, la **même coupure** $k_{max}$ est appliquée au guide 1, au guide 2 et à l'ouverture ($k_{max} = 2N\pi/\max(b_c,\,0{,}7\,a_c)$ en GOR, $(N+\tfrac14)\pi/R_c$ en GOC, $a_c$, $b_c$, $R_c$ étant les dimensions de l'ouverture). C'est le critère de « convergence relative » : à résolution spatiale égale, un guide plus grand porte plus de modes. Pour le cas de référence, le niveau 3 utilise 57 modes dans le guide 1, 37 dans le guide 2 et 37 dans l'ouverture (niveau 4 : 147 / 91 / 91).

## II.5 Visualisation des champs

Les champs sont obtenus par sommation modale tronquée, qui présente le phénomène de Gibbs au voisinage de l'arête de la bride. Pour les cartes seulement, les amplitudes modales sont pondérées par des facteurs de Lanczos $\sigma_k = \mathrm{sinc}\!\left(k_{c,k}/(1{,}25\,k_{max})\right)$, qui atténuent les oscillations parasites. **Ces facteurs n'interviennent jamais dans le calcul de Γ, $S_{21}$, des puissances ni du ROS.**

---

# Partie III – L'application (L2 / L3)

L'application est composée d'un **moteur Python** (`app.py`, serveur Flask local sur `127.0.0.1`) et d'une **interface HTML / JavaScript** (`index.html`, Plotly) qui lui envoie les paramètres et trace les résultats. `desktop.py` ouvre l'ensemble dans une fenêtre native (pywebview). Plotly, KaTeX et les polices sont embarqués (`vendor/`) : **aucune connexion Internet n'est nécessaire**.

![Figure 1 — Onglet Synthèse](docs/figures/fig01-interface-synthese-GOR.png)

*Figure 1 – Onglet « Synthèse » : cas de référence GOR (f = 10 GHz, 22,86 × 10,16 mm → 18 × 8 mm, niveau 3). À gauche, les commandes (type de guide, fréquence, dimensions, rapport des sections, précision, seuils des voyants) ; au centre et à droite, les voyants, les grandeurs principales, le tableau par guide, le bilan de puissance, les coefficients « modèle complet » et « fondamental seul » et les premières fréquences de coupure.*

Correspondance avec le cahier des charges (§ 6 et § 7) :

| Exigence | Réalisation dans l'application | Onglet |
|---|---|---|
| Type de guide : bouton de sélection | boutons **GOR** / **GOC** | Synthèse |
| Fréquence : curseur ; dimensions : curseurs ou saisie ; rapport des sections | curseur de fréquence (avec les raccourcis « Centrer dans la bande » et $f = 1{,}15\,f_{c2}$) ; pour chaque dimension un **curseur et un champ numérique** ; $\rho = S_2/S_1$ réglable directement (curseur et champ numérique : le guide 2 garde alors son facteur de forme) ou par les dimensions du guide 2 ; préréglages (WR-90 → WR-62, expansion, marche plan E, GOC…) | Synthèse |
| Fréquences de coupure, constantes de propagation, longueurs d'onde guidées, impédances d'onde | tableau par guide : $f_c$, mode suivant, $f/f_c$, $\beta$, $\lambda_g$, $Z$, $v_\varphi/c$, $v_g/c$ | Synthèse |
| Coefficients de réflexion et de transmission, puissances en %, ROS | $\Gamma$ et $S_{21}$ (module et phase), $R$, $T$, $P_{hm}$ en %, ROS, RL, IL, bilan | Synthèse |
| Voyants bon / moyen / mauvais, critères justifiés | trois voyants, **seuils modifiables** (ROS ≤ 1,5 ; ROS ≤ 3), justification dans l'application et en IV.5 | Synthèse |
| Cartes de $E$ et $H$ dans les sections transversales des deux guides | quatre cartes (E et H, guide 1 et guide 2) à distance réglable de la jonction (curseurs 0–40 mm, de $z = 0^\pm$ à $\pm 40$ mm) | Champs & animation |
| Carte de $E$ dans un plan longitudinal traversant les deux guides | plan H ou plan E, composante instantanée ou module | Champs & animation |
| Champ au voisinage de la discontinuité | sections à $z = 0^\pm$ et vue longitudinale centrée sur $z = 0$ | Champs & animation |
| Animation temporelle de $E$ | bouton **Animer**, vitesse et phase réglables | Champs & animation |
| Actualisation automatique | toute modification d'un paramètre relance le calcul et les tracés | tous |
| Courbes $\lvert\Gamma\rvert$, $\lvert S_{21}\rvert$ en fonction de $f$ et de $\rho$ | six graphes : coefficients, puissances, ROS, en fonction de $f$ et de $\rho$, avec les régimes en couleur | Courbes |
| Carte 2D de la puissance transmise en fonction de $f$ et $\rho$ | carte $T(f,\rho)$, carte des zones bon/moyen/mauvais, carte du ROS, plages réglables | Carte 2D |
| Comparaison des deux configurations | calcul à même $f_c$ et même $\rho$, tableau de bandes et courbes | GOR vs GOC |
| Justification, bilan énergétique, validation, limites | rappel du modèle, auto-tests, convergence en fonction du niveau de précision | Modèle & validation |

Organisation du code (`app.py`, commenté et divisé en sections) :

| Fonction / classe | Rôle |
|---|---|
| `RectModes`, `CircModes` | bases de modes orthonormées (coupures, normalisation, champs) |
| `overlap_rect`, `overlap_circ` | intégrales de recouvrement par quadrature de Gauss-Legendre |
| `Junction`, `get_junction` | construction (et mémorisation) de la jonction pour un niveau de précision |
| `solve` | résolution à une fréquence (I.6, I.7) |
| `cutoffs`, `guide_info`, `regime` | coupures, grandeurs par guide, régime 0 à 3 |
| `sweep_freq`, `sweep_ratio`, `scale_guide2` | balayages en $f$ et en $\rho$ (le guide 2 conserve son facteur de forme) |
| `fields_payload` | champs dans les sections et dans le plan longitudinal |
| `validation`, `selftest` | contrôles de I.7 et V |
| routes `/api/compute`, `fields`, `sweep`, `map`, `compare`, `validate` | interface avec l'application |

---

# Partie IV – Résultats et interprétation (L4 / L5)

Toutes les figures de ce rapport sont des **captures de l'application elle-même** ; les paramètres sont rappelés sous chaque figure pour pouvoir les reproduire. Sauf mention contraire : niveau de précision 3, air, conducteurs parfaits. Les valeurs numériques citées sont celles affichées par le moteur.

## IV.1 Cas de référence GOR

Guide 1 : 22,86 × 10,16 mm (WR-90) ; guide 2 : 18 × 8 mm ; $f = 10$ GHz ; $\rho = S_2/S_1 = 144{,}0/232{,}26 = 0{,}620$.

| Grandeur | Guide 1 | Guide 2 |
|---|---|---|
| Fréquence de coupure TE₁₀ | 6,557 GHz | 8,328 GHz |
| Mode suivant (TE₂₀) | 13,114 GHz | 16,655 GHz |
| $f/f_c$ | 1,525 | 1,201 |
| $\beta$ | 158,24 rad/m | 116,03 rad/m |
| $\lambda_g$ ($\lambda_0 = 29{,}979$ mm) | 39,71 mm | 54,15 mm |
| Impédance d'onde $Z_{TE}$ | 498,97 Ω | 680,46 Ω |
| $v_\varphi / c$ | 1,3245 | 1,8062 |
| $v_g / c$ | 0,7550 | 0,5536 |

| Coefficients de la jonction | Valeur |
|---|---|
| $\Gamma$ | $0{,}0523\ \angle\ 74{,}2^\circ$ |
| $S_{21}$ | $0{,}9986\ \angle\ 2{,}6^\circ$ |
| $R$ / $T$ / $P_{hm}$ | 0,273 % / 99,727 % / 0 |
| ROS | 1,110 |
| RL / IL | 25,63 dB / 0,0119 dB |
| erreur sur le bilan $R+T+P_{hm}-1$ | $2\times 10^{-16}$ |

**Interprétation.** La jonction est bien adaptée (ROS 1,11 ; moins de 0,3 % de puissance réfléchie). Remarquons que l'estimation « naïve » par les seules impédances d'onde,
$(Z_2 - Z_1)/(Z_2 + Z_1) = 0{,}154$, **surestime d'un facteur 3** la réflexion : elle ignore que le guide 2, plus étroit, transporte la même puissance avec un champ plus intense (le recouvrement $\left(M^{(1)}\right)^2 = 0{,}748$ compense presque exactement le rapport d'admittances $Y^{(2)}/Y^{(1)} = 0{,}733$, voir I.8). L'adaptation vient donc d'une **compensation entre la réduction de section et la baisse d'admittance modale** : ce n'est pas un simple rapport d'impédances.

## IV.2 Distribution du champ au voisinage de la jonction

![Figure 2 — Ey dans le plan H](docs/figures/fig02-champ-Ey-plan-H-GOR.png)

*Figure 2 – Composante $E_y$ dans le plan H ($y=0$) à un instant donné ; cas de référence GOR.*

![Figure 3 — module de E dans le plan H](docs/figures/fig03-champ-E-module-plan-H-GOR.png)

*Figure 3 – Module $\lvert E\rvert/E_0$ dans le plan H : ondes stationnaires dans le guide 1, onde progressive dans le guide 2. Mêmes paramètres.*

![Figure 4 — E dans le plan E](docs/figures/fig04-champ-E-plan-E-GOR.png)

*Figure 4 – Composantes $E_y$ et $E_z$ dans le plan E ($x=0$) ; la marche de hauteur 10,16 → 8 mm est visible en $z = 0$. Mêmes paramètres.*

Observations :

- **Guide 1 : ondes stationnaires.** L'onde réfléchie ($\lvert\Gamma\rvert = 0{,}052$) interfère avec l'onde incidente : $\lvert E\rvert$ oscille entre $1-\lvert\Gamma\rvert$ et $1+\lvert\Gamma\rvert$, soit un rapport $E_{max}/E_{min}$ égal au ROS, $= 1{,}11$ (figure 3). Les maxima sont espacés de $\lambda_g/2 \approx 19{,}9$ mm et leurs positions se déduisent de la phase de Γ : $z_n = (2\pi n - 74{,}2^\circ)/(2\beta_1)$, soit $z \approx -4{,}1$ ; $-23{,}9$ ; $-43{,}8$ ; $-63{,}7$ mm, en accord avec la figure 3.
- **Guide 2 : onde progressive.** Le module est uniforme selon $z$ (pas d'onde réfléchie, charge adaptée), avec une longueur d'onde guidée plus grande (54,15 mm contre 39,71 mm) : on le voit aux lobes plus longs de la figure 2.
- **Champ plus intense dans le guide 2.** À puissance égale, la section étant plus petite, le maximum de $\lvert E\rvert$ est plus grand : par conservation de la puissance, $\sqrt{T\,S_1 Y^{(1)}/(S_2 Y^{(2)})} = 1{,}48$ fois celui de l'onde incidente, ce qu'on lit sur l'échelle de la figure 3 (≈ 1,5).

![Figure 5 — sections transversales à la jonction](docs/figures/fig05-champs-transversaux-jonction-GOR.png)

*Figure 5 – Sections transversales juste avant ($z = 0^-$, guide 1) et juste après ($z = 0^+$, guide 2) la jonction : $E$ en haut, $H$ en bas. Pointillés : contour de l'ouverture. Mêmes paramètres.*

- **Condition aux limites sur la bride.** En $z = 0^-$, $E$ est concentré dans l'ouverture (rectangle en pointillés) et **tend vers zéro sur la bride métallique** qui l'entoure : c'est la condition (1) de I.5, obtenue ici par le calcul et non imposée à la main. Le champ de la face $z = 0^+$ du guide 2 raccorde celui de l'ouverture (condition 2).
- **Concentration aux arêtes.** À $z = 0^+$, $E$ (normal aux parois horizontales) est renforcé près des parois $y = \pm 4$ mm, au droit de l'arête de la bride : jusqu'à ≈ 1,7 – 1,8 $E_0$ sur la carte (champ lissé, II.5 ; la série non lissée dépasse 1,9), contre ≈ 1,24 $E_0$ au centre de la face et 1,48 $E_0$ en régime établi. À $z = 0^-$, $H$ présente un liseré intense le long des bords de l'ouverture. Ce comportement est celui attendu à une arête vive métallique (champ singulier en $r^{-1/3}$, condition d'arête, voir [2]) ; le développement modal tronqué n'en donne qu'une approximation, d'où la convergence lente évoquée en V.3.

![Figure 6 — sections à 20 mm](docs/figures/fig06-champs-transversaux-z20mm-GOR.png)

*Figure 6 – Sections transversales à 20 mm de la jonction (guide 1 : $z = -20$ mm ; guide 2 : $z = +20$ mm). Mêmes paramètres.*

- **Retour au mode fondamental.** À 20 mm de la jonction (soit environ la moitié d'une longueur d'onde guidée), les cartes reprennent la forme sinusoïdale de TE₁₀ (maximum au centre, nul sur les parois verticales) : les modes évanescents créés par la discontinuité sont **déjà éteints**. Le premier d'entre eux (TE₃₀) décroît en $e^{-\alpha\lvert z\rvert}$ avec $1/\alpha = 2{,}8$ mm dans le guide 1 et 2,1 mm dans le guide 2 : son amplitude est multipliée par $8\times 10^{-4}$ (guide 1) et $7\times 10^{-5}$ (guide 2) sur 20 mm. L'influence de la discontinuité est donc limitée à quelques millimètres.

**Animation.** Le fichier [`docs/figures/anim-champ-E-GOR.gif`](docs/figures/anim-champ-E-GOR.gif) montre la propagation de $E_y$ de part et d'autre de la jonction (la propagation vers la droite et le changement de longueur d'onde en $z=0$ y sont visibles) ; dans l'application, le bouton **Animer** de l'onglet *Champs & animation* fait de même en temps réel.

![Animation du champ E](docs/figures/anim-champ-E-GOR.gif)

## IV.3 Influence de la fréquence (GOR)

Mêmes dimensions que IV.1, $f$ variable. Résultats du moteur :

| $f$ (GHz) | Régime | $\lvert\Gamma\rvert$ | ROS | $T$ (%) |
|---|---|---|---|---|
| 6 | guide 1 coupé | — | — | 0 |
| 7 ; 8 | fondamental coupé dans le guide 2 | 1 | ∞ | 0 |
| 8,5 | monomode | 0,4266 | 2,49 | 81,81 |
| 9 | monomode | 0,1745 | 1,42 | 96,96 |
| 10 | monomode | 0,0523 | 1,110 | 99,73 |
| 11 | monomode | 0,0489 | 1,103 | 99,76 |
| 12 | monomode | 0,0671 | 1,144 | 99,55 |
| 13 | monomode | 0,0816 | 1,178 | 99,33 |
| 13,5 | multimode (TE₂₀ propagatif, non excité) | 0,0874 | 1,192 | 99,24 |

![Figure 7 — courbes GOR](docs/figures/fig07-courbes-GOR.png)

*Figure 7 – Onglet « Courbes », GOR : $\lvert\Gamma\rvert$, $\lvert S_{21}\rvert$, puissances et ROS en fonction de $f$ (colonne de gauche) et de $\rho$ (colonne de droite). Teintes : gris = guide 1 coupé, rouge = fondamental coupé dans le guide 2, violet = multimode. Pointillés magenta : modèle du fondamental seul. Trait jaune : point de fonctionnement. Mêmes paramètres que IV.1.*

**Interprétation.**

1. **Trois zones.** Sous 6,557 GHz rien ne se propage. Entre 6,557 et 8,328 GHz l'onde passe dans le guide 1 mais est **totalement réfléchie** ($\lvert\Gamma\rvert = 1$, $T = 0$) : le guide 2 est sous la coupure. Au-dessus de 8,328 GHz commence la transmission.
2. **Mauvais couplage près de la coupure du guide 2.** Juste au-dessus de $f_{c2}$ (+1 %), ROS = 3,51 ; $Z_{TE}^{(2)} \to \infty$ : le guide 2 est vu comme un circuit presque ouvert. L'adaptation s'améliore très vite : ROS = 2,49 à 8,5 GHz, 1,42 à 9 GHz.
3. **Plateau d'excellente adaptation.** De 9,75 à 13,1 GHz le ROS reste compris entre 1,09 et 1,18. Le **minimum** du ROS dans le domaine monomode est **1,090 à ≈ 10,47 GHz** ; il ne vaut pas 1, et la décomposition de Γ en parties réelle et imaginaire en donne la raison : la **partie réelle**, qui suit le modèle du fondamental seul (impédances et recouvrement), s'annule vers 10,2 GHz, mais la **partie imaginaire** (réactive), apportée par les modes évanescents, vaut encore ≈ +0,04 à +0,05 : elle impose un plancher $\lvert\Gamma\rvert \approx 0{,}043$.

   | $f$ (GHz) | 9 | 9,5 | 10 | 10,47 | 11 | 12 | 13 |
   |---|---|---|---|---|---|---|---|
   | $\mathrm{Re}\,\Gamma$ (modèle complet) | 0,149 | 0,062 | 0,014 | −0,014 | −0,037 | −0,064 | −0,081 |
   | $\mathrm{Im}\,\Gamma$ (modèle complet) | 0,091 | 0,065 | 0,050 | 0,041 | 0,032 | 0,021 | 0,013 |
   | $\Gamma$ (fondamental seul, réel) | 0,149 | 0,059 | 0,010 | −0,019 | −0,042 | −0,070 | −0,086 |

4. **Remontée lente à haute fréquence.** Le ROS remonte lentement avec $f$ (1,18 à 13 GHz). Loin de la coupure, les admittances tendent vers 1 et le modèle du fondamental seul vers la limite purement géométrique $\Gamma_1 \to \left(M^2-1\right)/\left(M^2+1\right) = -0{,}144$ (avec $M^2 = 0{,}748$) : c'est le rapport des sections lui-même, et non plus la proximité de la coupure, qui commande alors la désadaptation (la partie réelle de Γ, négative, passe de −0,014 à −0,081 entre 10,47 et 13 GHz).
5. **Bande utile.** Domaine monomode : **8,33 – 13,11 GHz** ; ROS ≤ 1,5 sur 8,91 – 13,11 GHz (l'application affiche 8,933 – 13,064 GHz : la valeur dépend de la résolution de la grille de balayage). La limite haute est la coupure du TE₂₀ du guide 1 (13,114 GHz), la limite basse celle du guide 2.

## IV.4 Influence du rapport des sections (GOR)

Pour isoler l'effet de la section, le guide 2 **conserve son facteur de forme** ($a/b = 2{,}25$) ; seul $\rho = S_2/S_1$ varie, le guide 1 étant le WR-90 et $f = 10$ GHz.

| $\rho$ | Guide 2 ($a_2 \times b_2$, mm) | Régime | ROS | $T$ (%) |
|---|---|---|---|---|
| 0,4 | 14,46 × 6,43 | fondamental coupé | ∞ | 0 |
| 0,5 | 16,16 × 7,18 | monomode | 1,432 | 96,84 |
| 0,6 | 17,71 × 7,87 | monomode | 1,132 | 99,61 |
| 0,7 | 19,13 × 8,50 | monomode | 1,062 | 99,91 |
| 0,8 | 20,45 × 9,09 | monomode | 1,031 | 99,98 |
| 0,9 | 21,69 × 9,64 | monomode | 1,012 | ≈ 100 |
| 1,0 | 22,86 × 10,16 | monomode | 1,000 | 100 |
| 1,2 | 25,04 × 11,13 | monomode | 1,040 | 99,96 |
| 1,5 | 28,00 × 12,44 | monomode | 1,131 | 99,62 |
| 2,0 | 32,33 × 14,37 | multimode (TE₂₀) | 1,314 | 98,16 |
| 2,5 | 36,14 × 16,06 | multimode (TE₂₀) | 1,522 | 95,72 |

**Interprétation.**

1. **$\rho = 1$ : adaptation parfaite** ($\Gamma = 0$, $T = 1$), ce qui est un test élémentaire du modèle (V.1).
2. **Réduction ($\rho < 1$).** Le ROS décroît régulièrement quand $\rho \to 1$. Pour $\rho < 0{,}43$ le guide 2 est sous la coupure ($f_{c2} = 10$ GHz pour $a_2 = 15$ mm) : réflexion totale. Entre 0,43 et 0,5, le couplage est mauvais (ROS > 1,5 jusque vers $\rho = 0{,}495$) car on est à nouveau **près de la coupure du guide 2** : la dégradation tient à la fréquence relative $f/f_{c2}$, pas à la réduction de section en elle-même.
3. **Expansion ($\rho > 1$).** La dégradation est lente et régulière (ROS 1,13 à $\rho = 1{,}5$, 1,52 à $\rho = 2{,}5$) ; il n'y a plus de coupure à craindre dans le guide 2, seulement l'effet de la marche.
4. **Plage monomode** : $\rho \in [0{,}43\,;\,1{,}715]$ ; la borne haute (≈ 1,72 ; 1,715 sur la grille de balayage) correspond à la coupure du TE₂₀ du guide 2 à 10 GHz ($a_2 = c/f = 29{,}98$ mm). **Plage de bon couplage** (ROS ≤ 1,5 en monomode) : $\rho \in [0{,}495\,;\,1{,}715]$ (l'application affiche 0,500 – 1,700). Les valeurs de ROS > 3 dans le domaine monomode n'existent que pour $\rho \in [0{,}43\,;\,0{,}44]$, soit immédiatement au-dessus de la coupure.
5. **Une règle commune.** En fréquence (IV.3) comme en rapport des sections, ROS ≤ 1,5 est atteint dès que $f \gtrsim 1{,}07\,f_{c2}$ (8,91/8,328 = 1,07 ; pour $\rho = 0{,}495$, $f_{c2} = 9{,}3$ GHz, $f/f_{c2} = 1{,}07$). La variable pertinente est donc surtout $f/f_{c2}$.

## IV.5 Carte 2D de la puissance transmise et voyants de couplage

![Figure 8 — carte 2D de T(f,ρ)](docs/figures/fig08-carte2D-puissance-GOR.png)

*Figure 8 – Puissance transmise $T$ (%) en fonction de $f$ (5,25 – 16,39 GHz) et de $\rho$ (0,2 – 2,5), grille 50 × 60, GOR, guide 1 = WR-90. Pointillés blancs : limites des régimes. Traits pleins : seuils des voyants traduits en $T$. Étoile : point de fonctionnement.*

![Figure 9 — zones de couplage](docs/figures/fig09-carte2D-zones-GOR.png)

*Figure 9 – Mêmes données, classées en zones : vert = bon, orange = moyen, rouge = mauvais. Mêmes paramètres.*

**Lecture de la carte.**

- À gauche de la ligne verticale ($f < f_{c1} = 6{,}557$ GHz), rien ne se propage.
- La **frontière basse** (zone sombre puis rouge) est la courbe $f_{c2}(\rho) = f$ : sous cette courbe le guide 2 est coupé, et la zone rouge/orange qui la borde est la zone « près de la coupure » de IV.3 et IV.4. Elle monte quand $f$ diminue : plus on est proche de $f_{c1}$, plus il faut un $\rho$ proche de 1.
- Le long de la ligne $\rho = 1$ (guides identiques), $T = 100\,\%$ quelle que soit la fréquence ; la zone verte s'élargit autour de cette ligne.
- En haut à droite (forte expansion, haute fréquence), $T$ redescend (zone orange) : des modes supérieurs excitables (TE₃₀ puis TE₁₂, TM₁₂) deviennent propagatifs dans le guide 2 et emportent de la puissance, en même temps que la réflexion augmente. Exemple du moteur : à 14 GHz et $\rho = 2{,}5$, $T = 85{,}8\,\%$, $R = 7{,}0\,\%$ et $P_{hm} = 7{,}2\,\%$.
- Sur les points monomodes de la grille : **86,9 % sont « bon », 9,0 % « moyen » et 4,1 % « mauvais »**. La plus petite valeur de $T$ en monomode est 19,6 % (au ras de la coupure).

**Seuils des voyants (justification).**

| Voyant | ROS | $\lvert\Gamma\rvert$ | RL (dB) | $R$ | IL (dB) |
|---|---|---|---|---|---|
| **Bon** | ≤ 1,5 | ≤ 0,20 | ≥ 14,0 | ≤ 4 % | ≤ 0,18 |
| **Moyen** | 1,5 à 3 | 0,20 à 0,50 | 6,0 à 14,0 | 4 à 25 % | 0,18 à 1,25 |
| **Mauvais** | > 3 | > 0,50 | < 6,0 | > 25 % | > 1,25 |

- **ROS ≤ 1,5** est la spécification usuelle d'une interconnexion hyperfréquence passive : moins de 4 % de la puissance est renvoyée vers la source et la perte d'insertion due à la désadaptation reste inférieure à 0,2 dB.
- **ROS = 3** correspond à un quart de la puissance réfléchie : au-delà, la source voit une désadaptation sévère (instabilité des amplificateurs, ondulations en bande, tenue en puissance des guides).
- Si le fondamental est coupé dans l'un des guides, le voyant est **toujours « mauvais »**.
- Ces seuils sont des conventions d'ingénieur, pas des constantes physiques : ils sont **modifiables** dans le panneau de commande, et la carte 2D se met à jour avec eux.

## IV.6 Configuration GOC – GOC

Cas de référence : $R_1 = 13$ mm, $R_2 = 11{,}5$ mm, $f = 8$ GHz, $\rho = (R_2/R_1)^2 = 0{,}7825$.

| Grandeur | Guide 1 | Guide 2 |
|---|---|---|
| Coupure TE₁₁ | 6,758 GHz | 7,639 GHz |
| Mode suivant (TM₀₁) | 8,826 GHz | 9,978 GHz |
| $f/f_c$ | 1,184 | 1,047 |
| $\beta$ / $\lambda_g$ | 89,74 rad/m / 70,01 mm | 49,79 rad/m / 126,18 mm |
| $Z_{TE}$ | 703,86 Ω | 1268,5 Ω |

| Coefficients de la jonction | Valeur |
|---|---|
| $\Gamma$ | $0{,}2371\ \angle\ 11{,}9^\circ$ |
| $S_{21}$ | $0{,}9715\ \angle\ 2{,}2^\circ$ |
| $R$ / $T$ | 5,621 % / 94,379 % |
| ROS (voyant « moyen ») | 1,622 |
| RL / IL | 12,50 dB / 0,251 dB |
| fondamental seul | $\lvert\Gamma\rvert = 0{,}2304$ (ROS 1,599) |

![Figure 10 — champ E plan H GOC](docs/figures/fig10-champ-E-plan-H-GOC.png)

*Figure 10 – GOC, champ $E$ dans le plan contenant l'axe, à un instant donné ($R_1=13$ mm, $R_2=11{,}5$ mm, 8 GHz).*

![Figure 11 — sections GOC](docs/figures/fig11-champs-transversaux-jonction-GOC.png)

*Figure 11 – GOC, sections transversales de part et d'autre de la jonction (mêmes paramètres).*

![Figure 12 — courbes GOC](docs/figures/fig12-courbes-GOC.png)

*Figure 12 – GOC, coefficients, puissances et ROS en fonction de $f$ et de $\rho$ (mêmes paramètres).*

![Figure 13 — carte 2D GOC](docs/figures/fig13-carte2D-puissance-GOC.png)

*Figure 13 – GOC, carte $T(f,\rho)$ (mêmes paramètres).*

**Interprétation.**

1. **Influence de la fréquence.** Les coupures TE₁₁ sont 6,758 GHz (guide 1) et 7,639 GHz (guide 2). Le comportement est qualitativement celui du GOR, mais le guide 2 est ici **plus proche de sa coupure** ($f/f_{c2} = 1{,}047$) d'où le ROS de 1,62 : ROS = 3,44 à 7,7 GHz, 2,22 à 7,8 GHz, 1,62 à 8,0, 1,28 à 8,4, 1,16 à 8,8, 1,12 à 9 et 1,03 à 10 GHz. ROS ≤ 1,5 pour $f \ge 8{,}09$ GHz (l'application affiche 8,110 – 8,813 GHz dans le domaine monomode, borné par la coupure de TM₀₁).
2. **Influence du rapport des sections** (à 8 GHz). Le guide 2 est coupé pour $\rho \lesssim 0{,}715$ ; ROS = 2,14 à $\rho = 0{,}75$, 1,12 à 0,9 ; ROS ≤ 1,5 sur $\rho \in [0{,}800\,;\,1{,}200]$ dans le domaine monomode (valeurs de l'application).
3. **Second point d'adaptation en expansion.** La courbe $\lvert\Gamma\rvert(\rho)$ (figure 12, colonne de droite) présente un second minimum très marqué à $\rho \approx 2{,}08$, avec $\lvert\Gamma\rvert = 0{,}003$ (ROS 1,006, $T > 99{,}99\,\%$) : le modèle du fondamental seul (courbe pointillée) l'annonce déjà, à $\rho \approx 1{,}99$ ; il correspond à la condition $\left(M^{(1)}\right)^2 Y^{(1)} = \left(M^{(2)}\right)^2 Y^{(2)}$ de I.8, déplacée légèrement par les modes évanescents. Seul TE₁₁ se propage alors dans la famille de modes excitée (II.3).
4. **Un domaine « monomode » très étroit.** Pour ce guide 1 (7,64 – 8,82 GHz), le domaine monomode, borné par TM₀₁, n'a qu'un rapport 1,31:1. Au-delà de 8,83 GHz le régime affiché est « multimode », **bien que TM₀₁ ne soit pas excité** (II.3) : le ROS continue de décroître (1,12 à 9 GHz, 1,03 à 10 GHz, 1,05 à 12 GHz) et la puissance transmise reste supérieure à 99,4 %. La définition retenue est donc conservative.
5. **Les modes évanescents jouent peu ici** : fondamental seul $\lvert\Gamma\rvert = 0{,}2304$ contre 0,2371 avec tous les modes (+ 3 %). La réflexion est dominée par la proximité de la coupure du guide 2 : l'estimation par les impédances d'onde, $(Z_2 - Z_1)/(Z_2 + Z_1) = 0{,}286$, est ici du bon ordre de grandeur.

## IV.7 Importance des modes évanescents

| Cas | Fondamental seul (1 mode) | Modèle complet (niveau 3) | Rapport |
|---|---|---|---|
| GOR, 22,86 × 10,16 → 18 × 8, 10 GHz | $\lvert\Gamma\rvert = 0{,}0098$ (ROS 1,020) | 0,0523 (ROS 1,110) | × 5,3 |
| GOR, WR-90 → 15,8 × 7,9, 11 GHz | 0,0484 (ROS 1,102) | 0,1167 (ROS 1,264) | × 2,4 |
| GOC, $R_1=13$ → $R_2=11{,}5$ mm, 8 GHz | 0,2304 (ROS 1,599) | 0,2371 (ROS 1,622) | × 1,03 |

**Interprétation.** Pour le GOR, ignorer les modes évanescents donne une jonction « presque parfaite » alors que l'on est en réalité à ROS = 1,11 – 1,26 : l'erreur est faible en valeur absolue mais **qualitativement trompeuse** (on conclurait à une adaptation excellente là où le moteur complet prédit 0,3 % à 1,4 % de puissance réfléchie). La différence est portée par la **partie imaginaire** de Γ : à 10 GHz, le modèle complet donne $\Gamma = 0{,}014 + 0{,}050\,j$ contre $0{,}010 + 0\,j$ pour le fondamental seul (IV.3). Pour le GOC, dominé par l'effet de coupure, le fondamental seul suffit à ±3 %. Le choix du cahier des charges de laisser les modes évanescents « à l'appréciation de l'étudiant » est donc **justifié ici par une mesure** : nous les avons gardés.

## IV.8 Comparaison GOR / GOC

Comparaison à **même fréquence de coupure du guide 1** ($f_{c1} = 6{,}557$ GHz, soit $R_1 = 13{,}397$ mm pour le GOC), **même $\rho = 0{,}62$** et même fréquence $f = 10$ GHz ($f/f_{c1} = 1{,}525$).

| | GOR | GOC |
|---|---|---|
| Guide 1 | 22,86 × 10,16 mm | Ø 26,79 mm |
| Guide 2 | 18 × 8 mm | Ø 21,10 mm |
| $\lvert\Gamma\rvert$ | 0,0523 | 0,0416 |
| ROS | 1,110 | 1,087 |
| $T$ | 99,73 % | 99,83 % |
| RL / IL | 25,63 dB / 0,0119 dB | 27,62 dB / 0,0075 dB |
| Régime à 10 GHz | monomode | multimode (TM₀₁ propagatif, non excité) |
| $f_c$(mode suivant) / $f_c$(fondamental) du guide 1 | 2,00 (TE₂₀) | 1,306 (TM₀₁) |
| Bande monomode (entre $f_{c1}$ et $2f_{c1}$) | 4,77 GHz | 0,24 GHz |
| Bande de bon couplage (ROS ≤ 1,5) | 4,20 GHz | 0,00 GHz |

![Figure 14 — comparaison GOR/GOC](docs/figures/fig14-comparaison-GOR-GOC.png)

*Figure 14 – Onglet « GOR vs GOC » : tableau comparatif et courbes à même $f_{c1}$ et même $\rho$ (guides de référence ci-dessus).*

Puissance transmise en fonction de $\rho$ à $f/f_{c1} = 1{,}525$ :

| $\rho$ | 0,5 | 0,75 | 1,5 | 2,0 |
|---|---|---|---|---|
| GOR | 96,57 % | 99,95 % | 99,62 % | 98,16 % |
| GOC | 96,78 % | 99,99 % | 99,75 % | **62,78 %** |

**Interprétation.**

1. **Qualité de l'adaptation au point de fonctionnement : équivalente.** À mêmes $f_{c1}$ et $\rho$, la transmission est de l'ordre de 99,7 – 99,8 % dans les deux cas, et le GOC fait un peu mieux. La géométrie de la section (rectangulaire ou circulaire) n'est donc pas le facteur déterminant tant que l'on reste loin des coupures.
2. **Bande de fonctionnement : le GOR est très supérieur.** Le rapport entre la coupure du mode suivant et celle du fondamental est de 2 pour le GOR (TE₂₀) et de 1,306 pour le GOC (TM₀₁) : la bande monomode du GOC est environ 20 fois plus étroite ici (0,24 GHz contre 4,77 GHz). Pour le GOC, le critère « ROS ≤ 1,5 en monomode » n'est jamais atteint (0,00 GHz) : la bande où le guide 2 est transmetteur (au-dessus de $1{,}07\,f_{c2} = 8{,}9$ GHz) commence au-dessus de la coupure du TM₀₁ du guide 1 (8,56 GHz).
3. **Cette étroitesse est une limite de définition, pas de fonctionnement.** Comme TM₀₁ n'est pas excité par un TE₁₁ centré, le GOC transmet très bien au-delà (T = 99,83 % à 10 GHz). Le premier mode excitable après TE₁₁ est TM₁₁ ($f_c = 2{,}081\,f_{c1}$), ce qui donnerait une bande « sans conversion » de rapport 2,08:1 si la polarisation et le centrage sont strictement respectés. En pratique, un léger défaut de centrage ou de forme rendrait TM₀₁ excitable : la définition prudente protège contre cela.
4. **Conversion de mode en expansion (GOC).** À $f = 10$ GHz et $f_{c1} = 6{,}557$ GHz, TM₁₁ devient propagatif dans le guide 2 dès $\rho = (2{,}081\,f_{c1}/f)^2 = 1{,}86$. Pour $\rho = 1{,}8$ : $T = 97{,}52\,\%$ ; pour $\rho = 2$ : $T = 62{,}78\,\%$, avec **34,4 % de la puissance convertie en TM₁₁** ($R = 2{,}80\,\%$). Le GOR n'a pas de phénomène équivalent à ce $\rho$ : ses premiers modes excitables (TE₃₀, TE₁₂, TM₁₂) sont plus éloignés ($3\,f_{c2}$ pour TE₃₀) et $T$ reste à 98,16 %.

## IV.9 Conditions favorables à une transmission optimale

Synthèse des résultats précédents :

1. **Rester dans le domaine monomode, à distance de la coupure du guide 2** : ROS ≤ 1,5 dès $f \gtrsim 1{,}06$ – $1{,}07\,f_{c2}$ (valeurs trouvées pour le GOR en IV.3 et IV.4, et pour le GOC en IV.6 : 8,09 / 7,639 = 1,059) ; ROS < 1,15 pour $1{,}17\,f_{c2} \lesssim f \lesssim 1{,}44\,f_{c2}$ en GOR (9,75 à 12 GHz).
2. **Choisir $\rho$ proche de 1.** En GOR à $f/f_{c1} = 1{,}525$, $\rho \in [0{,}6\,;\,1{,}5]$ donne $T \ge 99{,}6\,\%$ et ROS $\le 1{,}14$. Pour une réduction, $\rho \gtrsim 0{,}5$ ; pour une expansion, rien ne l'interdit tant qu'aucun mode excitable n'apparaît dans le guide 2.
3. **En expansion, vérifier que le guide 2 reste sous la coupure du premier mode excitable** (TE₃₀ ou TE₁₂ en GOR, TM₁₁ en GOC), sinon la puissance est transférée vers ce mode (IV.8).
4. **Le minimum de $\lvert\Gamma\rvert$ n'est pas zéro** hors de $\rho = 1$ : il y a en général un compromis fréquence/section (ex. GOR : ROS min = 1,090 à 10,47 GHz) ; un second point presque parfait existe cependant en GOC pour $\rho \approx 2{,}08$ (IV.6).
5. **Préférer le GOR si l'on veut une large bande**, le GOC si c'est la symétrie de révolution qui importe, en acceptant sa bande monomode étroite.

---

# Partie V – Bilan énergétique et validation

La validation est faite à trois niveaux : cohérence interne, comparaison à une solution indépendante, convergence numérique. Les contrôles internes se relancent avec `python app.py --selftest` (et sont aussi disponibles dans l'onglet *Modèle & validation*).

## V.1 Contrôles internes (`python app.py --selftest`)

| Contrôle | Résultat |
|---|---|
| Orthonormalité des bases modales ($\iint \mathbf{e}_k\cdot\mathbf{e}_l\,\mathrm{d}S = \delta_{kl}$) | écart maximal ≈ 5·10⁻¹⁵ (GOR et GOC) |
| $\rho = 1$ (guides identiques) | $\Gamma = 0$, $T = 1$ |
| Bilan énergétique $R + T + P_{hm} = 1$ sur 6 géométries (GOR et GOC) | erreur ≤ 1,1·10⁻¹⁵ |
| Réciprocité $\lvert S_{21}\rvert = \lvert S_{12}\rvert$ (jonction calculée dans les deux sens) | écart ≤ 3,3·10⁻¹⁶ |

*Commentaire.* Le bilan $R+T+P_{hm}=1$ est un contrôle de **cohérence algébrique** (le système a bien été assemblé et résolu : sans pertes, la puissance se conserve) ; il ne prouve pas à lui seul que les conditions aux limites sont les bonnes. D'où les contrôles suivants.

## V.2 Contrôle indépendant par volumes finis

`verification_fd.py` résout le même problème par une **méthode complètement différente** (volumes finis 2D, maillage de pas $h$, sans aucun développement modal) et compare $\lvert\Gamma\rvert$ :

| Cas (2D) | Raccordement modal | Volumes finis |
|---|---|---|
| Marche plan H : 22,86 → 15,8 mm, 11 GHz | niveau 2 : 0,22236 ; niveau 3 : 0,22294 ; **niveau 4 : 0,22331** | $h=0{,}1$ mm : **0,22377** |
| Marche plan E : 10,16 → 6 mm | niveau 3 : 0,26397 ; **niveau 4 : 0,26395** | $h=0{,}1$ mm : 0,26602 ; $0{,}05$ mm : 0,26349 ; $0{,}025$ mm : **0,26345** |

L'accord est de **≈ 0,2 %** dans les deux cas (marche plan H : 0,22331 contre 0,22377 ; marche plan E : 0,26395 contre 0,26345 à $h = 0{,}025$ mm). Les volumes finis convergent d'ailleurs en $h$ vers la valeur du raccordement modal.

Un second contrôle, à la main : la formule fermée du modèle du fondamental seul (I.8), évaluée avec une quadrature indépendante (`scipy.integrate.quad`), donne 0,009819 et 0,048404, soit exactement les valeurs du moteur au niveau 1.

*Limite de la validation.* Les comparaisons par volumes finis portent sur des marches « planes » (une seule dimension change), qui se ramènent à un problème 2D. La réduction simultanée de $a$ et $b$ (cas de référence) et la géométrie circulaire ne disposent pas d'un contrôle indépendant équivalent : elles reposent sur le même code, qui a été validé sur les cas 2D, sur les contrôles de V.1 et sur la convergence de V.3.

## V.3 Convergence en fonction du nombre de modes

![Figure 15 — convergence modale](docs/figures/fig15-convergence-modale-GOR.png)

*Figure 15 – Onglet « Modèle & validation » : convergence de $\lvert\Gamma\rvert$ avec le niveau de précision (cas de référence GOR).*

| Niveau | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| GOR 22,86×10,16 → 18×8, 10 GHz : $\lvert\Gamma\rvert$ | 0,009819 | 0,051003 | **0,052289** | 0,053242 |
| modes dans l'ouverture | 1 | 12 | 37 | 91 |
| GOR WR-90 → 15,8×7,9, 11 GHz : $\lvert\Gamma\rvert$ | 0,048404 | 0,118944 | **0,116650** | 0,117169 |
| modes dans l'ouverture | 1 | 16 | 41 | 103 |
| GOC $R_1=13$, $R_2=11{,}5$ mm, 8 GHz : $\lvert\Gamma\rvert$ | 0,230425 | 0,237307 | **0,237083** | 0,237234 |
| modes dans l'ouverture | 1 | 8 | 16 | 28 |

Le bilan énergétique est vérifié à ≤ 1,1·10⁻¹⁵ à chaque niveau ; la réciprocité à ≈ 10⁻¹⁶. Du niveau 3 (par défaut) au niveau 4, $\lvert\Gamma\rvert$ varie de 1,8 % (GOR de référence), 0,45 % (WR-90 → 15,8 × 7,9 mm) et 0,06 % (GOC) en valeur relative, soit une variation du ROS inférieure à 0,003 dans tous les cas. Le niveau 3 est donc un bon compromis précision/temps de calcul ; le niveau 4 est disponible pour une vérification. La convergence est lente pour le GOR du fait de la singularité d'arête (IV.2), mais sans conséquence sur les conclusions de ce rapport.

## V.4 Contrôles visuels sur les champs

Les cartes de la figure 5 (E à $z=0^-$ nul sur la bride, continuité avec la face $z=0^+$), la périodicité $\lambda_g/2$ des ondes stationnaires et leurs positions prédites par la phase de $\Gamma$ (IV.2), et le rapport de champ 1,48 attendu par conservation de la puissance sont trois contrôles qualitatifs que les champs reconstruits satisfont.

---

# Partie VI – Limites des approximations

- **Pas de pertes** (H1) : les pertes ohmiques des parois et dans le diélectrique sont ignorées. Sur les quelques centimètres étudiés, leur effet est négligeable devant les phénomènes de désadaptation, mais le modèle ne prédit pas l'atténuation d'une longue ligne ni la dégradation du facteur de qualité près de la coupure.
- **Guides semi-infinis, charge adaptée** (H4) : on suppose qu'aucune onde ne revient du guide 2. Un guide 2 court, fermé sur une autre discontinuité, produirait des réflexions multiples non modélisées.
- **Discontinuité unique, bride d'épaisseur nulle, parfaitement centrée** (H2, H3) : un décentrage ou une bride épaisse ne sont pas pris en compte.
- **Excitation par le seul fondamental, structure symétrique** : seuls les modes de même symétrie que le fondamental sont retenus (II.3). Un défaut de centrage ou de polarisation exciterait d'autres modes (TE₂₀, TM₀₁…), non prédits. Le domaine monomode prudent de l'application sert à garder une marge face à ce risque.
- **Troncature modale** : le développement est limité à $N$ harmoniques ; l'erreur résiduelle est de l'ordre de 1 à 2 % sur $\lvert\Gamma\rvert$ pour le GOR au niveau 3 (V.3) et sensiblement moins pour le GOC. La singularité d'arête n'est approchée que de façon lissée.
- **Validation partielle** : l'indépendance de la validation est établie pour des marches 2D ; les géométries à deux dimensions variables et le GOC reposent sur les contrôles de cohérence et de convergence (V.2).
- **Seuils des voyants** : ce sont des conventions justifiées (IV.5), pas des limites physiques. Le voyant ne tient compte que de la réflexion du fondamental : la puissance convertie en modes supérieurs propagatifs n'apparaît pas dans le ROS, mais dans $P_{hm}$ et dans $T$ (cas GOC de IV.8).
- **Définition prudente du domaine monomode** (IV.6, IV.8) : le régime « multimode » est déclaré dès qu'un mode supérieur *peut* se propager, même s'il n'est pas excité par la symétrie. Les bandes monomodes du GOC sont de ce fait sous-estimées pour l'usage « idéal ».

---

# Partie VII – Conclusion

Un modèle de raccordement modal avec modes évanescents a été développé et implémenté en Python pour l'étude du couplage entre deux guides d'ondes rectangulaires ou circulaires de sections différentes. Le modèle est cohérent (bilan énergétique et réciprocité à la précision machine), validé par une méthode indépendante (≈ 0,2 %) et convergé (< 2 % entre les niveaux 3 et 4). L'application interactive qui l'accompagne fournit toutes les grandeurs demandées par le cahier des charges (coupures, constantes de propagation, impédances, Γ, T, ROS), les cartes de champs animées, les courbes et la carte 2D, et des voyants de couplage dont les seuils sont justifiés.

Les résultats montrent que : (i) la qualité du couplage est gouvernée en premier lieu par la **distance à la coupure du guide 2** ($f/f_{c2} \gtrsim 1{,}07$ pour ROS ≤ 1,5) et par $\rho$ ; (ii) la transmission est optimale pour $\rho$ proche de 1 et en milieu de bande ; (iii) les **modes évanescents** ne sont pas négligeables pour les guides rectangulaires ; (iv) à même coupure et même $\rho$, GOR et GOC transmettent aussi bien, mais le GOR dispose d'une **bande monomode beaucoup plus large** et le GOC subit une **conversion de mode** vers TM₁₁ dès que $\rho$ dépasse ≈ 1,86 dans le cas étudié.

Perspectives : prise en compte des pertes, d'un décentrage ou d'une rotation des guides (modes non symétriques), de guides de longueur finie et de transitions progressives (tapers) à comparer à la marche brusque.

---

# Bibliographie

Les références [1]–[7] sont les ouvrages classiques sur lesquels s'appuie cette étude ; [8] et [9] citent les bibliothèques utilisées. *(Compléter / vérifier éditions et pages auprès de la bibliothèque avant remise.)*

1. D. M. Pozar, *Microwave Engineering*, 4ᵉ éd., Wiley, 2012. (guides d'ondes, modes TE/TM, discontinuités, ROS)
2. R. E. Collin, *Foundations for Microwave Engineering*, 2ᵉ éd., IEEE Press / Wiley, 2001. (développement modal, discontinuités de guides)
3. N. Marcuvitz (éd.), *Waveguide Handbook*, MIT Radiation Laboratory Series, vol. 10, McGraw-Hill, 1951. (circuits équivalents des discontinuités)
4. R. F. Harrington, *Time-Harmonic Electromagnetic Fields*, McGraw-Hill, 1961 (réimpr. IEEE Press / Wiley, 2001). (guides d'ondes, conditions aux limites)
5. J. D. Jackson, *Classical Electrodynamics*, 3ᵉ éd., Wiley, 1999. (propagation guidée, conditions aux limites sur un conducteur parfait)
6. A. Wexler, « Solution of Waveguide Discontinuities by Modal Analysis », *IEEE Trans. Microwave Theory Tech.*, vol. 15, n° 9, pp. 508–517, sept. 1967. (méthode de raccordement modal)
7. M. Abramowitz et I. A. Stegun, *Handbook of Mathematical Functions*, National Bureau of Standards, 1964. (zéros des fonctions de Bessel)
8. C. R. Harris *et al.*, « Array programming with NumPy », *Nature*, vol. 585, pp. 357–362, 2020.
9. P. Virtanen *et al.*, « SciPy 1.0: fundamental algorithms for scientific computing in Python », *Nature Methods*, vol. 17, pp. 261–272, 2020.

---

# Annexes

## Annexe A – Installer et lancer l'application

### A.1 Sans installer Python (recommandé)

Le sujet impose Python : le code (moteur de calcul, serveur) **reste donc en Python**. Mais la personne qui *utilise* l'application n'a pas besoin de Python : GitHub fabrique un **`WaveCouple.exe`** qui contient déjà Python, NumPy et SciPy.

1. Envoyer le projet sur GitHub. Le fichier `.github/workflows/build-windows.yml` lance la construction à chaque `git push` (compter 5 à 10 minutes).
2. Sur la page du dépôt : onglet **Actions** → dernière exécution **Build Windows exe** (coche verte).
3. En bas de la page, section **Artifacts** : télécharger **`WaveCouple-exe`**, extraire le zip, double-cliquer sur **`WaveCouple.exe`**.

Pour un **lien de téléchargement permanent** (onglet **Releases**) : créer une étiquette de version,

```bash
git tag v1.0
git push origin v1.0
```

et le workflow dépose `WaveCouple.exe` (et `WaveCouple-folder.zip`, la version « dossier ») dans **Releases → v1.0**. On peut aussi relancer une construction à la main : **Actions → Build Windows exe → Run workflow**.

Astuces :

- Poser `WaveCouple.exe` **à côté de `run.cmd`** : `run.cmd` le lance directement, sans chercher Python.
- Le workflow ne publie le `.exe` que si les tests passent (moteur, toutes les routes de l'API, bilan d'énergie) ; il essaie aussi d'ouvrir la vraie fenêtre WebView2 et l'indique dans le résumé de l'exécution.
- Dépôt public : gratuit. Dépôt privé : la construction consomme des minutes du quota mensuel gratuit de GitHub Actions.
- Si Windows SmartScreen ou l'antivirus se plaint du fichier non signé : *Informations complémentaires → Exécuter quand même*, ou utiliser `WaveCouple-folder.zip` (même application, en dossier).

### A.2 Avec Python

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
python app.py                  # serveur seul : ouvrir http://127.0.0.1:5000
```

Sous Windows, la fenêtre utilise **Microsoft Edge WebView2** (présent sur Windows 11 et Windows 10 à jour ; sinon : « WebView2 Runtime » sur le site de Microsoft). Si la fenêtre native ne peut pas s'ouvrir, l'application bascule automatiquement sur le navigateur par défaut.

### A.3 Fabriquer `WaveCouple.exe` soi-même (Windows)

Inutile si l'on utilise le workflow GitHub.

1. Installer **Python 3.11 ou plus récent (64 bits)** depuis <https://www.python.org/downloads/> (cocher *Add python.exe to PATH*).
2. Double-cliquer sur **`build_exe.cmd`** (ou, dans le terminal : `python -m pip install -r requirements-build.txt` puis `python build_exe.py`).
3. Récupérer **`dist\WaveCouple.exe`** : un seul fichier, sans console, avec l'icône ; il ne nécessite ni Python ni Internet.

| Option de `build_exe.cmd` | Effet |
|---|---|
| *(aucune)* | un seul fichier `dist\WaveCouple.exe` |
| `--onedir` | dossier `dist\WaveCouple\` : démarrage plus rapide, moins de faux positifs antivirus |
| `--console` | garde une console (pour voir les messages en cas de problème) |

- Un `.exe` PyInstaller se construit **sur Windows** (pas de compilation croisée) : c'est ce que fait le serveur Windows de GitHub dans le workflow.
- Premier lancement plus lent (quelques secondes) : en mode « un seul fichier », l'exécutable se décompresse dans un dossier temporaire à chaque démarrage ; un écran d'attente s'affiche.
- Journal : l'application n'a pas de console ; en cas de problème, lire `%LOCALAPPDATA%\WaveCouple\wavecouple.log`.
- Taille : de l'ordre de 70 à 100 Mo (NumPy + SciPy + moteur de fenêtre). GitHub refuse les fichiers de plus de 100 Mo dans le dépôt : publier le `.exe` dans **Releases**.

## Annexe B – Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `README.md` | ce rapport |
| `docs/figures/` | figures et animation du rapport (captures de l'application) |
| `index.html` | interface : commandes, voyants, cartes de champs, courbes, thème bleu nuit |
| `app.py` | moteur physique (raccordement modal avec modes évanescents) + serveur Flask |
| `desktop.py` | lanceur : fenêtre native (pywebview), avec écran d'attente |
| `vendor/` | Plotly, KaTeX et polices embarqués (licences dans `vendor/LICENSES.txt`) |
| `requirements.txt` | bibliothèques d'exécution (`flask`, `numpy`, `scipy`, `pywebview`) |
| `requirements-build.txt` | idem + `pyinstaller` (pour fabriquer le `.exe`) |
| `run.cmd` | lancement en un double-clic sous Windows : `WaveCouple.exe` s'il est là (sans Python), sinon crée `.venv`, installe et ouvre la fenêtre |
| `build_exe.cmd` / `build_exe.py` | fabrication de `dist\WaveCouple.exe` avec PyInstaller |
| `.github/workflows/build-windows.yml` | GitHub construit et teste `WaveCouple.exe` |
| `ci_smoke_test.py` | test automatique de l'application construite (utilisé par le workflow) |
| `icon.ico` | icône de l'application |
| `verification_fd.py` | validation indépendante par volumes finis 2D (V.2) |
| `.gitignore` | fichiers à ne pas envoyer sur GitHub (`.venv`, `build/`, `dist/`…) |

Tests :

```bash
python app.py --selftest      # orthonormalité, ρ = 1, bilan R+T+Phm = 1, réciprocité, convergence
python verification_fd.py     # comparaison avec une résolution indépendante par volumes finis 2D
```

## Annexe C – Scénario de démonstration (5 minutes)

1. **Synthèse** – GOR, préréglage par défaut : montrer les trois voyants, le tableau par guide, $R$, $T$, ROS, le bilan de puissance et l'écart entre « modèle complet » et « fondamental seul ».
2. **Fréquence** – descendre le curseur vers 8,4 GHz : le voyant passe à « moyen » puis « mauvais » ; à 8,3 GHz le fondamental est coupé dans le guide 2 ($\lvert\Gamma\rvert = 1$).
3. **Champs & animation** – lancer **Animer** ; montrer le plan H, le plan E, puis les sections à $z = 0^\pm$ (champ nul sur la bride) et à 20 mm.
4. **Courbes** – $\lvert\Gamma\rvert$, $T$ et ROS en fonction de $f$ et de $\rho$ ; montrer les bandes de bon couplage affichées en en-tête.
5. **Carte 2D** – repérer la coupure du guide 2, le couloir $\rho \approx 1$, la zone de forte expansion.
6. **GOR vs GOC** – même $f_{c1}$, même $\rho$ : comparer les bandes monomodes (4,77 contre 0,24 GHz) ; régler $\rho = 2$ en GOC pour montrer la conversion vers TM₁₁.
7. **Modèle & validation** – rappeler le bilan énergétique, l'accord avec les volumes finis et la convergence en fonction du niveau.

## Annexe D – Dépannage

**« La page est vide » / « Réponse invalide du serveur »** (uniquement si la page est ouverte hors de l'application) : tous les calculs sont faits par `app.py`. Démarrer `run.cmd` (ou `python app.py`) puis ouvrir <http://127.0.0.1:5000>. Ne fonctionnent **pas** seuls : double-clic sur `index.html`, GitHub Pages. L'extension *Live Server* de VS Code fonctionne seulement si `app.py` tourne en même temps ; la page affiche alors un message explicatif et se remplit toute seule dès que le serveur répond.

**La fenêtre ne s'ouvre pas, l'application s'ouvre dans le navigateur** : WebView2 est absent ou bloqué. Le détail est dans le journal (`wavecouple.log`) pour le `.exe`, ou dans le terminal avec `python desktop.py`.

## Annexe E – Mettre le projet sur GitHub

```bash
git init
git add .
git commit -m "WaveCouple : couplage entre guides d'ondes"
git branch -M main
git remote add origin https://github.com/VOTRE-COMPTE/VOTRE-DEPOT.git
git push -u origin main
```

*(Remplacer `VOTRE-COMPTE` et `VOTRE-DEPOT` ; ne pas taper de chevrons `<` `>` dans l'invite de commandes Windows.)*

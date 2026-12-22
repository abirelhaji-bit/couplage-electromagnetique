
# Étude et simulation du couplage électromagnétique entre guides d’ondes

## Présentation du projet

Ce projet consiste à développer une application interactive permettant d'étudier et de simuler le couplage électromagnétique entre deux guides d'ondes de sections différentes.

L'objectif principal est d'analyser l'influence de la fréquence de fonctionnement et du rapport des sections sur la qualité de transmission de l'énergie électromagnétique.

Ce projet est réalisé dans le cadre du module **M115 – Propagation électromagnétique**, Filière GSR1 – Semestre 1, année universitaire 2026–2027.

## Objectifs du projet

- Étudier le couplage entre deux guides d'ondes de sections différentes.
- Analyser l'influence de la fréquence sur la transmission.
- Étudier l'effet du rapport des sections.
- Visualiser la distribution des champs électromagnétiques.
- Calculer les coefficients de réflexion et de transmission.
- Identifier les conditions favorables à une transmission optimale.
- Comparer les performances des guides rectangulaires et circulaires.

## Configurations étudiées

Deux configurations sont considérées :

### 1. GOR – GOR
Couplage entre deux guides d'ondes rectangulaires de sections différentes, fonctionnant en mode fondamental TE₁₀.

### 2. GOC – GOC
Couplage entre deux guides d'ondes circulaires de sections différentes, fonctionnant en mode fondamental TE₁₁.

## Fonctionnalités de l'application

### Paramètres d'entrée
- Sélection du type de guide : GOR ou GOC.
- Réglage de la fréquence de fonctionnement.
- Modification des dimensions des guides.
- Réglage du rapport des sections.

### Grandeurs physiques calculées
- Fréquences de coupure.
- Constantes de propagation.
- Longueurs d'onde guidées.
- Impédances d'onde.
- Coefficients de réflexion et de transmission.
- Puissances réfléchie et transmise.
- Rapport d'ondes stationnaires (ROS).

### Visualisation des champs électromagnétiques
- Cartographie du champ électrique.
- Cartographie du champ magnétique.
- Visualisation du champ électrique dans un plan longitudinal.
- Visualisation du champ au niveau de la discontinuité.
- Animation temporelle du champ électrique.

### Graphiques et analyses
- Coefficient de réflexion en fonction de la fréquence.
- Coefficient de transmission en fonction de la fréquence.
- Influence du rapport des sections sur la transmission.
- Cartographie 2D de la puissance transmise.

### Indicateurs de performance
L'application permettra de distinguer trois niveaux de couplage :
- Bon couplage.
- Couplage moyen.
- Mauvais couplage.

## Hypothèses de travail

- Guides parfaitement conducteurs.
- Guides remplis d'air.
- Guides alignés sur le même axe de propagation.
- Discontinuité brusque de section.
- Étude limitée au mode fondamental.
- Fonctionnement dans le domaine monomode.

## Technologies utilisées

- **Langage de programmation :** Python / MATLAB.
- **Calcul scientifique :** NumPy, SciPy.
- **Visualisation graphique :** Matplotlib.
- **Interface interactive :** à préciser selon la technologie choisie.

## Installation et exécution

1. Cloner le dépôt :

```bash
git clone URL_DU_DEPOT
```

2. Accéder au dossier du projet :

```bash
cd nom-du-projet
```

3. Installer les dépendances :

```bash
pip install numpy scipy matplotlib
```

4. Lancer l'application :

```bash
python main.py
```

*Les commandes seront adaptées à la structure finale du projet.*

## Résultats attendus

L'application doit permettre de comprendre et d'évaluer le comportement électromagnétique au niveau de la jonction entre deux guides d'ondes de sections différentes.

Elle doit notamment permettre d'identifier l'influence de la fréquence et de la géométrie sur la réflexion, la transmission et la distribution des champs électromagnétiques.

## Auteur

**EL BADRI Adam**

Filière : GSR1 – S1  
Module : M115 – Propagation électromagnétique  
Année universitaire : 2026–2027

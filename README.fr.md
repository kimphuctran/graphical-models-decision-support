# Machine Learning and Probabilistic Graphical Models for Decision Support Systems

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Sous la direction de · Kim Phuc Tran  
CRC Press · 2022

[Fiche de l’ouvrage chez CRC Press](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) · [Lancer l’expérience](https://kimphuctran.github.io/graphical-models-decision-support/?lang=fr) · [Modèle Python](lab.py) · [Exercices](EXERCISES.md) · [BibTeX](book.bib)

## Que vaut une mesure fournie par un second capteur ?

Le capteur A a déclenché une alarme. Le capteur B copie parfois A. Sinon, sachant si un défaut est présent ou non, sa mesure est indépendante de celle de A. Déterminez le prix maximal à payer pour cette information supplémentaire.

[![Aperçu de l’expérience avec les réglages initiaux](preview.webp)](https://kimphuctran.github.io/graphical-models-decision-support/?lang=fr)

Une mesure indépendante vaut 2,134 unités par alarme initiale. La copie exacte de la première mesure a une valeur nulle.

Comparez la valeur de la seconde mesure à un tarif de 0,50 unité de coût. Quand sa valeur attendue passe-t-elle sous ce tarif ?

## Reproduire l’exemple

[Téléchargez l’atelier](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip), décompressez l’archive et ouvrez un terminal dans le dossier contenant `lab.py`. Utilisez Python 3.10 ou une version ultérieure. Le modèle repose uniquement sur la bibliothèque standard.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Pour travailler hors ligne, ouvrez `index.html`. Choisissez **Fixer la référence**, déplacez un curseur et comparez les nouvelles barres aux traits noirs. Le volet **Reproduire cette configuration en Python** indique la commande correspondant aux valeurs choisies. Le fichier CSV conserve les résultats sans arrondi.

Pour recalculer toutes les configurations et reconstruire `index.html`, lancez `python tools/build.py` à la racine du dépôt. Le script lit les [données bibliographiques](book.json) et exécute `lab.py` pour chaque configuration.

## Notice bibliographique

ISBN imprimé 978-1-032-03948-0 · ISBN numérique 978-1-003-18988-6 · [DOI 10.1201/9781003189886](https://doi.org/10.1201/9781003189886)

Les noms indiqués sont ceux des responsables de l’ouvrage. Cet exemple pédagogique indépendant utilise des données simulées. Il ne reproduit ni le texte du livre ni les résultats de ses chapitres.

[Tous les ateliers](https://kimphuctran.github.io/book-labs/?lang=fr) · [Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)

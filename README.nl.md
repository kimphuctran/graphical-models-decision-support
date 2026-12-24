# Machine Learning and Probabilistic Graphical Models for Decision Support Systems

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

Redacteur · Kim Phuc Tran  
CRC Press · 2022

[Boek bij CRC Press](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) · [Experiment starten](https://kimphuctran.github.io/graphical-models-decision-support/?lang=nl) · [Pythonmodel](lab.py) · [Oefeningen](EXERCISES.md) · [BibTeX](book.bib)

## Hoeveel is een meting van een tweede sensor waard?

Sensor A heeft alarm geslagen. Sensor B neemt soms de uitkomst van A over. Anders meet B onafhankelijk van A, gegeven de aan- of afwezigheid van een defect. Bepaal het hoogste bedrag dat de extra informatie waard is.

[![Voorbeeld van het experiment met de standaardinstellingen](preview.webp)](https://kimphuctran.github.io/graphical-models-decision-support/?lang=nl)

Een onafhankelijke meting is 2,134 eenheden per eerste alarm waard. Een exacte kopie van de eerste meting heeft geen extra waarde.

Vergelijk de waarde van de tweede meting met een prijs van 0,50 kosteneenheden. Wanneer zakt de verwachte waarde onder die prijs?

## Het voorbeeld reproduceren

[Download het practicum](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip), pak het archief uit en open een terminal in de map met `lab.py`. Gebruik Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` om offline te werken. Kies **Vergelijking vastzetten**, verplaats een schuifregelaar en vergelijk de nieuwe balken met de zwarte streepjes. Onder **Deze instellingen in Python reproduceren** vind je de opdracht voor de gekozen waarden. Het CSV-bestand bevat de onafgeronde resultaten.

Voer in de hoofdmap van de repository `python tools/build.py` uit om alle instellingen opnieuw door te rekenen en `index.html` opnieuw op te bouwen. Het script leest de [boekgegevens](book.json) en voert voor elke instelling `lab.py` uit.

## Boekgegevens

ISBN gedrukt boek 978-1-032-03948-0 · ISBN e-boek 978-1-003-18988-6 · [DOI 10.1201/9781003189886](https://doi.org/10.1201/9781003189886)

De naamsvermelding heeft betrekking op het boek. Dit zelfstandige lesvoorbeeld gebruikt gesimuleerde gegevens. Het bevat geen tekst of onderzoeksresultaten uit de hoofdstukken.

[Alle practica](https://kimphuctran.github.io/book-labs/?lang=nl) · [Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)

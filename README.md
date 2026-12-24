# Machine Learning and Probabilistic Graphical Models for Decision Support Systems

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Editor · Kim Phuc Tran  
CRC Press · 2022

[Book at CRC Press](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) · [Launch experiment](https://kimphuctran.github.io/graphical-models-decision-support/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## What is a second sensor reading worth?

Sensor A has raised an alarm. Sensor B sometimes copies A, and otherwise takes an independent reading given the defect state. Find the highest fee worth paying for the new information.

[![Bayesian evidence experiment at its default settings](preview.webp)](https://kimphuctran.github.io/graphical-models-decision-support/)

An independent reading is worth 2.134 units per first alarm. An exact duplicate is worth zero.

Compare the second reading with a fee of 0.50 cost units. When does its expected value fall below this fee?

## Reproduce the example

[Download this lab](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip), extract the archive and open a terminal in the folder containing `lab.py`. Use Python 3.10 or later. The model uses only the standard library.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` to use the experiment offline. Select **Pin comparison**, move a slider and compare the new bars with the black marks. **Reproduce this setting in Python** gives the command for the selected values. The CSV contains unrounded model outputs.

To recompute all available settings and rebuild `index.html`, run `python tools/build.py` from the repository root. The build reads the [book record](book.json) and runs `lab.py` for each setting.

## Book record

Print ISBN 978-1-032-03948-0 · eBook ISBN 978-1-003-18988-6 · [DOI 10.1201/9781003189886](https://doi.org/10.1201/9781003189886)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)

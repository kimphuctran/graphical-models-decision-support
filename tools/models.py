"""Evaluate the model over the control settings available in the browser."""
import csv
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def axis(key, label, values, default):
    return [key, label, values, default]


def metric(key, label, unit="", scale=1, decimals=2):
    return [key, label, unit, scale, decimals]


def pct(key, label):
    return metric(key, label, "%", 100, 2)


def spec():
    """Axes, displayed metrics, row label and context for this experiment."""
    axes = [
        axis('prior', 'Prior defect probability', [0.001, 0.002, 0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1], 0.02),
    ]
    metrics = [
        metric('break_even_fee', 'Maximum fee'),
        pct('post_b_alarm', 'Risk after B alarms'),
        metric('cost_with_b', 'Cost before fee'),
    ]
    return axes, metrics, 'copy', (
        'Labels show how often B copies A. Inspection costs 4 units and a missed defect '
        'costs 50. The maximum fee is the reduction in expected cost after A has raised an '
        'alarm.'
    )


def generate():
    axes, metrics, label, context = spec()
    table = {}
    indices = [range(len(a[2])) for a in axes]
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "results.csv"
        for point in product(*indices):
            options = []
            for (key, _, values, _), i in zip(axes, point):
                options.extend(["--" + key, str(values[i])])
            subprocess.run(
                [sys.executable, "lab.py", *options, "--csv", str(target)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            with target.open(encoding="utf-8", newline="") as stream:
                header, *rows = csv.reader(stream)
            if not rows or label not in header or any(m[0] not in header for m in metrics):
                raise ValueError(f"Unexpected data for {options}")
            table[",".join(map(str, point))] = rows
    return dict(
        axes=axes, metrics=metrics, label=label, context=context,
        header=header, table=table,
    )

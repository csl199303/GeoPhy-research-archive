"""Reproduce the aggregate comparisons in the GeoPhy archive (Python 3.10+)."""
import csv
import math
import statistics as stats
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
MODELS = ("GeoPhy", "Direct-TCN", "Geometry-Direct-TCN")
DIRECTIONS = ("lower", "equal", "higher")
# Two-sided 95% Student t interval on five paired run differences (df = 4).
T_975_DF4 = 2.7764451051977987


def read_rows(name, columns, expected_count):
    with (DATA / name).open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(columns):
            raise ValueError(f"Unexpected column names in {name}")
        rows = list(reader)
    if len(rows) != expected_count or any(None in row or None in row.values() for row in rows):
        raise ValueError(f"Unexpected or incomplete rows in {name}")
    return rows


def paired_interval(differences):
    """Paired calculation used for the five-run contrasts in Figure 9."""
    if len(differences) != 5:
        raise ValueError("This critical value requires exactly five pairs")
    mean = stats.mean(differences)
    half = stats.stdev(differences) * T_975_DF4 / math.sqrt(len(differences))
    return mean, mean - half, mean + half


def main():
    rows = read_rows("paired_scores.csv", ("run", *MODELS), 5)
    if {r["run"] for r in rows} != {"1", "2", "3", "4", "5"}:
        raise ValueError("Expected five unique paired run labels")
    values = {model: [float(row[model]) for row in rows] for model in MODELS}
    if any(not math.isfinite(v) or v < 0 for col in values.values() for v in col):
        raise ValueError("Scores must be finite and nonnegative")

    print("Five-run macro scores: mean and sample SD")
    for model, col in values.items():
        print(f"{model}: {stats.mean(col):.3g}, {stats.stdev(col):.3g}")

    print("\nPaired differences: GeoPhy minus comparator")
    base = values[MODELS[0]]
    for name in MODELS[1:]:
        other = values[name]
        diffs = [x - y for x, y in zip(base, other, strict=True)]
        mean, lo, hi = paired_interval(diffs)
        corr = stats.correlation(base, other)
        print(f"{name}: {mean:.3g}, 95% interval [{lo:.3g}, {hi:.3g}], r = {corr:.3g}")

    outcomes = read_rows("instance_directions.csv", MODELS[1:], 15)
    print("\nInstances with GeoPhy error lower / equal / higher")
    for name in MODELS[1:]:
        counts = Counter(row[name] for row in outcomes)
        if counts.keys() - set(DIRECTIONS):
            raise ValueError(f"Unrecognized comparison direction for {name}")
        print(name + ": " + " / ".join(str(counts[d]) for d in DIRECTIONS))


if __name__ == "__main__":
    main()

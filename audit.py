"""Reproduce the interview scoring audit with Python 3.9+."""
import csv
from itertools import combinations
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parent
LABELS = dict(A="Original", B="Reversed policy", C="Named disciplines", D="Pilot plan")
FIELDS = ["strategy", "income", "ref", "evidence", "total"]


def validate(rows):
    trials = {}
    for row in rows:
        key = row["trial"]
        if key in trials:
            raise ValueError(f"Duplicate trial {key}")
        scores = [int(row[field]) for field in FIELDS]
        if any(not 0 <= n <= 25 for n in scores[:-1]) or sum(scores[:-1]) != scores[-1]:
            raise ValueError(f"Invalid score for {key}")
        trials[key] = scores
    if set(trials) != {f"{g}-0{i}" for g in LABELS for i in range(1, 6)}:
        raise ValueError("Expected trials 01 to 05 for each of A to D")
    return trials


def load():
    with (ROOT / "trials.csv").open(encoding="utf8", newline="") as source:
        return validate(csv.DictReader(source))


def summarise(trials):
    for group in LABELS:
        subset = [v for k, v in trials.items() if k.startswith(group)]
        totals = [v[-1] for v in subset]
        gap = mean(abs(a - b) for a, b in combinations(totals, 2))
        yield [group, len(totals), min(totals), max(totals),
               round(stdev(totals), 3), round(gap, 2),
               *[round(mean(column), 2) for column in zip(*subset)]]


def chart(trials):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="362" viewBox="0 0 820 362">',
           '<title>Repeated scores for four interview answers</title>',
           '<rect width="820" height="362" rx="16" fill="#10243b"/>',
           '<g font-family="Arial, sans-serif" fill="#f3f8ff" font-size="15">']

    def label(x, y, value, size=15, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{value}</text>')

    label(26, 38, "How much did scores vary across five runs?", 24)
    label(26, 65, "Each dot represents one evaluation. Outlined dots mark the two matching records.")
    label(765, 100, "Mean", anchor="middle")
    for score in range(33, 44):
        x = 233 + 46 * (score - 33)
        label(x, 100, score, anchor="middle")
        colour = "#7b9eae" if score == 38 else "#29445d"
        svg.append(f'<path d="M{x} 111v196" stroke="{colour}"/>')
    for i, (group, name) in enumerate(LABELS.items()):
        y = 135 + 49 * i
        label(26, y + 5, f"{group}   {name}")
        values = {k: v[-1] for k, v in trials.items() if k.startswith(group)}
        label(765, y + 5, f"{mean(values.values()):.1f}", 17, "middle")
        for key, score in values.items():
            keys = sorted(k for k, v in values.items() if v == score)
            cy = y + 18 * keys.index(key) - 9 * (len(keys) - 1)
            cx = 233 + 46 * (score - 33)
            style = 'fill="#10243b" stroke="#ffcb78" stroke-width="3"' if key in ("C-05", "D-01") else 'fill="#52dfc5"'
            svg.append(f'<circle cx="{cx}" cy="{cy}" r="7" {style}><title>{key} scored {score}</title></circle>')
    label(26, 340, "Total score out of 100   /   Displayed range 33–43")
    return "\n".join(svg + ["</g></svg>", ""])


if __name__ == "__main__":
    data = load()
    with (ROOT / "summary.csv").open("w", newline="", encoding="utf8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["answer", "n", "min", "max", "sample_sd", "mean_absolute_gap",
                         *["mean_" + f for f in FIELDS]])
        writer.writerows(summarise(data))
    (ROOT / "scores.svg").write_text(chart(data), encoding="utf8")
    for omit in ("C-05", "D-01"):
        reduced = {k: v for k, v in data.items() if k != omit}
        row = next(r for r in summarise(reduced) if r[0] == omit[0])
        print(f"Without {omit}, mean for {row[0]} = {row[-1]:.2f}")

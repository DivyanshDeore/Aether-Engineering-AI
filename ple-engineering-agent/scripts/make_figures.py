"""Create score-vs-cost chart from measured results/dev_results.csv."""
from pathlib import Path
import csv
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
csv_path = ROOT / "results" / "dev_results.csv"
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))

points = []
for row in rows:
    try:
        score = float(row["mean_score"])
        cost = float(row["total_cost_usd"])
        if row.get("model"):
            points.append((row["model"], score, cost))
    except (KeyError, TypeError, ValueError):
        continue

if not points:
    raise SystemExit("No measured rows found. Add actual evaluation results to results/dev_results.csv.")

plt.figure(figsize=(8, 5))
for model, score, cost in points:
    plt.scatter(cost, score, label=model)
    plt.annotate(model, (cost, score), xytext=(5, 5), textcoords="offset points")
plt.xlabel("Total evaluation cost (USD)")
plt.ylabel("Mean score")
plt.title("PLE development score vs cost")
plt.legend()
plt.tight_layout()
out = ROOT / "figures" / "score_vs_cost.png"
plt.savefig(out, dpi=180)
print(f"Saved {out}")

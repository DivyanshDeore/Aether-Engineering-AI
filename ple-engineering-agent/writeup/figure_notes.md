# Figure notes

## Required figure 1: Architecture
Use `figures/architecture.svg` as a draft. Update it to represent the final code paths, actual model endpoint, tools, and artifact flow.

## Required figure 2: Score versus cost
Generate `figures/score_vs_cost.png` by filling `results/dev_results.csv` with measured values and running:

```bash
python scripts/make_figures.py
```

Do not submit the template as if it were measured data.

## Required figure 3: Failure breakdown
Create a bar chart from manually reviewed evaluation logs. Include category definitions and counts in the writeup. Do not use the zero-valued template as results.

# PLE Engineering Agent — Writeup Draft

> **Draft only.** Replace every bracketed instruction with truthful implementation details and measured results. Do not submit fabricated scores, costs, or evaluation claims.

## 1. Summary

We developed `ple-engineering-agent`, a harness intended to solve physical-engineering tasks using a model-driven reasoning and tool-use workflow. The current repository is a starter scaffold; the final evaluated system must be described here after model integration and official evaluation.

## 2. System and methodology

Describe the exact model identifier, API/provider, prompt, tool interface, maximum steps, retry policy, context handling, and any verification methods used in the final run.

Current scaffold components:
- `serve.py`: WebSocket service entry point.
- `taskbridge.py`: protocol normalization helpers.
- `harness.py`: task-handling loop placeholder.
- `prompts/system_prompt.md`: general engineering-agent instructions.

**Final implementation details:** [Add after implementation.]

## 3. Evaluation

Run the official evaluation on the required development set. Report:
- completed tasks and total tasks;
- official mean score and scoring definition;
- total and per-task cost;
- runtime and concurrency settings;
- exact model and commit SHA.

**Measured results:** [Insert actual official results and cite the run logs.]

## 4. Score versus cost

Include `figures/score_vs_cost.png`, generated from actual entries in `results/dev_results.csv`. Compare at least the models required or permitted by the competition rules.

**Interpretation:** [Discuss the observed trade-off; do not infer beyond the measured runs.]

## 5. Failure analysis

Review failed or low-scoring tasks manually. Group failures by evidence-based categories such as:
- incorrect task interpretation;
- mathematical or unit error;
- tool/API failure;
- incomplete deliverable;
- unsupported assumption;
- protocol or formatting failure.

Report counts and representative anonymized examples from actual logs.

## 6. Generalizability

Describe tests on other approved models or task subsets. State what changed and what remained constant. Avoid claiming generalization without a comparative run.

## 7. Limitations and future work

Discuss remaining limitations, including tool coverage, model reliability, evaluation sample size, and any untested features.

## 8. Reproducibility

- Repository: [GitHub URL]
- Commit: [40-character SHA]
- Official kit version/commit: [value]
- Run command: [exact command]
- Model: [exact model ID]
- Configuration: [link or file]

# DS5110 Homework 1: Coffee Cart Sales Analysis

## Repository Structure
- `data/raw/coffee_sales.csv`: Raw input dataset (untouched).
- `src/analysis.py`: Deterministic, end-to-end analysis script.
- `outputs/`: Generated chart (`revenue_by_product.png`) and metrics (`summary.txt`).
- `requirements.txt`: Pinned Python dependencies.

## How to Run (One Command)
From inside the `HW1/` directory, set up the environment and execute the pipeline in one command:

**Windows (Git Bash):**
```bash
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt && .venv/Scripts/python src/analysis.py
```
**macOS / Linux:**
```Bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python src/analysis.py
```

## Generative AI Attribution

An AI assistant (Gemini) was used during the completion of this assignment for the following purposes:
- **Code Review & Debugging:** Identifying reproducibility issues in the original `messy_analysis.ipynb` notebook, specifically hardcoded local file paths, out-of-order cell execution (`avg_daily` referenced before definition), and unseeded random sampling.
- **Refactoring & Structure:** Assisting with the conversion of the notebook into a linear, deterministic Python pipeline (`src/analysis.py`) using `pathlib` for relative paths and a fixed `random_state` seed.
- **Documentation & Troubleshooting:** Drafting the repository structure and single-command execution instructions in `README.md`, and resolving Git Bash terminal issues on Windows.

All code, dependencies, and outputs have been reviewed, executed, and verified locally.

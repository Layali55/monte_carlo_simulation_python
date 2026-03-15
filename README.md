# Monte Carlo Simulation (Python)

## Overview
A small, reproducible Monte Carlo simulation project generating a sample dataset and analyzing its distribution.

## Goal
- Generate a random sample CSV file using Monte Carlo
- Compute basic statistics: mean, std, 5th & 95th percentile
- Plot and save histogram for visualization

## Project Structure
- `src/` — source code files
    - `make_sample.py` — generate sample CSV
    - `main.py` — compute statistics & save figure
- `data/` — stores CSV files
- `figures/` — stores output plots
- `origin/` — original reference files or notes

## How to Run
1. Install dependencies:
```bash
pip install pandas matplotlib
```
2. Generate sample file:
```bash
python src/make_sample.py
```
3. Run the analysis:
```bash
python src/main.py
```

## Outputs
- **Figures**: `figures/distribution.png`
- **Data**: `data/sample.csv`

## Tools
- Python
- Pandas
- Matplotlib
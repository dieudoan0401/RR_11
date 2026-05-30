# Reproducible UV Project

This is a small reproducible Python project created with **uv** for environment and dependency management.

The project uses two packages:
- `pandas`
- `seaborn`

The script loads Seaborn's built-in `tips` dataset, prints basic information about the dataset, and shows a few summary statistics.

## Project files

- `main.py`: Python script that loads and summarizes a dataset
- `pyproject.toml`: project metadata and dependency definitions
- `uv.lock`: exact locked dependency versions for reproducibility
- `.gitignore`: excludes virtual environment and cache files from Git


## Setup instructions

1. Clone the repository

2. Sync the environment


This command creates the virtual environment and installs the exact dependency versions from `uv.lock`

### 3. Run the script

```bash
uv run main.py
```

`uv run` checks that the environment is in sync before execution.

## Reproducibility

This project is reproducible because the environment is defined in `pyproject.toml` and locked in `uv.lock`, which captures the resolved package versions for the project. [web:579][web:596]

Anyone who clones this repository can recreate the same environment by running:

```bash
uv sync
```

## Example output

The script prints:
- dataset shape
- column names
- summary statistics for numeric columns
- average total bill by day

## Author
Thi Ngoc Dieu Doan - 473694
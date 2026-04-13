# 🧮 Calculator CLI

A simple command-line calculator built with Python — created to practice GitHub Actions, testing, linting, and CI/CD workflows.

![CI](https://github.com/YOUR_USERNAME/calculator-cli/actions/workflows/ci.yml/badge.svg)

---

## 📁 Project Structure

```
calculator-cli/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI workflow
├── calculator/
│   ├── __init__.py
│   ├── operations.py       # Core math operations
│   └── cli.py              # CLI interface
├── tests/
│   ├── __init__.py
│   └── test_operations.py  # Unit tests
├── main.py                 # Entry point
├── requirements.txt
├── requirements-dev.txt    # Dev/test dependencies
├── setup.cfg               # flake8 + pytest config
├── pyproject.toml          # black config
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/calculator-cli.git
cd calculator-cli
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
.venv\Scripts\activate         # Windows
```

### 3. Install dev dependencies
```bash
pip install -r requirements-dev.txt
```

### 4. Run the CLI
```bash
python main.py
```

---

## ✅ Running Tests

```bash
pytest tests/ -v
```

With coverage report:
```bash
pytest tests/ --cov=calculator --cov-report=term-missing -v
```

---

## 🔍 Linting

Check for code style issues:
```bash
flake8 calculator/ tests/
```

Check formatting with black:
```bash
black --check calculator/ tests/
```

Auto-format with black:
```bash
black calculator/ tests/
```

---

## ⚙️ GitHub Actions CI Workflow

The workflow (`.github/workflows/ci.yml`) runs automatically on every **push** and **pull request** to `main`.

It has two jobs:

| Job | What it does |
|-----|-------------|
| **lint** | Runs `flake8` and `black --check` |
| **test** | Runs `pytest` with coverage on Python 3.10, 3.11, and 3.12 |

> The `test` job only runs if `lint` passes first.

---

## 🔢 Supported Operations

| # | Operation | Example |
|---|-----------|---------|
| 1 | Add | `5 + 3 = 8` |
| 2 | Subtract | `10 - 4 = 6` |
| 3 | Multiply | `3 × 4 = 12` |
| 4 | Divide | `10 ÷ 2 = 5` |
| 5 | Power | `2 ^ 3 = 8` |
| 6 | Modulus | `10 % 3 = 1` |

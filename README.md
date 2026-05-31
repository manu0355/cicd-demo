# cicd-demo

A simple Python project to learn CI/CD with GitHub Actions. It demonstrates linting, formatting, testing, and coverage enforcement on every push and pull request.

---

## Project structure

```
cicd-demo/
├── app/
│   ├── __init__.py
│   └── calculator.py       # Core calculator functions
├── tests/
│   ├── __init__.py
│   └── test_calculator.py  # pytest test suite
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI pipeline
├── pyproject.toml          # Tool configuration (ruff, pytest, coverage)
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Prerequisites

- Python 3.12+
- Git

---

## Local setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd cicd-demo
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the checks locally

### Lint — catch code errors

```bash
ruff check app/ tests/
```

### Format — check style consistency

```bash
ruff format --check app/ tests/
```

To auto-fix formatting issues:

```bash
ruff format app/ tests/
```

### Run tests with coverage

```bash
pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

Coverage must be **80% or above** for the check to pass.

### Run all checks in one go (same order as CI)

```bash
ruff check app/ tests/ && \
ruff format --check app/ tests/ && \
pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

---

## CI pipeline

The pipeline is defined in [.github/workflows/ci.yml](.github/workflows/ci.yml) and runs automatically on:

- Every push to any branch
- Every pull request targeting `main`

### Pipeline steps

| Step | Tool | What it does |
|------|------|-------------|
| Checkout code | `actions/checkout@v4` | Fetches the repository |
| Set up Python | `actions/setup-python@v5` | Installs Python 3.12 |
| Cache pip | `actions/cache@v4` | Caches dependencies keyed by `requirements.txt` hash |
| Install dependencies | `pip` | Installs packages from `requirements.txt` |
| Lint | `ruff check` | Detects syntax errors, unused imports, style issues |
| Format check | `ruff format --check` | Ensures consistent code formatting |
| Test + coverage | `pytest --cov` | Runs all tests and enforces ≥ 80% coverage |

If any step fails, the pipeline stops and the branch is marked as failing.

---

## Making a change and pushing

```bash
# 1. Create a feature branch
git checkout -b feature/my-change

# 2. Make your changes
# ...

# 3. Run checks locally before pushing
ruff check app/ tests/
ruff format app/ tests/
pytest --cov=app --cov-report=term-missing --cov-fail-under=80

# 4. Commit and push
git add .
git commit -m "feat: describe your change"
git push origin feature/my-change

# 5. Open a pull request on GitHub — CI runs automatically
```

---

## Adding a new function

1. Add the function to [app/calculator.py](app/calculator.py).
2. Write at least one test in [tests/test_calculator.py](tests/test_calculator.py).
3. Run `pytest --cov=app --cov-report=term-missing` to confirm coverage stays above 80%.
4. Run `ruff check app/ tests/` and `ruff format app/ tests/` to ensure the code is clean.
5. Commit and push — CI will validate everything automatically.

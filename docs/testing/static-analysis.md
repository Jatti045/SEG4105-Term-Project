# Static Code Analysis Report

Smart Inventory Fridge prototype · Run on 2026-12-01 on branch `feat/manager-dashboard` (commit `218dc86` plus the fixes in section 4).

## 1. Purpose and scope

Static analysis examines the source code without running it. It finds style problems, likely bugs, security weaknesses, overly complex code and vulnerable dependencies early, before they reach testing.

| Part | Files | Size |
| --- | --- | --- |
| Backend (FastAPI, Python 3.11) | 9 modules in `backend/`, the tests in `backend/tests/`, and `scripts/make_mock_images.py` | 1,340 source lines (backend modules) |
| Frontend (React 19, Vite) | 18 `.js`/`.jsx` files in `frontend/src/`, plus the Vite and ESLint configs | about 3,400 lines |
| Dependencies | `backend/requirements.txt`, `frontend/package-lock.json` | 4 direct Python, 2 direct npm runtime packages |

## 2. Tools

| Tool | Version | What it checks | Configuration |
| --- | --- | --- | --- |
| Ruff | 0.17.6 | Python linting: errors, likely bugs, style, imports, naming, complexity, security rules | [ruff.toml](../../ruff.toml): rule sets `E,W,F,I,B,UP,SIM,S,C90,N,PL,RUF`, 100-character lines, complexity limit 10 |
| Bandit | 1.9.4 | Python security weaknesses (mapped to CWE) | Defaults |
| mypy | 2.4.1 | Python type consistency | Defaults |
| Radon | 6.0.1 | Cyclomatic complexity and maintainability index | Defaults |
| pip-audit | 2.10.1 | Known vulnerabilities (CVEs) in Python dependencies | — |
| ESLint | 9.39.5 + react 7.37.5, react-hooks 7.1.1, jsx-a11y 6.10.2 | JavaScript/React bugs, React Hooks rules, accessibility | [frontend/eslint.config.mjs](../../frontend/eslint.config.mjs): recommended rule sets |
| npm audit | npm 11.6.0 | Known vulnerabilities in npm dependencies | — |

The Ruff and ESLint configurations are now part of the repository. Run them with `ruff check` (repository root) and `npm run lint` (`frontend/`).

## 3. Final results

| Tool | Result | Details |
| --- | --- | --- |
| Ruff | **Pass: 0 findings** | `All checks passed!` |
| Bandit | **Pass: 0 issues** | 9 reviewed false positives suppressed (section 5.2) |
| mypy | **Pass: 0 errors** | `Success: no issues found in 9 source files` |
| Radon | **Pass** | Average complexity A (3.1); no function worse than C; every module grade A |
| pip-audit | **Pass: 0 vulnerabilities** | |
| ESLint | **Pass: 0 problems** | |
| npm audit | **Pass: 0 vulnerabilities** | Includes the new ESLint dev dependencies |

## 4. First run and fixes

The first run found the problems below. Each was fixed and the tools were run again until all passed.

| Tool | First run | Final | What was done |
| --- | --- | --- | --- |
| Ruff | 72 findings | 0 | Wrapped long lines; sorted imports; used `datetime.UTC`; simplified a nested `if`; renamed `InvalidImage` to `InvalidImageError`; split complex functions; added `zip(strict=True)` and named constants in the image script. Ignored B008 project-wide (see 5.1). |
| Bandit | 9 Medium (B608) | 0 | Reviewed each by hand. All false positives (5.2). Suppressed one line at a time with the reason, so new SQL is still checked. |
| mypy | 90 errors | 0 | Added a `Db = Connection[DictRow]` type for connections (fixed 81), and a `fetch_one()` helper for queries that always return a row (fixed 9). |
| Radon | `receive_reading` D (25) | C (11) | Split into `lock_fridge_for_reading`, `apply_row`, `image_matches`, `add_items` and `take_out`. |
| ESLint | 14 errors | 0 | See 5.4. |

The image script refactor was checked by regenerating all ten sample images: they are byte-for-byte identical to the committed ones. All 108 backend tests pass after the changes (see the dynamic analysis report).

## 5. Findings in detail

### 5.1 Ruff

| Rule | First run | How it was resolved |
| --- | --- | --- |
| B008: function call in a default argument | 31 | **False positive, ignored in `ruff.toml`.** `db = Depends(get_db)` is how FastAPI declares dependencies. |
| E501: line too long | 11 | Wrapped (mostly long SQL strings). |
| S608: SQL built from a string | 9 | False positive, same lines as Bandit B608 (5.2). Suppressed per line. |
| PLR2004: magic number | 6 | Named constants for PNG format values in `scripts/make_mock_images.py`. |
| I001, UP017 | 7 | Auto-fixed: import order, `datetime.UTC`. |
| C901, PLR0912, PLR0915: too complex | 4 | `receive_reading` split up (5.3). `read_png` in the image script split into `unfilter` and `paeth`. |
| SIM102, RUF005, N818, B905 | 4 | Merged a nested `if`; used tuple unpacking; renamed the exception class; added `strict=True` to `zip`. |

### 5.2 Bandit B608 (possible SQL injection, CWE-89)

Bandit flags every SQL statement built with an f-string. All nine were reviewed:

| Location | What is interpolated | User-controlled? |
| --- | --- | --- |
| `checks.py` (stock mismatch check) | `ROW_READINGS`, `IS_MISMATCH` module constants | No |
| `inventory.py` (list products, fetch product) | `PRODUCT_COLUMNS` constant | No |
| `manager.py` (alerts, floor ×2) | `IN_STOCK_COUNTS`, `ROW_READINGS`, `FRIDGE_COLUMNS` constants | No |
| `manager.py` (update fridge, create fridge) | `FRIDGE_COLUMNS` constant | No |
| `readings.py` (`fridge_rows`) | The literal `"FOR UPDATE OF r"` or `""` | No |

**All are false positives.** Every user-supplied value goes through psycopg's `%s` parameters. The two places that build column lists from request data (`manager.update_fridge`, `inventory.update_product`) use `psycopg.sql.Identifier`, which quotes identifiers safely, and the names come from Pydantic model fields. Each line now carries `# Only constants are interpolated.  # noqa: S608  # nosec B608`. Bandit reports `9 potential issues skipped` and 0 issues. The OWASP ZAP SQL-injection scan also found nothing (see the dynamic analysis report).

Bandit prints "nosec encountered, but no failed test" warnings for these lines. This is a known Bandit quirk with multi-line f-strings and does not affect the result.

### 5.3 Complexity and maintainability (Radon)

| Function | First run | Final |
| --- | --- | --- |
| `readings.receive_reading` | **D (25)** | C (11) |
| `manager.floor` | C (14) | C (14) |
| `manager.history` | C (12) | C (12) |
| `readings.set_configuration` | C (12) | C (12) |
| `manager.stock` | C (11) | C (11) |

The four remaining C-grade functions build nested report data for the dashboard. They read top to bottom and are fully covered by tests, so they were left as they are. Average complexity across 80 functions is **A (3.1)**, and every module has maintainability grade **A**.

### 5.4 Frontend (ESLint)

| Rule | Location | Fix |
| --- | --- | --- |
| `jsx-a11y/no-noninteractive-tabindex` | `FloorPage.jsx`, fridge row | The row was made focusable so keyboard users could see its alert popup. The alert count is now a `<button>` that shows the popup when focused, and the row no longer needs `tabIndex`. |
| `react-hooks/set-state-in-effect` | `FloorPage.jsx`, fridge editor | Removed the effect. The editor is keyed on the fridge and its name, so React starts it fresh when either changes. |
| `react-hooks/set-state-in-effect` | `FloorPage.jsx`, map view | Pending positions are now pruned while rendering when new data arrives, the pattern React recommends, instead of in an effect that renders twice. |
| `react/no-unescaped-entities` (6) | Alerts, Floor, Inventory, Simulator pages | Straight apostrophes replaced with typographic ones (’). |
| `jsx-a11y/img-redundant-alt` | `Simulator.jsx` | Alt text reworded to “Last capture sent for …”. |
| `jsx-a11y/click-events-have-key-events`, `no-noninteractive-element-interactions` | `ui.jsx`, modal dialog | **Reviewed and suppressed with a reason.** The backdrop click is a mouse shortcut. Keyboard users already close the dialog with Esc (built into `<dialog>`) or the × button. |
| `jsx-a11y/no-autofocus` (2) | Inventory and Rules forms | **Reviewed and suppressed with a reason.** Inside a modal `<dialog>`, `autofocus` picks the first field instead of the × button, as the HTML specification recommends. |

### 5.5 Dependencies

`pip-audit` found **no known vulnerabilities** in `fastapi 0.165.0`, `uvicorn 0.54.0`, `psycopg 3.3.9`, `python-multipart 0.0.34` or their sub-dependencies. `npm audit` found **0 vulnerabilities**, including the ESLint packages added as dev dependencies.

## 6. How to reproduce

```sh
# Backend (from the repository root)
pip install -r backend/requirements-dev.txt
ruff check backend scripts
bandit -r backend scripts -x backend/.venv,backend/tests
cd backend && mypy *.py --ignore-missing-imports && cd ..
radon cc backend/*.py -s -a && radon mi backend/*.py -s
pip-audit -r backend/requirements.txt

# Frontend
cd frontend && npm ci && npm run lint && npm audit
```

## 7. Raw reports (final run)

| File | Content |
| --- | --- |
| [reports/ruff.txt](reports/ruff.txt) | Ruff output |
| [reports/bandit.html](reports/bandit.html), [reports/bandit.txt](reports/bandit.txt) | Bandit reports |
| [reports/mypy.txt](reports/mypy.txt) | mypy output |
| [reports/radon-complexity.txt](reports/radon-complexity.txt), [reports/radon-maintainability.txt](reports/radon-maintainability.txt) | Radon output |
| [reports/pip-audit.txt](reports/pip-audit.txt), [reports/npm-audit.txt](reports/npm-audit.txt) | Dependency audits |
| [reports/eslint.html](reports/eslint.html) | ESLint HTML report |

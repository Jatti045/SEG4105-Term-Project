# Dynamic Code Analysis Report

Smart Inventory Fridge prototype · Run on 2026-12-01 on branch `feat/manager-dashboard` (commit `218dc86` plus the fixes in section 3).

## 1. Purpose and scope

Dynamic analysis runs the software and observes how it behaves. Three kinds of dynamic analysis were done on the backend API, the part that holds the system's logic and data:

| Analysis | Question it answers | Tool |
| --- | --- | --- |
| Functional testing with code coverage | Does each endpoint behave correctly, and how much of the code did the tests run? | pytest 9.2.0, pytest-cov 7.1.0 (coverage 7.18.0) |
| Security scanning (DAST) | Can the running API be attacked through its inputs? | OWASP ZAP 2.17.1 API scan |
| Load testing | Does the API stay fast and error-free with many users at once? | Locust 2.47.0 |

**Environment.** Windows 11, Python 3.11.9, PostgreSQL 17 in Docker. Tests and scans used a separate throwaway database (port 5441) built from the same `db/init` scripts as Docker Compose, so the development database was not touched. The backend ran under uvicorn on port 8001.

## 2. Final results

| Analysis | Result |
| --- | --- |
| Functional tests | **108 of 108 passed** (0 failed, 0 skipped) in 80 s |
| Code coverage | **98.9 % of statements, 98.2 % of statements + branches** (662 statements, 168 branches) |
| ZAP security scan | **120 of 120 checks passed. 0 warnings, 0 failures**; no low, medium or high risks |
| Load test | **0 errors in 2,282 requests** at 38 requests/s; median 18 ms, 95th percentile 36 ms, max 91 ms |

## 3. First run and fixes

| Item | First run | Fix | Final |
| --- | --- | --- | --- |
| ZAP: `X-Content-Type-Options` header missing (Low) | 5 URLs | A FastAPI middleware (`main.py`) adds `X-Content-Type-Options: nosniff` to every API response; `nginx.conf` adds it to the dashboard's static files. | Pass |
| ZAP: `Cross-Origin-Resource-Policy` header missing (Low) | 5 URLs | Same middleware and nginx change, with `Cross-Origin-Resource-Policy: same-origin`. | Pass |
| Coverage: unused `recognition.recognize()` | Never called | Removed. | — |
| Tests | 105 | Added 3 tests that check the security headers on normal, manager and 404 responses. | 108 passed |

The static-analysis fixes (splitting `receive_reading`, typing changes, the renamed exception class, frontend changes) were all made before the final run. The 108 tests confirm they did not change behaviour.

## 4. Functional testing and coverage

### 4.1 Test suite

The suite is in [backend/tests/](../../backend/tests/). Each test starts from a freshly seeded database and calls the API through FastAPI's `TestClient`, so requests go through routing, validation, the database and back.

| Test file | Tests | What it covers |
| --- | --- | --- |
| `test_units.py` | 23 | Pure logic: expiry status, item count from weight (incl. scale noise and opened items), report period bounds (incl. leap years), grouping, mock image recognition |
| `test_manager_api.py` | 32 | Health and current user; security headers; no-manager case (401); stock summary; history for day/week/month/year, past and future dates; alert checks (incl. no duplicates on re-run); clearing alerts; throwing items out (incl. 404/409/422); alert rules CRUD and validation; floor plan; creating, moving and renaming fridges, incl. off-plan and blank names |
| `test_fridge_api.py` | 32 | Fridge configuration (switching, unassigning, invalid rows/products, removed products); readings as multipart uploads: used items, expired items logged as system-detected waste, new items, wrong product in image, unassigned rows taking the recognized product, unrecognized images, out-of-order readings (409), naive timestamps, malformed JSON, negative weights, missing or non-PNG images, oversized images; recognition endpoint; sample images incl. path-traversal attempts |
| `test_inventory_api.py` | 21 | Product catalog: create (incl. new category, alert rule), duplicate recognition label (409), invalid weights, categories, labels, icons; update; remove (refused with stock, archived with history, deleted without); restore |

Business rules from the data dictionary are checked directly. For example, every history row must satisfy `used = opening + added − closing − thrown out`.

### 4.2 Coverage by module

| Module | Statements | Missed | Branches | Partial | Coverage |
| --- | --- | --- | --- | --- | --- |
| `auth.py` | 11 | 1 | 4 | 1 | 87 % |
| `catalog.py` | 6 | 0 | 0 | 0 | 100 % |
| `checks.py` | 13 | 0 | 0 | 0 | 100 % |
| `db.py` | 15 | 1 | 2 | 1 | 88 % |
| `inventory.py` | 122 | 1 | 32 | 1 | 99 % |
| `main.py` | 25 | 0 | 0 | 0 | 100 % |
| `manager.py` | 231 | 2 | 64 | 2 | 99 % |
| `readings.py` | 192 | 2 | 58 | 3 | 98 % |
| `recognition.py` | 47 | 0 | 8 | 0 | 100 % |
| **Total** | **662** | **7** | **168** | **8** | **98.2 %** |

### 4.3 Code the tests do not reach

| Location | Why it isn't covered |
| --- | --- |
| `auth.py` (403 "Managers only") | `current_user` always returns a manager, since there is no login yet. Unreachable until login is added. |
| `db.py` (`fetch_one` error) | Only used for queries that always return a row (`INSERT ... RETURNING`, aggregates). A safety check for mypy. |
| `readings.py` (`apply_row`: unassigned row that still lists items) | Unassigning a row removes its items, so this can't happen through the API. Defensive code. |
| `manager.py`, `inventory.py`, `readings.py` (other partial branches) | Edge branches: history before tracking began, validator paths already handled by Pydantic, empty removal lists. Low risk. |

### 4.4 Defects found

No application defects were found. The first run had 5 failures, all caused by wrong assumptions in the new tests, not by the application:

- **Seed IDs aren't in listed order.** `02_seed.sql` inserts products and rows through a `JOIN`, so PostgreSQL may assign IDs in any order (e.g. "Milk 2L" isn't product 1). The tests now look rows and products up by name. Anyone writing scripts or demos against the seed data should do the same.
- **Older history in the seed.** The salmon row already has waste records from the generated year of history, so the test checks the newest record.

## 5. Security scan (OWASP ZAP)

### 5.1 Method

ZAP's API scan imported the backend's OpenAPI definition (`/openapi.json`), called every endpoint, then ran an **active scan**: it sent attack payloads to every parameter and checked the responses. 120 rule checks ran, including SQL injection (several database-specific variants), cross-site scripting, path traversal, remote file inclusion, command injection, server-side template injection, XXE, buffer overflow, format string, and information disclosure.

### 5.2 Results

| Risk | Alert | First run | Final |
| --- | --- | --- | --- |
| Low | X-Content-Type-Options header missing | 5 URLs | **Fixed** |
| Low | Cross-Origin-Resource-Policy header missing | 5 URLs | **Fixed** |
| Info | Client error response returned | 75 | 75. Expected: ZAP's malformed inputs were rejected with 4xx validation errors. |
| Info | Storable / non-storable content | 5 each | 5 each. Informational caching notes. |

**No SQL injection, XSS, path traversal or command injection was found.** The backend log showed **no server errors (5xx) or crashes** during either scan, so all malformed and malicious input was handled with a proper 4xx response. This confirms the static analysis conclusion that Bandit's nine SQL-injection warnings are false positives.

## 6. Load test (Locust)

### 6.1 Method

50 simulated managers (started at 10 per second) used the dashboard for 60 seconds, each waiting 0.5 to 2 s between requests. Requests were weighted toward the pages a manager opens most: stock, floor plan, alerts, weekly and yearly history, the catalog, and fridge configuration ([tools/locustfile.py](tools/locustfile.py)). The database held the full seed data, including a year of history (thousands of stock items).

### 6.2 Results (final run)

| Endpoint | Requests | Median | 95th % | 99th % | Max |
| --- | --- | --- | --- | --- | --- |
| `GET /api/manager/stock` | 580 | 18 ms | 34 ms | 56 ms | 83 ms |
| `GET /api/manager/alerts` | 436 | 17 ms | 31 ms | 46 ms | 91 ms |
| `GET /api/manager/floor` | 430 | 19 ms | 37 ms | 72 ms | 82 ms |
| `GET /api/products` | 292 | 14 ms | 27 ms | 45 ms | 49 ms |
| `GET /api/manager/history?period=week` | 265 | 20 ms | 45 ms | 68 ms | 70 ms |
| `GET /api/manager/history?period=year` | 162 | 25 ms | 42 ms | 81 ms | 89 ms |
| `GET /api/fridges/{id}/configuration` | 117 | 14 ms | 37 ms | 46 ms | 52 ms |
| **All** | **2,282** | **18 ms** | **36 ms** | **60 ms** | **91 ms** |

**0 failed requests; 38 requests per second sustained.** Every endpoint stayed under 100 ms, well within what a dashboard needs. Results match the first run (median 20 ms, 95th percentile 37 ms), so the security-header middleware and refactoring added no measurable cost.

Note: an early run that addressed the server as `localhost` showed about 2 % of requests taking 2.1 s. Those were exactly one per simulated user. Windows tried IPv6 (`::1`) first, which the server wasn't listening on. Running against `127.0.0.1` removed them. This was a test-machine artifact, not an API problem.

## 7. Limitations and further work

These are outside what the tools can check, or need new features:

- **No authentication.** The prototype has no login (by design, see `auth.py`), so authorization can't be tested. Every endpoint, including the manager endpoints, is open to anyone who can reach the server. Authentication for managers and fridges is the main security gap before any real deployment.
- **Frontend not tested dynamically.** There are no React component or end-to-end browser tests. Playwright tests for the main dashboard flows would close this gap.
- **Mock recognition.** Recognition matches sample images by hash, so recognition accuracy isn't measured.
- **ZAP scanned the API directly**, not through the nginx frontend container. The headers added to `nginx.conf` were not scanned.
- **The load test was read-only** and ran on one machine. Concurrent fridge readings were not load-tested.
- **Not run automatically.** Running the tests and linters on every push (e.g. GitHub Actions with a Postgres service) would keep these results from regressing.

## 8. How to reproduce

```sh
# 1. A throwaway database for the tests (the tests wipe it and load the schema and seed)
docker run -d --name sf-test-db -p 5441:5432 -e POSTGRES_DB=smart_fridge \
  -e POSTGRES_USER=smart_fridge -e POSTGRES_PASSWORD=smart_fridge postgres:17

# 2. Tests with coverage (from backend/)
pip install -r requirements-dev.txt
python -m pytest tests --cov=. --cov-branch --cov-report=html --junitxml=junit.xml

# 3. Start the API against the test database (reseeded by the last test)
DATABASE_URL=postgresql://smart_fridge:smart_fridge@localhost:5441/smart_fridge \
  uvicorn main:app --host 0.0.0.0 --port 8001

# 4. ZAP API scan (in another terminal)
docker run --rm -v "$PWD:/zap/wrk" zaproxy/zap-stable zap-api-scan.py \
  -t http://host.docker.internal:8001/openapi.json -f openapi -r zap-report.html

# 5. Load test
locust -f docs/testing/tools/locustfile.py -H http://127.0.0.1:8001 \
  --headless -u 50 -r 10 -t 60s --html locust-report.html
```

## 9. Raw reports (final run)

| File | Content |
| --- | --- |
| [reports/junit.xml](reports/junit.xml) | Every test and its result |
| [reports/coverage/index.html](reports/coverage/index.html) | Line-by-line coverage (open in a browser) |
| [reports/zap-report.html](reports/zap-report.html), [reports/zap-report.md](reports/zap-report.md) | ZAP scan report |
| [reports/locust-report.html](reports/locust-report.html) | Load test report with charts |

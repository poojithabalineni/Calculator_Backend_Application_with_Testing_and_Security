# Calculator Backend Application

A beginner-friendly, standalone FastAPI calculator backend for Python 3.12. It demonstrates REST API development, unit and API testing, static type checking, security and dependency scanning, code-quality checks, and Docker deployment.

## 1. Project overview

The application exposes six arithmetic operations through HTTP endpoints. Business logic is isolated in `app/calculator.py`; FastAPI routing is in `app/main.py`; Pydantic models are in `app/schemas.py`; tests live in `tests/`; and one intentionally insecure file is isolated in `security_demo/`.

## 2. Objectives

- Practice a clear Python backend structure.
- Separate calculator logic, API routing, validation, and tests.
- Use pinned dependencies reproducibly.
- Learn pytest, Mypy, Bandit, pip-audit, Pylint, and Docker.
- Demonstrate both clean and intentionally insecure security scans.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| FastAPI | REST API framework |
| Pydantic | Request/response validation |
| Uvicorn | ASGI web server |
| pytest | Unit and API testing |
| pytest-cov | Coverage reports |
| Mypy | Static type checking |
| Bandit | Python source security scanning |
| pip-audit | Dependency vulnerability scanning |
| Pylint | Code quality and convention analysis |
| Docker | Reproducible container deployment |

## 4. Directory structure

```text
Calculator_Backend/
├── app/
│   ├── __init__.py       # Marks app as a Python package
│   ├── main.py           # FastAPI app and endpoints
│   ├── calculator.py     # Independent arithmetic business logic
│   └── schemas.py        # Pydantic request and response models
├── tests/
│   ├── __init__.py       # Marks tests as a Python package
│   ├── test_calculator.py# Pure calculator unit tests
│   └── test_api.py       # FastAPI TestClient integration tests
├── security_demo/
│   └── insecure_example.py # Intentionally insecure Bandit demonstration
├── requirements.txt      # Pinned runtime dependencies
├── requirements-dev.txt  # Runtime plus pinned development dependencies
├── pyproject.toml        # pytest, Mypy, and Pylint configuration
├── .gitignore            # Generated/local files excluded from source control
├── Dockerfile            # Secure Python 3.12 container image
└── README.md             # Setup, usage, and validation documentation
```

## 5. Features

- Addition, subtraction, multiplication, division, modulus, and power.
- Root and health endpoints.
- Pydantic input validation.
- Division/modulus-by-zero handling with HTTP 400.
- Invalid input responses with HTTP 422.
- Interactive API documentation at `/docs`.

## 6. API endpoints

| Method | Path | Success |
|---|---|---|
| GET | `/` | API metadata |
| GET | `/health` | `{"status":"ok"}` |
| POST | `/calculate/add` | Addition |
| POST | `/calculate/subtract` | Subtraction |
| POST | `/calculate/multiply` | Multiplication |
| POST | `/calculate/divide` | Division |
| POST | `/calculate/modulus` | Modulus |
| POST | `/calculate/power` | Power |

Example request:

```json
{"a": 10, "b": 20}
```

The request and response continue to use `a` and `b` for API compatibility;
the Python models expose those values as `first_number` and `second_number`.
Inputs must be JSON integers or floating-point numbers (booleans and numeric
strings are rejected).

Example response:

```json
{
  "operation": "addition",
  "a": 10,
  "b": 20,
  "result": 30
}
```

```bash
curl -X POST "http://127.0.0.1:8000/calculate/add" \
  -H "Content-Type: application/json" \
  -d '{"a":10,"b":20}'
```

## 7. Local setup

Python 3.12 is required. Install it on macOS with:

```bash
brew install python@3.12
python3.12 --version
```

On other platforms, install the official Python 3.12 distribution or use a Python version manager.

Create and activate a virtual environment:

```bash
cd Calculator_Backend
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip==26.3.1
python -m pip install -r requirements-dev.txt
```

`python -m pip` runs pip for the active interpreter. Pinning versions makes installs reproducible. Deactivate the environment with `deactivate`.

## 8. Run locally

```bash
cd Calculator_Backend
source .venv/bin/activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- `app.main:app` means module `app.main`, object `app`.
- `--reload` restarts after source changes.
- `--host 127.0.0.1` accepts local connections.
- `--port 8000` selects port 8000.

Open `http://127.0.0.1:8000/docs` for Swagger UI or `http://127.0.0.1:8000/redoc` for ReDoc.

## 9. Testing and coverage

```bash
pytest tests/test_calculator.py
pytest tests/test_api.py
pytest
pytest --cov=app --cov-report=term-missing
```

pytest discovers files named `test_*.py` or `*_test.py`. Passing tests end with `passed`; failures show the assertion and traceback. Coverage measures executed source statements.

## 10. Mypy

```bash
mypy app tests
```

Mypy reads source and annotations without executing it. Strict configuration catches mismatched types such as `add(10, "20")`. A mismatch is corrected by passing a number or widening the function contract. The final configured run checks all application and test source files.

## 11. Bandit

Production scan:

```bash
bandit -q -r app
```

Intentionally insecure demonstration scan:

```bash
bandit -q security_demo/insecure_example.py
```

Bandit identifies B105 for the fake hardcoded password and exits with a finding. The production `app/` scan contains no finding. Severity indicates impact (Low/Medium/High); confidence indicates scan certainty.

Hardcoded credentials should never be committed. Production configuration should come from environment variables or a secret manager. Dummy demonstration credentials must never be reused.

Example:

```bash
export DEMO_PASSWORD="$(printf '%s' 'not-a-real-password')"
python -c 'import os; print(bool(os.getenv("DEMO_PASSWORD")))'
```

## 12. pip-audit

```bash
pip-audit -r requirements.txt
pip-audit
```

The first command audits the runtime requirements file. The second audits the currently installed environment, including development tools. `pip-audit` compares package versions against known vulnerability data. Remediation means upgrading to a compatible patched release and rerunning tests and scans. Pass means no vulnerability was reported at scan time; it does not guarantee future or unknown vulnerability-free status.

Dependency upgrade note: FastAPI 0.109.1 and Starlette 0.35.1 were initially pinned, but pip-audit found Starlette advisories. Because Starlette 0.35.1 is constrained by FastAPI 0.109.1 and no compatible patched release is in that dependency pair, the project was upgraded to the compatible pinned pair FastAPI 0.168.5 / Starlette 1.11.2 and retested. This was a deliberate remediation rather than a random upgrade.

## 13. Pylint

```bash
pylint app/
```

Pylint uses conventions, refactoring suggestions, warnings, and errors. Convention findings affect style; refactor findings suggest simpler or safer structure; warnings indicate possible bugs; errors indicate likely code defects. The project config sets the Python version, line length, and suppresses only `too-few-public-methods`, a Pydantic/schema-appropriate convention.

## 14. Docker

Build:

```bash
docker build -t calculator-backend:1.0.0 .
```

Run:

```bash
docker run --rm -p 8000:8000 --name calculator-backend calculator-backend:1.0.0
```

- `FROM` uses Python 3.12 slim.
- `ENV` disables bytecode files and enables immediate stdout/stderr.
- `WORKDIR` sets `/app`.
- `COPY` and `RUN pip install` install runtime dependencies.
- `COPY app` adds application source.
- `RUN useradd` creates UID 10001.
- `USER` prevents the process from running as root.
- `EXPOSE` documents port 8000.
- `CMD` starts Uvicorn.

Verify:

```bash
curl http://127.0.0.1:8000/health
curl -X POST "http://127.0.0.1:8000/calculate/power" \
  -H "Content-Type: application/json" \
  -d '{"a":2,"b":10}'
```

## 15. Security best practices

- Never commit real credentials, API keys, or tokens.
- Use environment variables or a secret manager.
- Keep dependencies pinned and audit them regularly.
- Do not expose development debug/reload settings publicly.
- Run containers as a non-root user.
- Restrict container/network permissions.
- Use HTTPS and authentication in deployed environments.
- Treat pip-audit, Bandit, Pylint, and test results as point-in-time evidence.

## 16. Troubleshooting

- `python3.12: command not found`: install Python 3.12 or add it to `PATH`.
- `ModuleNotFoundError`: activate `.venv` and run `pip install -r requirements-dev.txt`.
- Port 8000 is busy: stop the process or run Uvicorn/Docker on another host port.
- Docker daemon unavailable: start Docker Desktop and rerun `docker build`.
- Mypy mismatch: pass the same numeric type declared in annotations.
- Test fails: inspect the assertion and traceback before changing code.

## 17. Final validation

| Tool | Purpose | Actual result | Status |
|---|---|---|---|
| Pytest | Unit/API tests | 37 tests passed | Pass |
| pytest-cov | Coverage | 66/66 statements covered, 100% | Pass |
| Mypy | Static typing | 7 source files, no issues | Pass |
| Bandit app | Production security scan | 0 findings | Pass |
| Bandit demo | Hardcoded credential demonstration | 1 low-severity B105 finding | Expected demo finding |
| pip-audit requirements | Runtime dependency audit | No known vulnerabilities | Pass |
| pip-audit environment | Full environment audit | Rechecked after patched pins | Pass |
| Pylint | Code quality | 10.00/10 | Pass |
| Docker | Container build and run | Image builds successfully | Pass |

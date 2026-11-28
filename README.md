# QA Banking – Educational Banking Platform with Automated API Tests

This repository contains a **full-featured banking system** built on a microservice architecture (REST + gRPC), along with a comprehensive **suite of automated API tests** written in Python using `pytest`, `Allure`, `Pydantic`, `Faker`, `HTTPX`, and `gRPC`.

The project is designed for learning and practicing API automation.

---

## Repository Structure

- `services/` – Microservices (accounts, cards, documents, gateway, mock, operations, payments, users).
- `protos/` – gRPC contracts (`.proto` files) and generated Python code.
- `libs/` – Shared libraries for database, Kafka, Redis, S3, gRPC/HTTP clients, request context, and utilities.
- `migrations/` – SQL migrations for PostgreSQL.
- `monitoring/` – Prometheus configuration.
- `scripts/` – Helper scripts (migrations, protobuf generation, etc.).
- `tests/` – **Automated test suite** (see details below).
- `docker-compose.yaml` – Orchestrates the entire infrastructure.
- `docker-compose.ci.yaml` – Lightweight gateway + mock stack for isolation tests.
- `config.py` – Global application configuration.
- `pytest.ini` – Pytest settings and markers.
- `requirements.txt` – Application dependencies.
- `requirements-test.txt` – Application + test dependencies.

### `tests/` Folder Breakdown

- `assertions/` – Custom assertions for gRPC and HTTP responses.
- `clients/` – API clients (gRPC gateway clients, HTTP gateway clients).
- `context/` – Scenario selection and `x-test-scenario` propagation for tests.
- `fixtures/` – Pytest fixtures for data preparation and client lifecycle.
- `schema/` – Pydantic models for request/response validation.
- `suites/` – Test cases:
  - `suites/unit/` – tests that do not need running services;
  - `suites/isolation/` – scenario-isolated gateway + mock tests;
  - `suites/integration/` – tests against the full stack.
- `tools/` – Utilities (Allure helpers, configuration, data factories, logging, waits).
- `types/` – Common type definitions (enums).
- `conftest.py` – Global fixtures.

See [docs/testing.md](docs/testing.md) for the test architecture and scenario guide.

---

## Running the Banking System

The tests require the system to be up and running. All services are containerised with Docker Compose.

### Prerequisites

- Docker & Docker Compose
- Python 3.12+ (for running tests locally)
- Allure CLI (optional, for viewing reports)

### Clone & Start

```bash
git clone https://github.com/V1aj3ro/qa-banking.git
cd qa-banking
```

Start the full stack (all services, PostgreSQL, Kafka, MinIO):

```bash
make compose-up
# or manually:
docker build -f Dockerfile.base -t base-service .
docker compose up --build
```

Start only the gateway and mock services (used by isolation tests):

```bash
make compose-ci-up
# or manually:
docker build -f Dockerfile.base -t base-service .
docker compose -f docker-compose.ci.yaml up --build
```

Once started, services are available locally. Exact ports are defined in the compose files.

---

## Running Automated Tests

Tests run separately but rely on the running system. Unit tests are the only
exception: they need no services at all.

### Install Dependencies

Recommend using a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
pip install -r requirements-test.txt
```

### Test Layers

```bash
make lint           # ruff check .
make unit           # tests that do not require services
make isolation      # gateway + mock scenario tests
make integration    # full-stack regression tests
```

Or run pytest directly:

```bash
pytest -m unit
pytest -m isolation
pytest -m "regression and not isolation"
```

### Run a Layer

Run one layer at a time: isolation tests use the gateway + mock stack, while
integration tests use the full stack, and both expose the same gateway ports.

```bash
pytest -m unit
pytest -m isolation
pytest -m "regression and not isolation"
```

### Run with Allure Results

```bash
pytest --alluredir=./allure-results
```

### Selective Execution

Use markers (defined in `pytest.ini`), for example:

```bash
pytest -m "regression"      # Regression tests
pytest -m "positive"        # Positive tests
pytest -m "negative"        # Negative tests
pytest -m "isolation"       # Scenario-isolated tests
```

You can also run tests for a specific service or protocol:

```bash
pytest tests/suites/integration/http/gateway/accounts/
pytest tests/suites/integration/grpc/gateway/cards/
```

---

## Scenario Isolation

Isolation tests send an `x-test-scenario` header (HTTP) or metadata key (gRPC).
The gateway stores it in a request context and forwards it to downstream calls.
The mock service prefers `<scenario>.json` over `default.json` and falls back to
the default file when a scenario-specific mock does not exist.

This makes it possible to test several data sets without changing the default
mock data or resetting the database. See [docs/testing.md](docs/testing.md) for
details and instructions on adding a new scenario.

---

## 📊 Allure Reporting

After running tests with the `--alluredir` flag, generate and serve the report:

```bash
allure serve allure-results
```

This opens an interactive HTML report in your default browser.

---

## Coverage report

After running tests generate report to `tests/reports/coverage.html`:

```bash
swagger-coverage-tool save-report
```

## Reports example

### Coverage report

![Coverage report](/tests/reports/coverage-report.png)

![Coverage report](/tests/reports/coverage-report-2.png)

### Allure report overview

![Allure report overview](/tests/reports/allure-report-overview.png)

### Allure report behaviors

![Allure report behaviors](/tests/reports/allure-report-behaviors.png)

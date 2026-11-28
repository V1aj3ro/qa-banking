# Testing Guide

The test suite is split into three layers. Each layer has its own marker and
its own runtime requirements, so a failing unit test is never confused with a
missing Docker service.

| Layer | Marker | Requires | Purpose |
| --- | --- | --- | --- |
| Unit | `unit` | Python only | Context propagation, mock loader, wait helpers |
| Isolation | `isolation` | `docker-compose.ci.yaml` | Gateway + mock, deterministic scenario data |
| Integration | `regression` | `docker-compose.yaml` | Full stack: PostgreSQL, Kafka, MinIO, all services |

## Commands

```bash
make install        # pip install -r requirements-test.txt
make lint           # ruff check .
make unit           # pytest -m unit
make compose-ci-up  # gateway + mock only
make isolation      # pytest -m isolation
make compose-up     # full stack
make integration    # pytest -m "regression and not isolation"
```

## Scenario isolation

The mock service is file-based. Every mock operation normally reads
`default.json`. A test can select an alternative data set by sending the
`x-test-scenario` header (HTTP) or metadata key (gRPC):

```text
x-test-scenario: user_with_active_debit_card_account
```

The header travels through the gateway and is propagated to downstream calls:

1. `libs/context/http.py` stores the header in a `ContextVar` for the request.
2. `libs/context/grpc.py` does the same for gRPC metadata.
3. `libs/http/client/base.py` and `libs/grpc/client/base.py` add the value to
   every downstream request.
4. `libs/mock/loader.py` prefers `<scenario>.json` next to `default.json` and
   falls back to the default file when no scenario file exists.

This keeps the default data untouched and lets a scenario override only the
operations it needs.

### Adding a scenario

1. Add an enum value to `tests/context/scenario.py` and describe the expected
   values in `SCENARIO_DATA`.
2. Create `services/mock/data/<service>/<protocol>/<operation>/<scenario>.json`
   for the operations that must differ from the default.
3. Parametrize a test with the scenario fixture:

```python
@pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
def test_get_user(scenario, scenario_data, users_gateway_http_test_client):
    response = users_gateway_http_test_client.get_user_api(scenario_data.user_id)
    ...
```

The `isolate_test_context` autouse fixture clears the context after every test,
so a scenario can never leak into the next one.

## Asynchronous resources

Documents and receipts are produced asynchronously through Kafka. Use the
helpers in `tests/tools/wait.py` instead of `sleep`:

```python
response = wait_for_http_response(
    lambda: client.get_tariff_document_api(account_id),
    description="tariff document",
)
```

```python
response = wait_for_grpc_call(
    lambda: client.get_tariff_document_api(request),
    retry_codes=(grpc.StatusCode.INTERNAL,),
    description="tariff document",
)
```

## Configuration

Test settings live in `tests/config.py` and are loaded lazily. Local defaults
are in `tests/.env` (see `tests/.env.example`). Any value can be overridden with
an environment variable, for example:

```bash
GATEWAY_HTTP_CLIENT.URL=http://127.0.0.1:8003 pytest -m regression
```

The CI stack uses `.env.ci`, which points every gateway downstream client at
the mock service.

## CI

- `.github/workflows/qa-banking.yml` runs unit tests, isolation tests, and the
  full regression suite.
- `.gitlab-ci.yml` runs lint, unit tests, and regression tests on `main`.

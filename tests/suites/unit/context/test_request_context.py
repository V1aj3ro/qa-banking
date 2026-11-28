import pytest
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from libs.context.base import (
    TEST_SCENARIO_HEADER,
    RequestContext,
    build_grpc_metadata,
    build_http_headers,
    get_request_context,
    reset_request_context,
    set_request_context,
)
from libs.context.http import RequestContextMiddleware


@pytest.mark.unit
def test_request_context_is_empty_by_default() -> None:
    context = get_request_context()

    assert context.test_scenario is None


@pytest.mark.unit
def test_request_context_is_reset_after_use() -> None:
    token = set_request_context(RequestContext(test_scenario="scenario_a"))
    try:
        assert get_request_context().test_scenario == "scenario_a"
    finally:
        reset_request_context(token)

    assert get_request_context().test_scenario is None


@pytest.mark.unit
def test_build_http_headers_returns_nothing_without_scenario() -> None:
    assert build_http_headers() == {}


@pytest.mark.unit
def test_build_http_headers_propagates_scenario() -> None:
    token = set_request_context(RequestContext(test_scenario="scenario_a"))
    try:
        assert build_http_headers() == {TEST_SCENARIO_HEADER: "scenario_a"}
    finally:
        reset_request_context(token)


@pytest.mark.unit
def test_build_grpc_metadata_returns_nothing_without_scenario() -> None:
    assert build_grpc_metadata() == ()


@pytest.mark.unit
def test_build_grpc_metadata_propagates_scenario() -> None:
    token = set_request_context(RequestContext(test_scenario="scenario_a"))
    try:
        assert build_grpc_metadata() == ((TEST_SCENARIO_HEADER, "scenario_a"),)
    finally:
        reset_request_context(token)


async def _read_context(request) -> JSONResponse:
    return JSONResponse({"scenario": get_request_context().test_scenario})


def _build_client() -> TestClient:
    app = Starlette(routes=[Route("/", _read_context)])
    app.add_middleware(RequestContextMiddleware)
    return TestClient(app)


@pytest.mark.unit
def test_http_middleware_reads_scenario_header() -> None:
    with _build_client() as client:
        response = client.get("/", headers={TEST_SCENARIO_HEADER: "scenario_a"})

    assert response.status_code == 200
    assert response.json() == {"scenario": "scenario_a"}


@pytest.mark.unit
def test_http_middleware_does_not_leak_context_between_requests() -> None:
    with _build_client() as client:
        client.get("/", headers={TEST_SCENARIO_HEADER: "scenario_a"})
        response = client.get("/")

    assert response.json() == {"scenario": None}

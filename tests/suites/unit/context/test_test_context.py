import pytest

from tests.context.base import (
    ScenarioTestContext,
    build_grpc_test_metadata,
    build_http_test_headers,
    reset_test_request_context,
    set_test_request_context,
)
from tests.context.scenario import Scenario


@pytest.mark.unit
def test_test_context_is_empty_by_default() -> None:
    assert build_http_test_headers() == {}
    assert build_grpc_test_metadata() == ()


@pytest.mark.unit
def test_test_context_builds_http_headers() -> None:
    token = set_test_request_context(
        ScenarioTestContext(scenario=Scenario.USER_WITH_PURCHASE_OPERATIONS)
    )
    try:
        assert build_http_test_headers() == {
            "x-test-scenario": "user_with_purchase_operations"
        }
    finally:
        reset_test_request_context(token)


@pytest.mark.unit
def test_test_context_builds_grpc_metadata() -> None:
    token = set_test_request_context(
        ScenarioTestContext(scenario=Scenario.USER_WITH_ACTIVE_DEBIT_CARD_ACCOUNT)
    )
    try:
        assert build_grpc_test_metadata() == (
            ("x-test-scenario", "user_with_active_debit_card_account"),
        )
    finally:
        reset_test_request_context(token)

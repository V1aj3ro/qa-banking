from dataclasses import dataclass

import pytest

from tests.tools.wait import WaitTimeoutError, wait_for_http_response, wait_until


@dataclass
class FakeResponse:
    status_code: int
    text: str = ""


@pytest.mark.unit
def test_wait_until_returns_first_truthy_result() -> None:
    attempts = iter([None, None, "ready"])

    result = wait_until(lambda: next(attempts), timeout=1.0, interval=0.001)

    assert result == "ready"


@pytest.mark.unit
def test_wait_until_raises_when_timeout_is_reached() -> None:
    with pytest.raises(WaitTimeoutError, match="Timed out"):
        wait_until(lambda: None, timeout=0.02, interval=0.001, description="never ready")


@pytest.mark.unit
def test_wait_until_propagates_predicate_errors() -> None:
    def failing() -> None:
        raise ValueError("boom")

    with pytest.raises(ValueError, match="boom"):
        wait_until(failing, timeout=0.02, interval=0.001)


@pytest.mark.unit
def test_wait_for_http_response_retries_transient_status() -> None:
    responses = iter([FakeResponse(500), FakeResponse(503), FakeResponse(200)])

    response = wait_for_http_response(
        lambda: next(responses),
        timeout=1.0,
        interval=0.001,
    )

    assert response.status_code == 200


@pytest.mark.unit
def test_wait_for_http_response_fails_on_unexpected_status() -> None:
    with pytest.raises(AssertionError, match="Unexpected status 404"):
        wait_for_http_response(
            lambda: FakeResponse(404, "not found"),
            timeout=1.0,
            interval=0.001,
        )

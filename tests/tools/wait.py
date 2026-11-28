import time
from typing import Callable, TypeVar

T = TypeVar("T")


class WaitTimeoutError(AssertionError):
    """Raised when a condition did not become true within the timeout."""


def wait_until(
    predicate: Callable[[], T | None],
    *,
    timeout: float = 60.0,
    interval: float = 0.5,
    description: str = "condition",
) -> T:
    """Call ``predicate`` until it returns a truthy value.

    The helper is used for eventually-consistent resources: documents and
    receipts are produced asynchronously through Kafka, so an immediate GET
    right after an operation is a race, not a deterministic failure.
    """

    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        result = predicate()
        if result:
            return result

        time.sleep(interval)

    raise WaitTimeoutError(
        f"Timed out after {timeout:.0f}s waiting for {description}"
    )


def wait_for_http_response(
    call: Callable[[], T],
    *,
    expected_status: int = 200,
    retry_statuses: tuple[int, ...] = (500, 502, 503, 504),
    timeout: float = 60.0,
    interval: float = 0.5,
    description: str = "HTTP response",
) -> T:
    """Retry an HTTP call while the service reports a transient status."""

    def predicate() -> T | None:
        response = call()
        status_code = getattr(response, "status_code")
        if status_code == expected_status:
            return response
        if status_code in retry_statuses:
            return None

        body = getattr(response, "text", "")
        raise AssertionError(
            f"Unexpected status {status_code} while waiting for {description}: {body}"
        )

    return wait_until(
        predicate,
        timeout=timeout,
        interval=interval,
        description=description,
    )


def wait_for_grpc_call(
    call: Callable[[], T],
    *,
    retry_codes: tuple[int, ...],
    timeout: float = 60.0,
    interval: float = 0.5,
    description: str = "gRPC response",
) -> T:
    """Retry a gRPC call while the server reports a transient status code."""

    import grpc

    def predicate() -> T | None:
        try:
            return call()
        except grpc.RpcError as error:
            if error.code() in retry_codes:
                return None
            raise

    return wait_until(
        predicate,
        timeout=timeout,
        interval=interval,
        description=description,
    )

from contextvars import ContextVar, Token

from pydantic import BaseModel

TEST_SCENARIO_HEADER = "x-test-scenario"


class RequestContext(BaseModel):
    """Context of the current request.

    ``test_scenario`` is set by the test suite and is propagated to every
    downstream call. The mock service uses it to pick a scenario data file.
    """

    test_scenario: str | None = None


_request_context: ContextVar[RequestContext] = ContextVar(
    "request_context", default=RequestContext()
)


def get_request_context() -> RequestContext:
    return _request_context.get()


def set_request_context(context: RequestContext) -> Token[RequestContext]:
    return _request_context.set(context)


def reset_request_context(token: Token[RequestContext]) -> None:
    _request_context.reset(token)


def build_http_headers() -> dict[str, str]:
    """Headers that must be forwarded to downstream HTTP services."""

    context = get_request_context()
    if not context.test_scenario:
        return {}

    return {TEST_SCENARIO_HEADER: context.test_scenario}


def build_grpc_metadata() -> tuple[tuple[str, str], ...]:
    """Metadata that must be forwarded to downstream gRPC services."""

    context = get_request_context()
    if not context.test_scenario:
        return ()

    return ((TEST_SCENARIO_HEADER, context.test_scenario),)

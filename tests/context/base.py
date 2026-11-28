from contextvars import ContextVar, Token

from pydantic import BaseModel

from tests.context.scenario import Scenario

TEST_SCENARIO_HEADER = "x-test-scenario"


class ScenarioTestContext(BaseModel):
    """Scenario selected for the current test."""

    scenario: Scenario | None = None


_test_request_context: ContextVar[ScenarioTestContext] = ContextVar(
    "test_request_context", default=ScenarioTestContext()
)


def get_test_request_context() -> ScenarioTestContext:
    return _test_request_context.get()


def set_test_request_context(context: ScenarioTestContext) -> Token[ScenarioTestContext]:
    return _test_request_context.set(context)


def reset_test_request_context(token: Token[ScenarioTestContext]) -> None:
    _test_request_context.reset(token)


def build_http_test_headers() -> dict[str, str]:
    scenario = get_test_request_context().scenario
    if scenario is None:
        return {}

    return {TEST_SCENARIO_HEADER: scenario.value}


def build_grpc_test_metadata() -> tuple[tuple[str, str], ...]:
    scenario = get_test_request_context().scenario
    if scenario is None:
        return ()

    return ((TEST_SCENARIO_HEADER, scenario.value),)

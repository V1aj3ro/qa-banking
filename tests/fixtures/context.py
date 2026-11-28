import pytest

from tests.context.base import (
    ScenarioTestContext,
    reset_test_request_context,
    set_test_request_context,
)
from tests.context.scenario import SCENARIO_DATA, Scenario, ScenarioData


@pytest.fixture(autouse=True)
def isolate_test_context():
    """Guarantee that a scenario never leaks between tests."""

    token = set_test_request_context(ScenarioTestContext())
    yield
    reset_test_request_context(token)


@pytest.fixture
def scenario(request) -> Scenario:
    """Select a scenario for the current test.

    Parametrize indirectly to run the same test against several data sets:

    ``@pytest.mark.parametrize("scenario", list(Scenario), indirect=True)``
    """

    selected = getattr(request, "param", Scenario.USER_WITH_ACTIVE_DEBIT_CARD_ACCOUNT)
    token = set_test_request_context(ScenarioTestContext(scenario=selected))
    yield selected
    reset_test_request_context(token)


@pytest.fixture
def scenario_data(scenario: Scenario) -> ScenarioData:
    return SCENARIO_DATA[scenario]

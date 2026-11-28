from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_equal, assert_is_true, assert_status_code
from tests.assertions.http.schema import validate_json_schema
from tests.clients.http.gateway.users.client import UsersGatewayHTTPTestClient
from tests.context.scenario import SCENARIO_DATA, Scenario, ScenarioData
from tests.schema.users import GetUserResponseTestSchema
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_users
@pytest.mark.positive
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.USERS_GATEWAY_SERVICE)
class TestUsersIsolationHTTP:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_USER)
    @allure.title("[HTTP][Isolation] Get user returns scenario data")
    def test_get_user_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            users_gateway_http_test_client: UsersGatewayHTTPTestClient,
    ) -> None:
        response = users_gateway_http_test_client.get_user_api(scenario_data.user_id)
        response_data = GetUserResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_equal(response_data.user.id, scenario_data.user_id, "user id")
        assert_equal(response_data.user.email, scenario_data.user_email, "email")
        assert_equal(response_data.user.first_name, scenario_data.user_first_name, "first_name")
        assert_equal(response_data.user.last_name, scenario_data.user_last_name, "last_name")

        validate_json_schema(response.json(), response_data.model_json_schema())

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_USER)
    @allure.title("[HTTP][Isolation] Scenario header wins over the requested user id")
    def test_scenario_header_wins_over_requested_user_id(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            users_gateway_http_test_client: UsersGatewayHTTPTestClient,
    ) -> None:
        """The mock ignores the path id and serves the selected scenario.

        Requesting another scenario's user id must still return the data of
        the scenario that is active in the current test context.
        """

        other_scenario = next(item for item in Scenario if item != scenario)
        other_data = SCENARIO_DATA[other_scenario]

        response = users_gateway_http_test_client.get_user_api(other_data.user_id)
        response_data = GetUserResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_equal(response_data.user.id, scenario_data.user_id, "user id")
        assert_equal(response_data.user.email, scenario_data.user_email, "email")
        assert_is_true(response_data.user.id != other_data.user_id, "scenario isolation")

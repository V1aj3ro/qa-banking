import allure
import pytest

from contracts.services.gateway.users.rpc_get_user_pb2 import GetUserRequest
from tests.assertions.base import assert_equal, assert_is_true
from tests.clients.grpc.gateway.users.client import UsersGatewayGRPCTestClient
from tests.context.scenario import SCENARIO_DATA, Scenario, ScenarioData
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_users
@pytest.mark.positive
@allure.tag(AllureTag.GRPC, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.USERS_GATEWAY_SERVICE)
class TestUsersIsolationGRPC:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_USER)
    @allure.title("[gRPC][Isolation] Get user returns scenario data")
    def test_get_user_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            users_gateway_grpc_test_client: UsersGatewayGRPCTestClient,
    ) -> None:
        response = users_gateway_grpc_test_client.get_user_api(
            GetUserRequest(id=scenario_data.user_id)
        )

        assert_equal(response.user.id, scenario_data.user_id, "user id")
        assert_equal(response.user.email, scenario_data.user_email, "email")
        assert_equal(response.user.first_name, scenario_data.user_first_name, "first_name")
        assert_equal(response.user.last_name, scenario_data.user_last_name, "last_name")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_USER)
    @allure.title("[gRPC][Isolation] Scenario metadata wins over the requested user id")
    def test_scenario_metadata_wins_over_requested_user_id(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            users_gateway_grpc_test_client: UsersGatewayGRPCTestClient,
    ) -> None:
        other_scenario = next(item for item in Scenario if item != scenario)
        other_data = SCENARIO_DATA[other_scenario]

        response = users_gateway_grpc_test_client.get_user_api(
            GetUserRequest(id=other_data.user_id)
        )

        assert_equal(response.user.id, scenario_data.user_id, "user id")
        assert_equal(response.user.email, scenario_data.user_email, "email")
        assert_is_true(response.user.id != other_data.user_id, "scenario isolation")

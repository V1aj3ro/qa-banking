import allure
import pytest

from contracts.services.gateway.cards.rpc_issue_physical_card_pb2 import IssuePhysicalCardRequest
from contracts.services.gateway.cards.rpc_issue_virtual_card_pb2 import IssueVirtualCardRequest
from tests.assertions.base import assert_equal
from tests.clients.grpc.gateway.cards.client import CardsGatewayGRPCTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_cards
@pytest.mark.positive
@allure.tag(AllureTag.GRPC, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.CARDS_GATEWAY_SERVICE)
class TestCardsIsolationGRPC:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.ISSUE_VIRTUAL_CARD)
    @allure.title("[gRPC][Isolation] Issue card returns scenario data")
    def test_issue_card_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            cards_gateway_grpc_test_client: CardsGatewayGRPCTestClient,
    ) -> None:
        if scenario_data.card_type == "VIRTUAL":
            response = cards_gateway_grpc_test_client.issue_virtual_card_api(
                IssueVirtualCardRequest(
                    user_id=scenario_data.user_id,
                    account_id=scenario_data.account_id,
                )
            )
        else:
            response = cards_gateway_grpc_test_client.issue_physical_card_api(
                IssuePhysicalCardRequest(
                    user_id=scenario_data.user_id,
                    account_id=scenario_data.account_id,
                )
            )

        assert_equal(response.card.id, scenario_data.card_id, "card id")
        assert_equal(response.card.account_id, scenario_data.account_id, "account id")

from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_equal, assert_status_code
from tests.clients.http.gateway.cards.client import CardsGatewayHTTPTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.schema.cards import (
    IssuePhysicalCardRequestTestSchema,
    IssuePhysicalCardResponseTestSchema,
    IssueVirtualCardRequestTestSchema,
    IssueVirtualCardResponseTestSchema,
)
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_cards
@pytest.mark.positive
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.CARDS_GATEWAY_SERVICE)
class TestCardsIsolationHTTP:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.ISSUE_VIRTUAL_CARD)
    @allure.title("[HTTP][Isolation] Issue card returns scenario data")
    def test_issue_card_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            cards_gateway_http_test_client: CardsGatewayHTTPTestClient,
    ) -> None:
        if scenario_data.card_type == "VIRTUAL":
            request = IssueVirtualCardRequestTestSchema(
                user_id=scenario_data.user_id,
                account_id=scenario_data.account_id,
            )
            response = cards_gateway_http_test_client.issue_virtual_card_api(request)
            response_data = IssueVirtualCardResponseTestSchema.model_validate_json(response.text)
        else:
            request = IssuePhysicalCardRequestTestSchema(
                user_id=scenario_data.user_id,
                account_id=scenario_data.account_id,
            )
            response = cards_gateway_http_test_client.issue_physical_card_api(request)
            response_data = IssuePhysicalCardResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_equal(response_data.card.id, scenario_data.card_id, "card id")
        assert_equal(response_data.card.account_id, scenario_data.account_id, "account id")
        assert_equal(response_data.card.type, scenario_data.card_type, "card type")

from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_equal, assert_length, assert_status_code
from tests.assertions.http.schema import validate_json_schema
from tests.clients.http.gateway.accounts.client import AccountsGatewayHTTPTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.schema.accounts import GetAccountsQueryTestSchema, GetAccountsResponseTestSchema
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_accounts
@pytest.mark.positive
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.ACCOUNTS_GATEWAY_SERVICE)
class TestAccountsIsolationHTTP:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_ACCOUNTS)
    @allure.title("[HTTP][Isolation] Get accounts returns scenario data")
    def test_get_accounts_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            accounts_gateway_http_test_client: AccountsGatewayHTTPTestClient,
    ) -> None:
        query = GetAccountsQueryTestSchema(user_id=scenario_data.user_id)
        response = accounts_gateway_http_test_client.get_accounts_api(query)
        response_data = GetAccountsResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_length(response_data.accounts, [scenario_data.account_id], "accounts")

        account = response_data.accounts[0]
        assert_equal(account.id, scenario_data.account_id, "account id")
        assert_equal(account.type, scenario_data.account_type, "account type")
        assert_equal(account.balance, scenario_data.account_balance, "account balance")

        assert_length(account.cards, [scenario_data.card_id], "cards")
        assert_equal(account.cards[0].id, scenario_data.card_id, "card id")
        assert_equal(account.cards[0].type, scenario_data.card_type, "card type")

        validate_json_schema(response.json(), response_data.model_json_schema())

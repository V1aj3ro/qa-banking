import allure
import pytest

from contracts.services.accounts.account_pb2 import AccountType
from contracts.services.cards.card_pb2 import CardType
from contracts.services.gateway.accounts.rpc_get_accounts_pb2 import GetAccountsRequest
from tests.assertions.base import assert_equal, assert_length
from tests.clients.grpc.gateway.accounts.client import AccountsGatewayGRPCTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_accounts
@pytest.mark.positive
@allure.tag(AllureTag.GRPC, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.ACCOUNTS_GATEWAY_SERVICE)
class TestAccountsIsolationGRPC:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_ACCOUNTS)
    @allure.title("[gRPC][Isolation] Get accounts returns scenario data")
    def test_get_accounts_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            accounts_gateway_grpc_test_client: AccountsGatewayGRPCTestClient,
    ) -> None:
        response = accounts_gateway_grpc_test_client.get_accounts_api(
            GetAccountsRequest(user_id=scenario_data.user_id)
        )

        assert_length(response.accounts, [scenario_data.account_id], "accounts")

        account = response.accounts[0]
        assert_equal(account.id, scenario_data.account_id, "account id")
        assert_equal(
            AccountType.Name(account.type),
            f"ACCOUNT_TYPE_{scenario_data.account_type}",
            "account type",
        )
        assert_equal(account.balance, scenario_data.account_balance, "account balance")

        assert_length(account.cards, [scenario_data.card_id], "cards")
        assert_equal(account.cards[0].id, scenario_data.card_id, "card id")
        assert_equal(
            CardType.Name(account.cards[0].type),
            f"CARD_TYPE_{scenario_data.card_type}",
            "card type",
        )

from http import HTTPStatus

import pytest

from tests.assertions.base import assert_status_code
from tests.clients.http.gateway.accounts.client import (
    AccountsGatewayHTTPTestClient,
    build_accounts_gateway_http_test_client
)
from tests.fixtures.http.gateway.accounts.schema import (
    DebitCardAccountHTTPFixture,
    CreditCardAccountHTTPFixture,
    DepositAccountHTTPFixture,
    SavingsAccountHTTPFixture
)
from tests.fixtures.http.gateway.users.fixtures import UserHTTPFixture
from tests.schema.accounts import (
    OpenDebitCardAccountRequestTestSchema,
    OpenDebitCardAccountResponseTestSchema,
    OpenCreditCardAccountRequestTestSchema,
    OpenCreditCardAccountResponseTestSchema,
    OpenDepositAccountRequestTestSchema,
    OpenDepositAccountResponseTestSchema,
    OpenSavingsAccountRequestTestSchema,
    OpenSavingsAccountResponseTestSchema
)


@pytest.fixture
def accounts_gateway_http_test_client() -> AccountsGatewayHTTPTestClient:
    client = build_accounts_gateway_http_test_client()
    yield client
    client.close()


@pytest.fixture
def function_debit_card_http_account(
        accounts_gateway_http_test_client: AccountsGatewayHTTPTestClient,
        function_http_user: UserHTTPFixture
) -> DebitCardAccountHTTPFixture:
    request = OpenDebitCardAccountRequestTestSchema(user_id=function_http_user.id)
    response = accounts_gateway_http_test_client.open_debit_card_account_api(request)

    assert_status_code(response.status_code, HTTPStatus.OK)

    return DebitCardAccountHTTPFixture(
        request=request,
        response=OpenDebitCardAccountResponseTestSchema.model_validate_json(response.text),
    )


@pytest.fixture
def function_credit_card_http_account(
        accounts_gateway_http_test_client: AccountsGatewayHTTPTestClient,
        function_http_user: UserHTTPFixture
) -> CreditCardAccountHTTPFixture:
    request = OpenCreditCardAccountRequestTestSchema(user_id=function_http_user.id)
    response = accounts_gateway_http_test_client.open_credit_card_account_api(request)

    assert_status_code(response.status_code, HTTPStatus.OK)

    return CreditCardAccountHTTPFixture(
        request=request,
        response=OpenCreditCardAccountResponseTestSchema.model_validate_json(response.text),
    )


@pytest.fixture
def function_deposit_http_account(
        accounts_gateway_http_test_client: AccountsGatewayHTTPTestClient,
        function_http_user: UserHTTPFixture
) -> DepositAccountHTTPFixture:
    request = OpenDepositAccountRequestTestSchema(user_id=function_http_user.id)
    response = accounts_gateway_http_test_client.open_deposit_account_api(request)

    assert_status_code(response.status_code, HTTPStatus.OK)

    return DepositAccountHTTPFixture(
        request=request,
        response=OpenDepositAccountResponseTestSchema.model_validate_json(response.text),
    )


@pytest.fixture
def function_savings_http_account(
        accounts_gateway_http_test_client: AccountsGatewayHTTPTestClient,
        function_http_user: UserHTTPFixture
) -> SavingsAccountHTTPFixture:
    request = OpenSavingsAccountRequestTestSchema(user_id=function_http_user.id)
    response = accounts_gateway_http_test_client.open_savings_account_api(request)

    assert_status_code(response.status_code, HTTPStatus.OK)

    return SavingsAccountHTTPFixture(
        request=request,
        response=OpenSavingsAccountResponseTestSchema.model_validate_json(response.text),
    )

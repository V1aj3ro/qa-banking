from http import HTTPStatus

import pytest

from tests.assertions.base import assert_status_code
from tests.clients.http.gateway.users.client import UsersGatewayHTTPTestClient, build_users_gateway_http_test_client
from tests.fixtures.http.gateway.users.schema import UserHTTPFixture
from tests.schema.users import CreateUserRequestTestSchema, CreateUserResponseTestSchema


@pytest.fixture
def users_gateway_http_test_client() -> UsersGatewayHTTPTestClient:
    client = build_users_gateway_http_test_client()
    yield client
    client.close()


@pytest.fixture
def function_http_user(users_gateway_http_test_client: UsersGatewayHTTPTestClient) -> UserHTTPFixture:
    request = CreateUserRequestTestSchema()
    response = users_gateway_http_test_client.create_user_api(request)
    assert_status_code(response.status_code, HTTPStatus.OK)
    return UserHTTPFixture(
        request=request,
        response=CreateUserResponseTestSchema.model_validate_json(response.text),
    )

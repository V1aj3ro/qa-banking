from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_almost_equal, assert_equal, assert_length, assert_status_code
from tests.clients.http.gateway.operations.client import OperationsGatewayHTTPTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.schema.operations import (
    GetOperationResponseTestSchema,
    GetOperationReceiptResponseTestSchema,
    GetOperationsQueryTestSchema,
    GetOperationsResponseTestSchema,
    GetOperationsSummaryQueryTestSchema,
    GetOperationsSummaryResponseTestSchema,
)
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_operations
@pytest.mark.positive
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.OPERATIONS_GATEWAY_SERVICE)
class TestOperationsIsolationHTTP:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATIONS)
    @allure.title("[HTTP][Isolation] Get operations returns scenario data")
    def test_get_operations_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_http_test_client: OperationsGatewayHTTPTestClient,
    ) -> None:
        query = GetOperationsQueryTestSchema(account_id=scenario_data.account_id)
        response = operations_gateway_http_test_client.get_operations_api(query)
        response_data = GetOperationsResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_length(response_data.operations, scenario_data.operation_ids, "operations")
        assert_equal(
            tuple(operation.id for operation in response_data.operations),
            scenario_data.operation_ids,
            "operation ids",
        )

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATIONS_SUMMARY)
    @allure.title("[HTTP][Isolation] Get operations summary returns scenario data")
    def test_get_operations_summary_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_http_test_client: OperationsGatewayHTTPTestClient,
    ) -> None:
        query = GetOperationsSummaryQueryTestSchema(account_id=scenario_data.account_id)
        response = operations_gateway_http_test_client.get_operations_summary_api(query)
        response_data = GetOperationsSummaryResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_almost_equal(response_data.summary.spent_amount, scenario_data.spent_amount, "spent amount")
        assert_almost_equal(response_data.summary.received_amount, scenario_data.received_amount, "received amount")
        assert_almost_equal(response_data.summary.cashback_amount, scenario_data.cashback_amount, "cashback amount")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATION)
    @allure.title("[HTTP][Isolation] Get operation returns scenario data")
    def test_get_operation_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_http_test_client: OperationsGatewayHTTPTestClient,
    ) -> None:
        operation_id = scenario_data.operation_ids[0]
        response = operations_gateway_http_test_client.get_operation_api(operation_id)
        response_data = GetOperationResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_equal(response_data.operation.id, operation_id, "operation id")
        assert_equal(response_data.operation.account_id, scenario_data.account_id, "account id")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATION_RECEIPT)
    @allure.title("[HTTP][Isolation] Get operation receipt returns scenario data")
    def test_get_operation_receipt_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_http_test_client: OperationsGatewayHTTPTestClient,
    ) -> None:
        response = operations_gateway_http_test_client.get_operation_receipt_api(
            scenario_data.operation_ids[0]
        )
        response_data = GetOperationReceiptResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_equal(bool(response_data.receipt.url), True, "receipt url is not empty")

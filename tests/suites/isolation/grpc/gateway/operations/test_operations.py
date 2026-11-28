import allure
import pytest

from contracts.services.gateway.operations.rpc_get_operation_pb2 import GetOperationRequest
from contracts.services.gateway.operations.rpc_get_operation_receipt_pb2 import GetOperationReceiptRequest
from contracts.services.gateway.operations.rpc_get_operations_pb2 import GetOperationsRequest
from contracts.services.gateway.operations.rpc_get_operations_summary_pb2 import GetOperationsSummaryRequest
from tests.assertions.base import assert_almost_equal, assert_equal, assert_length
from tests.clients.grpc.gateway.operations.client import OperationsGatewayGRPCTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_operations
@pytest.mark.positive
@allure.tag(AllureTag.GRPC, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.OPERATIONS_GATEWAY_SERVICE)
class TestOperationsIsolationGRPC:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATIONS)
    @allure.title("[gRPC][Isolation] Get operations returns scenario data")
    def test_get_operations_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_grpc_test_client: OperationsGatewayGRPCTestClient,
    ) -> None:
        response = operations_gateway_grpc_test_client.get_operations_api(
            GetOperationsRequest(account_id=scenario_data.account_id)
        )

        assert_length(response.operations, scenario_data.operation_ids, "operations")
        assert_equal(
            tuple(operation.id for operation in response.operations),
            scenario_data.operation_ids,
            "operation ids",
        )

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATIONS_SUMMARY)
    @allure.title("[gRPC][Isolation] Get operations summary returns scenario data")
    def test_get_operations_summary_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_grpc_test_client: OperationsGatewayGRPCTestClient,
    ) -> None:
        response = operations_gateway_grpc_test_client.get_operations_summary_api(
            GetOperationsSummaryRequest(account_id=scenario_data.account_id)
        )

        assert_almost_equal(response.summary.spent_amount, scenario_data.spent_amount, "spent amount")
        assert_almost_equal(response.summary.received_amount, scenario_data.received_amount, "received amount")
        assert_almost_equal(response.summary.cashback_amount, scenario_data.cashback_amount, "cashback amount")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATION)
    @allure.title("[gRPC][Isolation] Get operation returns scenario data")
    def test_get_operation_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_grpc_test_client: OperationsGatewayGRPCTestClient,
    ) -> None:
        operation_id = scenario_data.operation_ids[0]
        response = operations_gateway_grpc_test_client.get_operation_api(
            GetOperationRequest(id=operation_id)
        )

        assert_equal(response.operation.id, operation_id, "operation id")
        assert_equal(response.operation.account_id, scenario_data.account_id, "account id")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_OPERATION_RECEIPT)
    @allure.title("[gRPC][Isolation] Get operation receipt returns scenario data")
    def test_get_operation_receipt_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            operations_gateway_grpc_test_client: OperationsGatewayGRPCTestClient,
    ) -> None:
        response = operations_gateway_grpc_test_client.get_operation_receipt_api(
            GetOperationReceiptRequest(operation_id=scenario_data.operation_ids[0])
        )

        assert_equal(bool(response.receipt.url), True, "receipt url is not empty")

import allure
import pytest

from contracts.services.gateway.documents.rpc_get_contract_document_pb2 import GetContractDocumentRequest
from contracts.services.gateway.documents.rpc_get_tariff_document_pb2 import GetTariffDocumentRequest
from tests.assertions.base import assert_contains
from tests.clients.grpc.gateway.documents.client import DocumentsGatewayGRPCTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_documents
@pytest.mark.positive
@allure.tag(AllureTag.GRPC, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.DOCUMENTS_GATEWAY_SERVICE)
class TestDocumentsIsolationGRPC:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_TARIFF_DOCUMENT)
    @allure.title("[gRPC][Isolation] Get tariff document returns scenario data")
    def test_get_tariff_document_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            documents_gateway_grpc_test_client: DocumentsGatewayGRPCTestClient,
    ) -> None:
        response = documents_gateway_grpc_test_client.get_tariff_document_api(
            GetTariffDocumentRequest(account_id=scenario_data.account_id)
        )

        assert_contains(response.tariff.url, _document_marker(scenario_data), "tariff url")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_CONTRACT_DOCUMENT)
    @allure.title("[gRPC][Isolation] Get contract document returns scenario data")
    def test_get_contract_document_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            documents_gateway_grpc_test_client: DocumentsGatewayGRPCTestClient,
    ) -> None:
        response = documents_gateway_grpc_test_client.get_contract_document_api(
            GetContractDocumentRequest(account_id=scenario_data.account_id)
        )

        assert_contains(response.contract.url, _document_marker(scenario_data), "contract url")


def _document_marker(scenario_data: ScenarioData) -> str:
    return scenario_data.account_type.lower().replace("_", "-")

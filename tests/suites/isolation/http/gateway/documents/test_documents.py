from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_contains, assert_status_code
from tests.clients.http.gateway.documents.client import DocumentsGatewayHTTPTestClient
from tests.context.scenario import Scenario, ScenarioData
from tests.schema.documents import GetContractDocumentResponseTestSchema, GetTariffDocumentResponseTestSchema
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag


@pytest.mark.isolation
@pytest.mark.gateway
@pytest.mark.gateway_documents
@pytest.mark.positive
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.ISOLATION)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.DOCUMENTS_GATEWAY_SERVICE)
class TestDocumentsIsolationHTTP:
    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_TARIFF_DOCUMENT)
    @allure.title("[HTTP][Isolation] Get tariff document returns scenario data")
    def test_get_tariff_document_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            documents_gateway_http_test_client: DocumentsGatewayHTTPTestClient,
    ) -> None:
        response = documents_gateway_http_test_client.get_tariff_document_api(
            account_id=scenario_data.account_id
        )
        response_data = GetTariffDocumentResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_contains(str(response_data.tariff.url), _document_marker(scenario_data), "tariff url")

    @pytest.mark.parametrize("scenario", list(Scenario), indirect=True)
    @allure.story(AllureStory.GET_CONTRACT_DOCUMENT)
    @allure.title("[HTTP][Isolation] Get contract document returns scenario data")
    def test_get_contract_document_returns_scenario_data(
            self,
            scenario: Scenario,
            scenario_data: ScenarioData,
            documents_gateway_http_test_client: DocumentsGatewayHTTPTestClient,
    ) -> None:
        response = documents_gateway_http_test_client.get_contract_document_api(
            account_id=scenario_data.account_id
        )
        response_data = GetContractDocumentResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_contains(str(response_data.contract.url), _document_marker(scenario_data), "contract url")


def _document_marker(scenario_data: ScenarioData) -> str:
    return scenario_data.account_type.lower().replace("_", "-")

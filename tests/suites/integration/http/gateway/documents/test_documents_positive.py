from http import HTTPStatus

import allure
import pytest

from tests.assertions.base import assert_status_code
from tests.assertions.http.documents import assert_document_is_generated
from tests.assertions.http.schema import validate_json_schema
from tests.clients.http.gateway.documents.client import DocumentsGatewayHTTPTestClient
from tests.fixtures.http.gateway.accounts.schema import CreditCardAccountHTTPFixture
from tests.schema.documents import GetContractDocumentResponseTestSchema, GetTariffDocumentResponseTestSchema
from tests.tools.allure import AllureEpic, AllureFeature, AllureStory, AllureTag
from tests.tools.wait import wait_for_http_response


@pytest.mark.gateway
@pytest.mark.gateway_documents
@pytest.mark.regression
@pytest.mark.positive
@pytest.mark.order(1)
@allure.tag(AllureTag.HTTP, AllureTag.GATEWAY_SERVICE, AllureTag.POSITIVE)
@allure.epic(AllureEpic.GATEWAY_SERVICE)
@allure.feature(AllureFeature.DOCUMENTS_GATEWAY_SERVICE)
class TestDocumentsPositiveHTTP:
    @allure.story(AllureStory.GET_TARIFF_DOCUMENT)
    @allure.title("[HTTP] Get tariff document")
    def test_get_tariff_document(
            self,
            function_credit_card_http_account: CreditCardAccountHTTPFixture,
            documents_gateway_http_test_client: DocumentsGatewayHTTPTestClient
    ):
        response = wait_for_http_response(
            lambda: documents_gateway_http_test_client.get_tariff_document_api(
                account_id=function_credit_card_http_account.id
            ),
            description="tariff document",
        )
        response_data = GetTariffDocumentResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_document_is_generated(response_data.tariff)
        validate_json_schema(response.json(), response_data.model_json_schema())

    @allure.story(AllureStory.GET_CONTRACT_DOCUMENT)
    @allure.title("[HTTP] Get contract document")
    def test_get_contract_document(
            self,
            function_credit_card_http_account: CreditCardAccountHTTPFixture,
            documents_gateway_http_test_client: DocumentsGatewayHTTPTestClient
    ):
        response = wait_for_http_response(
            lambda: documents_gateway_http_test_client.get_contract_document_api(
                account_id=function_credit_card_http_account.id
            ),
            description="contract document",
        )
        response_data = GetContractDocumentResponseTestSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_document_is_generated(response_data.contract)
        validate_json_schema(response.json(), response_data.model_json_schema())

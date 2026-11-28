import allure

from tests.assertions.base import assert_equal, assert_is_true
from tests.assertions.http.validation import assert_uuid_parsing_error_response
from tests.schema.documents import DocumentTestSchema
from tests.schema.errors import ValidationErrorResponseSchema
from tests.tools.logger import get_test_logger

logger = get_test_logger("DOCUMENTS_GATEWAY_ASSERTIONS")


@allure.step("Check document")
def assert_document(actual: DocumentTestSchema, expected: DocumentTestSchema) -> None:
    logger.info("Check document")

    assert_equal(actual.url, expected.url, "url")
    assert_equal(actual.document, expected.document, "document")


@allure.step("Check document is generated")
def assert_document_is_generated(actual: DocumentTestSchema) -> None:
    """A document is generated asynchronously; check that it is not empty."""

    logger.info("Check document is generated")

    assert_is_true(bool(str(actual.url)), "document url")
    assert_is_true(bool(actual.document), "document content")


@allure.step("Check get document response with incorrect account id")
def assert_get_document_response_with_incorrect_account_id(actual: ValidationErrorResponseSchema) -> None:
    logger.info("Check get document response with incorrect account id")
    assert_uuid_parsing_error_response(actual, [(["path", "account_id"], "incorrect-account-id")])

import allure

from tests.schema.errors import ValidationErrorSchema, ValidationErrorResponseSchema, InternalErrorResponseSchema
from tests.assertions.base import assert_contains, assert_equal, assert_length
from tests.tools.logger import get_test_logger

logger = get_test_logger("ERRORS_ASSERTIONS")


@allure.step("Check validation error")
def assert_validation_error(actual: ValidationErrorSchema, expected: ValidationErrorSchema):
    logger.info("Check validation error")

    assert_equal(actual.type, expected.type, "type")
    assert_equal(actual.input, expected.input, "input")
    assert_equal(actual.context, expected.context, "context")
    assert_equal(actual.message, expected.message, "message")
    assert_equal(actual.location, expected.location, "location")


@allure.step("Check validation error response")
def assert_validation_error_response(
        actual: ValidationErrorResponseSchema,
        expected: ValidationErrorResponseSchema
):
    logger.info("Check validation error response")

    assert_length(actual.details, expected.details, "details")

    for index, detail in enumerate(expected.details):
        assert_validation_error(actual.details[index], detail)


@allure.step("Check internal error response")
def assert_internal_error_response(
        actual: InternalErrorResponseSchema,
        expected: InternalErrorResponseSchema
):
    logger.info("Check internal error  response")

    assert_equal(actual.details, expected.details, "details")


@allure.step("Check error detail contains {expected_substring}")
def assert_error_detail_contains(
        actual: InternalErrorResponseSchema,
        expected_substring: str
) -> None:
    """Assert a domain error message without coupling to the exact wording."""

    logger.info(f'Check error detail contains "{expected_substring}"')
    assert_contains(actual.details, expected_substring, "error detail")

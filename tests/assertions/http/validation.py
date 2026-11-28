"""Reusable assertions for FastAPI validation errors.

Every malformed UUID in the test suite produces the same Pydantic error. This
module builds the expected payload from the location and the invalid input
instead of copying a large literal into every assertion helper.
"""

import allure

from tests.assertions.http.errors import assert_validation_error_response
from tests.schema.errors import ValidationErrorResponseSchema, ValidationErrorSchema

UUID_PARSING_MESSAGE = (
    "Input should be a valid UUID, invalid character: expected an optional "
    "prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `i` at 1"
)
UUID_PARSING_CONTEXT_ERROR = (
    "invalid character: expected an optional prefix of `urn:uuid:` followed by "
    "[0-9a-fA-F-], found `i` at 1"
)


def build_uuid_parsing_error(
    location: list[str],
    input_value: str,
) -> ValidationErrorSchema:
    return ValidationErrorSchema(
        type="uuid_parsing",
        location=location,
        message=UUID_PARSING_MESSAGE,
        input=input_value,
        context={"error": UUID_PARSING_CONTEXT_ERROR},
    )


@allure.step("Check UUID validation error response")
def assert_uuid_parsing_error_response(
    actual: ValidationErrorResponseSchema,
    expected_fields: list[tuple[list[str], str]],
) -> None:
    """Assert a 422 response caused by one or more malformed UUID values.

    ``expected_fields`` is a list of ``(location, input_value)`` pairs, e.g.
    ``([\"body\", \"userId\"], \"incorrect-user-id\")``.
    """

    expected = ValidationErrorResponseSchema(
        detail=[
            build_uuid_parsing_error(location, input_value)
            for location, input_value in expected_fields
        ]
    )
    assert_validation_error_response(actual, expected)

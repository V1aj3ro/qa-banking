from typing import Any, Sized

import allure

from tests.tools.logger import get_test_logger


logger = get_test_logger("BASE_ASSERTIONS")


@allure.step("Check that response status code equals to {expected}")
def assert_status_code(actual: int, expected: int):
    logger.info(f"Assert status code equals to {expected}")

    assert actual == expected, (
        'Incorrect response status code. '
        f'Expected status code: {expected}. '
        f'Actual status code: {actual}'
    )


@allure.step("Check that {name} equals to {expected}")
def assert_equal(actual: Any, expected: Any, name: str):
    logger.info(f'Check that "{name}" equals to {expected}')

    assert actual == expected, (
        f'Incorrect value: "{name}". '
        f'Expected value: "{expected}". '
        f'Actual value: "{actual}". ',
    )


@allure.step("Check that {name} is approximately {expected}")
def assert_almost_equal(actual: float, expected: float, name: str, places: int = 2):
    """Compare floats that travelled through protobuf/JSON serialization."""

    logger.info(f'Check that "{name}" is approximately {expected}')

    assert round(actual, places) == round(expected, places), (
        f'Incorrect value: "{name}". '
        f'Expected value: "{expected}". '
        f'Actual value: "{actual}". '
    )


@allure.step("Check that {name} equals is true")
def assert_is_true(actual: Any, name: str):
    logger.info(f'Check that "{name}" equals is true')

    assert actual, (
        f'Incorrect value: "{name}". '
        f'Expected true value but got: "{actual}". '
    )


@allure.step("Check that {name} contains {expected}")
def assert_contains(actual: str, expected: str, name: str):
    logger.info(f'Check that "{name}" contains "{expected}"')

    assert expected in actual, (
        f'Incorrect value: "{name}". '
        f'Expected to contain: "{expected}". '
        f'Actual value: "{actual}".'
    )


def assert_length(actual: Sized, expected: Sized, name: str):
    with allure.step(f"Check that length of {name} equals to {len(expected)}"):
        logger.info(f'Check that length of "{name}" equals to {len(actual)}')

        assert len(actual) == len(expected), (
            f"Incorrect object length: '{name}'."
            f"Expected length: '{len(expected)}'."
            f"Actual length: '{len(actual)}"
        )

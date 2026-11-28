from dataclasses import dataclass
from enum import StrEnum


class Scenario(StrEnum):
    """Isolated data sets served by the scenario-aware mock service."""

    USER_WITH_ACTIVE_DEBIT_CARD_ACCOUNT = "user_with_active_debit_card_account"
    USER_WITH_PURCHASE_OPERATIONS = "user_with_purchase_operations"


@dataclass(frozen=True)
class ScenarioData:
    user_id: str
    user_email: str
    user_first_name: str
    user_last_name: str
    account_id: str
    account_type: str
    account_balance: float
    card_id: str
    card_type: str
    operation_ids: tuple[str, ...]
    spent_amount: float
    received_amount: float
    cashback_amount: float


SCENARIO_DATA: dict[Scenario, ScenarioData] = {
    Scenario.USER_WITH_ACTIVE_DEBIT_CARD_ACCOUNT: ScenarioData(
        user_id="11111111-1111-4111-8111-111111111111",
        user_email="debit.card@example.com",
        user_first_name="Dana",
        user_last_name="Debit",
        account_id="22222222-2222-4222-8222-222222222222",
        account_type="DEBIT_CARD",
        account_balance=1500.5,
        card_id="33333333-3333-4333-8333-333333333333",
        card_type="VIRTUAL",
        operation_ids=("44444444-4444-4444-8444-444444444444",),
        spent_amount=0.0,
        received_amount=250.0,
        cashback_amount=0.0,
    ),
    Scenario.USER_WITH_PURCHASE_OPERATIONS: ScenarioData(
        user_id="aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
        user_email="purchase.user@example.com",
        user_first_name="Peter",
        user_last_name="Purchase",
        account_id="bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
        account_type="CREDIT_CARD",
        account_balance=25000.0,
        card_id="cccccccc-cccc-4ccc-8ccc-cccccccccccc",
        card_type="PHYSICAL",
        operation_ids=(
            "dddddddd-dddd-4ddd-8ddd-dddddddddddd",
            "eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee",
        ),
        spent_amount=99.99,
        received_amount=500.0,
        cashback_amount=5.0,
    ),
}

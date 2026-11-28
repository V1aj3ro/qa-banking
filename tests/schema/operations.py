
from pydantic import BaseModel, Field, ConfigDict
from pydantic.alias_generators import to_camel

from tests.types.operations import OperationTestType, OperationTestStatus


class OperationTestSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_alias=True,
        validate_by_name=True
    )
    id: str
    type: OperationTestType
    status: OperationTestStatus
    amount: float
    card_id: str
    category: str
    created_at: str
    account_id: str


class OperationReceiptTestSchema(BaseModel):
    url: str
    document: str


class OperationsSummaryTestSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_alias=True,
        validate_by_name=True
    )
    spent_amount: float
    received_amount: float
    cashback_amount: float


class GetOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class GetOperationsQueryTestSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_alias=True,
        validate_by_name=True
    )
    account_id: str


class GetOperationsResponseTestSchema(BaseModel):
    operations: list[OperationTestSchema]


class GetOperationsSummaryQueryTestSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_alias=True,
        validate_by_name=True
    )

    account_id: str


class GetOperationsSummaryResponseTestSchema(BaseModel):
    summary: OperationsSummaryTestSchema


class GetOperationReceiptResponseTestSchema(BaseModel):
    receipt: OperationReceiptTestSchema


class MakeOperationRequestTestSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_alias=True,
        validate_by_name=True
    )

    # A completed operation is the only status that produces a receipt and
    # updates the account balance, so it is the meaningful default for tests.
    status: OperationTestStatus = Field(default=OperationTestStatus.COMPLETED)
    amount: float = Field(default=100.0, gt=0)
    card_id: str
    account_id: str


class MakeFeeOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeFeeOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakeTopUpOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeTopUpOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakeCashbackOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeCashbackOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakeTransferOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeTransferOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakePurchaseOperationRequestTestSchema(MakeOperationRequestTestSchema):
    category: str = Field(default="supermarkets")


class MakePurchaseOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakeBillPaymentOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeBillPaymentOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema


class MakeCashWithdrawalOperationRequestTestSchema(MakeOperationRequestTestSchema):
    pass


class MakeCashWithdrawalOperationResponseTestSchema(BaseModel):
    operation: OperationTestSchema

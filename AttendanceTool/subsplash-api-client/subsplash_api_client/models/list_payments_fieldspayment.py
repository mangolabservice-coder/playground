from typing import Literal, cast

ListPaymentsFieldspayment = Literal[
    "amount",
    "auth_code",
    "auth_date",
    "check_number",
    "created_at",
    "error_reason",
    "fee",
    "id",
    "ip_address",
    "memo",
    "org_key",
    "short_id",
    "status",
    "tax_deductible",
    "updated_at",
]

LIST_PAYMENTS_FIELDSPAYMENT_VALUES: set[ListPaymentsFieldspayment] = {
    "amount",
    "auth_code",
    "auth_date",
    "check_number",
    "created_at",
    "error_reason",
    "fee",
    "id",
    "ip_address",
    "memo",
    "org_key",
    "short_id",
    "status",
    "tax_deductible",
    "updated_at",
}


def check_list_payments_fieldspayment(value: str) -> ListPaymentsFieldspayment:
    if value in LIST_PAYMENTS_FIELDSPAYMENT_VALUES:
        return cast(ListPaymentsFieldspayment, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_FIELDSPAYMENT_VALUES!r}")

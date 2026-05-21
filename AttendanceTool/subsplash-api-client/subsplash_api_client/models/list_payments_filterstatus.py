from typing import Literal, cast

ListPaymentsFilterstatus = Literal[
    "disputed",
    "failure",
    "paid",
    "partial refund",
    "pending",
    "refunded",
    "success",
    "SuccessfullyRepresented",
    "transfer pending",
]

LIST_PAYMENTS_FILTERSTATUS_VALUES: set[ListPaymentsFilterstatus] = {
    "disputed",
    "failure",
    "paid",
    "partial refund",
    "pending",
    "refunded",
    "success",
    "SuccessfullyRepresented",
    "transfer pending",
}


def check_list_payments_filterstatus(value: str) -> ListPaymentsFilterstatus:
    if value in LIST_PAYMENTS_FILTERSTATUS_VALUES:
        return cast(ListPaymentsFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_FILTERSTATUS_VALUES!r}")

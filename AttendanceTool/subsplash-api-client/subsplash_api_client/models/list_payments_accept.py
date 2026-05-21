from typing import Literal, cast

ListPaymentsAccept = Literal["application/hal+json", "text/csv"]

LIST_PAYMENTS_ACCEPT_VALUES: set[ListPaymentsAccept] = {
    "application/hal+json",
    "text/csv",
}


def check_list_payments_accept(value: str) -> ListPaymentsAccept:
    if value in LIST_PAYMENTS_ACCEPT_VALUES:
        return cast(ListPaymentsAccept, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_ACCEPT_VALUES!r}")

from typing import Literal, cast

ListPaymentsSortType0 = Literal["-created_at", "created_at"]

LIST_PAYMENTS_SORT_TYPE_0_VALUES: set[ListPaymentsSortType0] = {
    "-created_at",
    "created_at",
}


def check_list_payments_sort_type_0(value: str) -> ListPaymentsSortType0:
    if value in LIST_PAYMENTS_SORT_TYPE_0_VALUES:
        return cast(ListPaymentsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_SORT_TYPE_0_VALUES!r}")

from typing import Literal, cast

ListPaymentsFiltertype = Literal["event", "form"]

LIST_PAYMENTS_FILTERTYPE_VALUES: set[ListPaymentsFiltertype] = {
    "event",
    "form",
}


def check_list_payments_filtertype(value: str) -> ListPaymentsFiltertype:
    if value in LIST_PAYMENTS_FILTERTYPE_VALUES:
        return cast(ListPaymentsFiltertype, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_FILTERTYPE_VALUES!r}")

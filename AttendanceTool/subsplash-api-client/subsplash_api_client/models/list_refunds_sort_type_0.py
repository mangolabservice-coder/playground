from typing import Literal, cast

ListRefundsSortType0 = Literal["-created_at", "created_at"]

LIST_REFUNDS_SORT_TYPE_0_VALUES: set[ListRefundsSortType0] = {
    "-created_at",
    "created_at",
}


def check_list_refunds_sort_type_0(value: str) -> ListRefundsSortType0:
    if value in LIST_REFUNDS_SORT_TYPE_0_VALUES:
        return cast(ListRefundsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_REFUNDS_SORT_TYPE_0_VALUES!r}")

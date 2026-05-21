from typing import Literal, cast

ListInstrumentsSortType0 = Literal["-created_at", "created_at"]

LIST_INSTRUMENTS_SORT_TYPE_0_VALUES: set[ListInstrumentsSortType0] = {
    "-created_at",
    "created_at",
}


def check_list_instruments_sort_type_0(value: str) -> ListInstrumentsSortType0:
    if value in LIST_INSTRUMENTS_SORT_TYPE_0_VALUES:
        return cast(ListInstrumentsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_INSTRUMENTS_SORT_TYPE_0_VALUES!r}")

from typing import Literal, cast

ListInstrumentsIncludeItem = Literal["end-user"]

LIST_INSTRUMENTS_INCLUDE_ITEM_VALUES: set[ListInstrumentsIncludeItem] = {
    "end-user",
}


def check_list_instruments_include_item(value: str) -> ListInstrumentsIncludeItem:
    if value in LIST_INSTRUMENTS_INCLUDE_ITEM_VALUES:
        return cast(ListInstrumentsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_INSTRUMENTS_INCLUDE_ITEM_VALUES!r}")

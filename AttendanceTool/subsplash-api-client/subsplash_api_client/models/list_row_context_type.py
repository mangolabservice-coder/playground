from typing import Literal, cast

ListRowContextType = Literal["list", "media-series"]

LIST_ROW_CONTEXT_TYPE_VALUES: set[ListRowContextType] = {
    "list",
    "media-series",
}


def check_list_row_context_type(value: str) -> ListRowContextType:
    if value in LIST_ROW_CONTEXT_TYPE_VALUES:
        return cast(ListRowContextType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ROW_CONTEXT_TYPE_VALUES!r}")

from typing import Literal, cast

ListBaseType = Literal["dynamic", "standard"]

LIST_BASE_TYPE_VALUES: set[ListBaseType] = {
    "dynamic",
    "standard",
}


def check_list_base_type(value: str) -> ListBaseType:
    if value in LIST_BASE_TYPE_VALUES:
        return cast(ListBaseType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_BASE_TYPE_VALUES!r}")

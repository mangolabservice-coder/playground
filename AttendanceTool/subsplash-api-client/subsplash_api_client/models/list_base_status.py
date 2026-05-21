from typing import Literal, cast

ListBaseStatus = Literal["draft", "published", "scheduled"]

LIST_BASE_STATUS_VALUES: set[ListBaseStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_list_base_status(value: str) -> ListBaseStatus:
    if value in LIST_BASE_STATUS_VALUES:
        return cast(ListBaseStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_BASE_STATUS_VALUES!r}")

from typing import Literal, cast

GetAllLinksSortType0 = Literal["-created_at", "created_at"]

GET_ALL_LINKS_SORT_TYPE_0_VALUES: set[GetAllLinksSortType0] = {
    "-created_at",
    "created_at",
}


def check_get_all_links_sort_type_0(value: str) -> GetAllLinksSortType0:
    if value in GET_ALL_LINKS_SORT_TYPE_0_VALUES:
        return cast(GetAllLinksSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_LINKS_SORT_TYPE_0_VALUES!r}")

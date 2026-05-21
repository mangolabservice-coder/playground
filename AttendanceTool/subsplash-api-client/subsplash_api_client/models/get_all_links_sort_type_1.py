from typing import Literal, cast

GetAllLinksSortType1 = Literal["-updated_at", "updated_at"]

GET_ALL_LINKS_SORT_TYPE_1_VALUES: set[GetAllLinksSortType1] = {
    "-updated_at",
    "updated_at",
}


def check_get_all_links_sort_type_1(value: str) -> GetAllLinksSortType1:
    if value in GET_ALL_LINKS_SORT_TYPE_1_VALUES:
        return cast(GetAllLinksSortType1, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_LINKS_SORT_TYPE_1_VALUES!r}")

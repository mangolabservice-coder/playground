from typing import Literal, cast

GetAllLinksSortType2 = Literal["-title", "title"]

GET_ALL_LINKS_SORT_TYPE_2_VALUES: set[GetAllLinksSortType2] = {
    "-title",
    "title",
}


def check_get_all_links_sort_type_2(value: str) -> GetAllLinksSortType2:
    if value in GET_ALL_LINKS_SORT_TYPE_2_VALUES:
        return cast(GetAllLinksSortType2, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_LINKS_SORT_TYPE_2_VALUES!r}")

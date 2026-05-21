from typing import Literal, cast

GetAllMediaItemsSortType4 = Literal["-title", "title"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_4_VALUES: set[GetAllMediaItemsSortType4] = {
    "-title",
    "title",
}


def check_get_all_media_items_sort_type_4(value: str) -> GetAllMediaItemsSortType4:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_4_VALUES:
        return cast(GetAllMediaItemsSortType4, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_4_VALUES!r}")

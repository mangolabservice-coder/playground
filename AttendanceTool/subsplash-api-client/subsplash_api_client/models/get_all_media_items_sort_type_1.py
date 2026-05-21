from typing import Literal, cast

GetAllMediaItemsSortType1 = Literal["-created_at", "created_at"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_1_VALUES: set[GetAllMediaItemsSortType1] = {
    "-created_at",
    "created_at",
}


def check_get_all_media_items_sort_type_1(value: str) -> GetAllMediaItemsSortType1:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_1_VALUES:
        return cast(GetAllMediaItemsSortType1, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_1_VALUES!r}")

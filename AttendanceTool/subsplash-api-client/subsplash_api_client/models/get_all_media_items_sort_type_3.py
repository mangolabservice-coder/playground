from typing import Literal, cast

GetAllMediaItemsSortType3 = Literal["-position", "position"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_3_VALUES: set[GetAllMediaItemsSortType3] = {
    "-position",
    "position",
}


def check_get_all_media_items_sort_type_3(value: str) -> GetAllMediaItemsSortType3:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_3_VALUES:
        return cast(GetAllMediaItemsSortType3, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_3_VALUES!r}")

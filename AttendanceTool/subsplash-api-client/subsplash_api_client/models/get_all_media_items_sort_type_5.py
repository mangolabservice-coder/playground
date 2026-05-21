from typing import Literal, cast

GetAllMediaItemsSortType5 = Literal["-date", "date"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_5_VALUES: set[GetAllMediaItemsSortType5] = {
    "-date",
    "date",
}


def check_get_all_media_items_sort_type_5(value: str) -> GetAllMediaItemsSortType5:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_5_VALUES:
        return cast(GetAllMediaItemsSortType5, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_5_VALUES!r}")

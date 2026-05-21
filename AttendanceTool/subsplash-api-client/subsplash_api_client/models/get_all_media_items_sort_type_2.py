from typing import Literal, cast

GetAllMediaItemsSortType2 = Literal["-updated_at", "updated_at"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_2_VALUES: set[GetAllMediaItemsSortType2] = {
    "-updated_at",
    "updated_at",
}


def check_get_all_media_items_sort_type_2(value: str) -> GetAllMediaItemsSortType2:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_2_VALUES:
        return cast(GetAllMediaItemsSortType2, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_2_VALUES!r}")

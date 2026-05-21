from typing import Literal, cast

GetAllMediaItemsSortType0 = Literal["-published_at", "published_at"]

GET_ALL_MEDIA_ITEMS_SORT_TYPE_0_VALUES: set[GetAllMediaItemsSortType0] = {
    "-published_at",
    "published_at",
}


def check_get_all_media_items_sort_type_0(value: str) -> GetAllMediaItemsSortType0:
    if value in GET_ALL_MEDIA_ITEMS_SORT_TYPE_0_VALUES:
        return cast(GetAllMediaItemsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_SORT_TYPE_0_VALUES!r}")

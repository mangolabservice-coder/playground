from typing import Literal, cast

GetAllMediaItemsFilterstatus = Literal["draft", "published", "scheduled"]

GET_ALL_MEDIA_ITEMS_FILTERSTATUS_VALUES: set[GetAllMediaItemsFilterstatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_get_all_media_items_filterstatus(value: str) -> GetAllMediaItemsFilterstatus:
    if value in GET_ALL_MEDIA_ITEMS_FILTERSTATUS_VALUES:
        return cast(GetAllMediaItemsFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_FILTERSTATUS_VALUES!r}")

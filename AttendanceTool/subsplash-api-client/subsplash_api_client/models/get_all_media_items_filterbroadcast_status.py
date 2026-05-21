from typing import Literal, cast

GetAllMediaItemsFilterbroadcastStatus = Literal["ended", "live", "never-happened", "on-demand", "scheduled"]

GET_ALL_MEDIA_ITEMS_FILTERBROADCAST_STATUS_VALUES: set[GetAllMediaItemsFilterbroadcastStatus] = {
    "ended",
    "live",
    "never-happened",
    "on-demand",
    "scheduled",
}


def check_get_all_media_items_filterbroadcast_status(value: str) -> GetAllMediaItemsFilterbroadcastStatus:
    if value in GET_ALL_MEDIA_ITEMS_FILTERBROADCAST_STATUS_VALUES:
        return cast(GetAllMediaItemsFilterbroadcastStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_FILTERBROADCAST_STATUS_VALUES!r}"
    )

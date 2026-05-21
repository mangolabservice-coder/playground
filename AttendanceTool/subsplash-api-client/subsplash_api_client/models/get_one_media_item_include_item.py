from typing import Literal, cast

GetOneMediaItemIncludeItem = Literal["audio", "broadcast", "document", "images", "live-template", "video"]

GET_ONE_MEDIA_ITEM_INCLUDE_ITEM_VALUES: set[GetOneMediaItemIncludeItem] = {
    "audio",
    "broadcast",
    "document",
    "images",
    "live-template",
    "video",
}


def check_get_one_media_item_include_item(value: str) -> GetOneMediaItemIncludeItem:
    if value in GET_ONE_MEDIA_ITEM_INCLUDE_ITEM_VALUES:
        return cast(GetOneMediaItemIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_MEDIA_ITEM_INCLUDE_ITEM_VALUES!r}")

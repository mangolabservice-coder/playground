from typing import Literal, cast

GetAllMediaItemsIncludeItem = Literal["audio", "broadcast", "document", "images", "live-template", "video"]

GET_ALL_MEDIA_ITEMS_INCLUDE_ITEM_VALUES: set[GetAllMediaItemsIncludeItem] = {
    "audio",
    "broadcast",
    "document",
    "images",
    "live-template",
    "video",
}


def check_get_all_media_items_include_item(value: str) -> GetAllMediaItemsIncludeItem:
    if value in GET_ALL_MEDIA_ITEMS_INCLUDE_ITEM_VALUES:
        return cast(GetAllMediaItemsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_INCLUDE_ITEM_VALUES!r}")

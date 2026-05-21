from typing import Literal, cast

UpdateMediaItemIncludeItem = Literal["audio", "broadcast", "document", "images", "live-template", "video"]

UPDATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES: set[UpdateMediaItemIncludeItem] = {
    "audio",
    "broadcast",
    "document",
    "images",
    "live-template",
    "video",
}


def check_update_media_item_include_item(value: str) -> UpdateMediaItemIncludeItem:
    if value in UPDATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES:
        return cast(UpdateMediaItemIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES!r}")

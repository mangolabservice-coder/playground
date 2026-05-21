from typing import Literal, cast

CreateMediaItemIncludeItem = Literal["audio", "broadcast", "document", "images", "live-template", "video"]

CREATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES: set[CreateMediaItemIncludeItem] = {
    "audio",
    "broadcast",
    "document",
    "images",
    "live-template",
    "video",
}


def check_create_media_item_include_item(value: str) -> CreateMediaItemIncludeItem:
    if value in CREATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES:
        return cast(CreateMediaItemIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_MEDIA_ITEM_INCLUDE_ITEM_VALUES!r}")

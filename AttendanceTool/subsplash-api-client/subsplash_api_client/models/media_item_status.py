from typing import Literal, cast

MediaItemStatus = Literal["draft", "published", "scheduled"]

MEDIA_ITEM_STATUS_VALUES: set[MediaItemStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_media_item_status(value: str) -> MediaItemStatus:
    if value in MEDIA_ITEM_STATUS_VALUES:
        return cast(MediaItemStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEDIA_ITEM_STATUS_VALUES!r}")

from typing import Literal, cast

MediaSeriesStatus = Literal["draft", "published", "scheduled"]

MEDIA_SERIES_STATUS_VALUES: set[MediaSeriesStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_media_series_status(value: str) -> MediaSeriesStatus:
    if value in MEDIA_SERIES_STATUS_VALUES:
        return cast(MediaSeriesStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEDIA_SERIES_STATUS_VALUES!r}")

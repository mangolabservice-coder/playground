from typing import Literal, cast

MediaSeriesDisplayType = Literal["dates", "part numbers", "thumbnails", "title only"]

MEDIA_SERIES_DISPLAY_TYPE_VALUES: set[MediaSeriesDisplayType] = {
    "dates",
    "part numbers",
    "thumbnails",
    "title only",
}


def check_media_series_display_type(value: str) -> MediaSeriesDisplayType:
    if value in MEDIA_SERIES_DISPLAY_TYPE_VALUES:
        return cast(MediaSeriesDisplayType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEDIA_SERIES_DISPLAY_TYPE_VALUES!r}")

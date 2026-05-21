from typing import Literal, cast

UpdateMediaSeriesInclude = Literal["end-user-access-roles", "images"]

UPDATE_MEDIA_SERIES_INCLUDE_VALUES: set[UpdateMediaSeriesInclude] = {
    "end-user-access-roles",
    "images",
}


def check_update_media_series_include(value: str) -> UpdateMediaSeriesInclude:
    if value in UPDATE_MEDIA_SERIES_INCLUDE_VALUES:
        return cast(UpdateMediaSeriesInclude, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_MEDIA_SERIES_INCLUDE_VALUES!r}")

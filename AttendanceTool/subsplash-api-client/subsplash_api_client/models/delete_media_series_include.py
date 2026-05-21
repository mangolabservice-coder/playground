from typing import Literal, cast

DeleteMediaSeriesInclude = Literal["end-user-access-roles", "images"]

DELETE_MEDIA_SERIES_INCLUDE_VALUES: set[DeleteMediaSeriesInclude] = {
    "end-user-access-roles",
    "images",
}


def check_delete_media_series_include(value: str) -> DeleteMediaSeriesInclude:
    if value in DELETE_MEDIA_SERIES_INCLUDE_VALUES:
        return cast(DeleteMediaSeriesInclude, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_MEDIA_SERIES_INCLUDE_VALUES!r}")

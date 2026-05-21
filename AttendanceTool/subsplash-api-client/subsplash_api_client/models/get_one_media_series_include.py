from typing import Literal, cast

GetOneMediaSeriesInclude = Literal["end-user-access-roles", "images"]

GET_ONE_MEDIA_SERIES_INCLUDE_VALUES: set[GetOneMediaSeriesInclude] = {
    "end-user-access-roles",
    "images",
}


def check_get_one_media_series_include(value: str) -> GetOneMediaSeriesInclude:
    if value in GET_ONE_MEDIA_SERIES_INCLUDE_VALUES:
        return cast(GetOneMediaSeriesInclude, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_MEDIA_SERIES_INCLUDE_VALUES!r}")

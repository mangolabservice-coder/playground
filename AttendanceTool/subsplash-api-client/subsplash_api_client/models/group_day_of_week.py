from typing import Literal, cast

GroupDayOfWeek = Literal["FR", "MO", "SA", "SU", "TH", "TU", "WE"]

GROUP_DAY_OF_WEEK_VALUES: set[GroupDayOfWeek] = {
    "FR",
    "MO",
    "SA",
    "SU",
    "TH",
    "TU",
    "WE",
}


def check_group_day_of_week(value: str) -> GroupDayOfWeek:
    if value in GROUP_DAY_OF_WEEK_VALUES:
        return cast(GroupDayOfWeek, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GROUP_DAY_OF_WEEK_VALUES!r}")

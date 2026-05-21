from typing import Literal, cast

CalendarStatus = Literal["draft", "published", "scheduled"]

CALENDAR_STATUS_VALUES: set[CalendarStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_calendar_status(value: str) -> CalendarStatus:
    if value in CALENDAR_STATUS_VALUES:
        return cast(CalendarStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CALENDAR_STATUS_VALUES!r}")

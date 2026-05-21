from typing import Literal, cast

CalendarDomain = Literal["general", "group"]

CALENDAR_DOMAIN_VALUES: set[CalendarDomain] = {
    "general",
    "group",
}


def check_calendar_domain(value: str) -> CalendarDomain:
    if value in CALENDAR_DOMAIN_VALUES:
        return cast(CalendarDomain, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CALENDAR_DOMAIN_VALUES!r}")

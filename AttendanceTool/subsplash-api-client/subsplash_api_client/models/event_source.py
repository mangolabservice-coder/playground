from typing import Literal, cast

EventSource = Literal["ical", "repeating", "standard"]

EVENT_SOURCE_VALUES: set[EventSource] = {
    "ical",
    "repeating",
    "standard",
}


def check_event_source(value: str) -> EventSource:
    if value in EVENT_SOURCE_VALUES:
        return cast(EventSource, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_SOURCE_VALUES!r}")

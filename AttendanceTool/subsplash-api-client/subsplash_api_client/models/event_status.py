from typing import Literal, cast

EventStatus = Literal["draft", "published", "scheduled"]

EVENT_STATUS_VALUES: set[EventStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_event_status(value: str) -> EventStatus:
    if value in EVENT_STATUS_VALUES:
        return cast(EventStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_STATUS_VALUES!r}")

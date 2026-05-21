from typing import Literal, cast

EventVisibility = Literal["dashboard", "public"]

EVENT_VISIBILITY_VALUES: set[EventVisibility] = {
    "dashboard",
    "public",
}


def check_event_visibility(value: str) -> EventVisibility:
    if value in EVENT_VISIBILITY_VALUES:
        return cast(EventVisibility, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_VISIBILITY_VALUES!r}")

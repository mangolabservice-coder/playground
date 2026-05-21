from typing import Literal, cast

EventDomain = Literal["general", "group"]

EVENT_DOMAIN_VALUES: set[EventDomain] = {
    "general",
    "group",
}


def check_event_domain(value: str) -> EventDomain:
    if value in EVENT_DOMAIN_VALUES:
        return cast(EventDomain, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_DOMAIN_VALUES!r}")

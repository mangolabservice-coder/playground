from typing import Literal, cast

CreatedSource = Literal[
    "app",
    "check_in",
    "donations",
    "event_payment",
    "event_registration",
    "fluro",
    "forms",
    "guest_giving",
    "import",
    "live_chat",
    "live_syndication",
    "messaging",
    "payment_form",
    "people_dashboard",
    "player",
    "schedule",
    "unknown",
    "workflows",
]

CREATED_SOURCE_VALUES: set[CreatedSource] = {
    "app",
    "check_in",
    "donations",
    "event_payment",
    "event_registration",
    "fluro",
    "forms",
    "guest_giving",
    "import",
    "live_chat",
    "live_syndication",
    "messaging",
    "payment_form",
    "people_dashboard",
    "player",
    "schedule",
    "unknown",
    "workflows",
}


def check_created_source(value: str) -> CreatedSource:
    if value in CREATED_SOURCE_VALUES:
        return cast(CreatedSource, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATED_SOURCE_VALUES!r}")

from typing import Literal, cast

CampusState = Literal["published", "unpublished"]

CAMPUS_STATE_VALUES: set[CampusState] = {
    "published",
    "unpublished",
}


def check_campus_state(value: str) -> CampusState:
    if value in CAMPUS_STATE_VALUES:
        return cast(CampusState, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPUS_STATE_VALUES!r}")

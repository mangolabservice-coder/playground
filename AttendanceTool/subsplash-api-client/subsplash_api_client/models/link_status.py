from typing import Literal, cast

LinkStatus = Literal["draft", "published", "scheduled"]

LINK_STATUS_VALUES: set[LinkStatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_link_status(value: str) -> LinkStatus:
    if value in LINK_STATUS_VALUES:
        return cast(LinkStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LINK_STATUS_VALUES!r}")

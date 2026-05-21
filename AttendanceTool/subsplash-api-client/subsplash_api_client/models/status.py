from typing import Literal, cast

Status = Literal["active", "archived", "fraud", "gdpr", "merged"]

STATUS_VALUES: set[Status] = {
    "active",
    "archived",
    "fraud",
    "gdpr",
    "merged",
}


def check_status(value: str) -> Status:
    if value in STATUS_VALUES:
        return cast(Status, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_VALUES!r}")

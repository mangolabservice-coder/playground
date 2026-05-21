from typing import Literal, cast

MaritalStatus = Literal["divorced", "married", "separated", "single", "widowed"]

MARITAL_STATUS_VALUES: set[MaritalStatus] = {
    "divorced",
    "married",
    "separated",
    "single",
    "widowed",
}


def check_marital_status(value: str) -> MaritalStatus:
    if value in MARITAL_STATUS_VALUES:
        return cast(MaritalStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MARITAL_STATUS_VALUES!r}")

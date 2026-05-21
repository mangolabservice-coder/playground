from typing import Literal, cast

HouseholdStatus = Literal["active", "archived", "draft"]

HOUSEHOLD_STATUS_VALUES: set[HouseholdStatus] = {
    "active",
    "archived",
    "draft",
}


def check_household_status(value: str) -> HouseholdStatus:
    if value in HOUSEHOLD_STATUS_VALUES:
        return cast(HouseholdStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HOUSEHOLD_STATUS_VALUES!r}")

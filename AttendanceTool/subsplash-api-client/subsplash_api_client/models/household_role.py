from typing import Literal, cast

HouseholdRole = Literal["child", "guardian", "other", "parent", "unknown"]

HOUSEHOLD_ROLE_VALUES: set[HouseholdRole] = {
    "child",
    "guardian",
    "other",
    "parent",
    "unknown",
}


def check_household_role(value: str) -> HouseholdRole:
    if value in HOUSEHOLD_ROLE_VALUES:
        return cast(HouseholdRole, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HOUSEHOLD_ROLE_VALUES!r}")

from typing import Literal, cast

GroupFrequency = Literal["daily", "every_other_week", "monthly", "weekly"]

GROUP_FREQUENCY_VALUES: set[GroupFrequency] = {
    "daily",
    "every_other_week",
    "monthly",
    "weekly",
}


def check_group_frequency(value: str) -> GroupFrequency:
    if value in GROUP_FREQUENCY_VALUES:
        return cast(GroupFrequency, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GROUP_FREQUENCY_VALUES!r}")

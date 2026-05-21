from typing import Literal, cast

ProfileStatus = Literal["active", "archived", "fraud", "gdpr", "merged"]

PROFILE_STATUS_VALUES: set[ProfileStatus] = {
    "active",
    "archived",
    "fraud",
    "gdpr",
    "merged",
}


def check_profile_status(value: str) -> ProfileStatus:
    if value in PROFILE_STATUS_VALUES:
        return cast(ProfileStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROFILE_STATUS_VALUES!r}")

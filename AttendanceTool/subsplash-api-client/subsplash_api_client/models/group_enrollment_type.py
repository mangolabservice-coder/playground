from typing import Literal, cast

GroupEnrollmentType = Literal["closed", "open", "request_to_join"]

GROUP_ENROLLMENT_TYPE_VALUES: set[GroupEnrollmentType] = {
    "closed",
    "open",
    "request_to_join",
}


def check_group_enrollment_type(value: str) -> GroupEnrollmentType:
    if value in GROUP_ENROLLMENT_TYPE_VALUES:
        return cast(GroupEnrollmentType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GROUP_ENROLLMENT_TYPE_VALUES!r}")

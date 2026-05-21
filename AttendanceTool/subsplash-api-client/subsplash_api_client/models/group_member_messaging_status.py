from typing import Literal, cast

GroupMemberMessagingStatus = Literal["active", "banned", "error", "invited"]

GROUP_MEMBER_MESSAGING_STATUS_VALUES: set[GroupMemberMessagingStatus] = {
    "active",
    "banned",
    "error",
    "invited",
}


def check_group_member_messaging_status(value: str) -> GroupMemberMessagingStatus:
    if value in GROUP_MEMBER_MESSAGING_STATUS_VALUES:
        return cast(GroupMemberMessagingStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GROUP_MEMBER_MESSAGING_STATUS_VALUES!r}")

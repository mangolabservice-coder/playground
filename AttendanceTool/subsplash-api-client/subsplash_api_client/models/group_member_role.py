from typing import Literal, cast

GroupMemberRole = Literal["manager", "member"]

GROUP_MEMBER_ROLE_VALUES: set[GroupMemberRole] = {
    "manager",
    "member",
}


def check_group_member_role(value: str) -> GroupMemberRole:
    if value in GROUP_MEMBER_ROLE_VALUES:
        return cast(GroupMemberRole, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GROUP_MEMBER_ROLE_VALUES!r}")

from typing import Literal, cast

UpdateGroupIncludeType0 = Literal["group-members", "group-members.end-user", "image", "type"]

UPDATE_GROUP_INCLUDE_TYPE_0_VALUES: set[UpdateGroupIncludeType0] = {
    "group-members",
    "group-members.end-user",
    "image",
    "type",
}


def check_update_group_include_type_0(value: str) -> UpdateGroupIncludeType0:
    if value in UPDATE_GROUP_INCLUDE_TYPE_0_VALUES:
        return cast(UpdateGroupIncludeType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_GROUP_INCLUDE_TYPE_0_VALUES!r}")

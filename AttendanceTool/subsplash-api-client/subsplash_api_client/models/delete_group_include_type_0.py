from typing import Literal, cast

DeleteGroupIncludeType0 = Literal["group-members", "group-members.end-user", "image", "type"]

DELETE_GROUP_INCLUDE_TYPE_0_VALUES: set[DeleteGroupIncludeType0] = {
    "group-members",
    "group-members.end-user",
    "image",
    "type",
}


def check_delete_group_include_type_0(value: str) -> DeleteGroupIncludeType0:
    if value in DELETE_GROUP_INCLUDE_TYPE_0_VALUES:
        return cast(DeleteGroupIncludeType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_GROUP_INCLUDE_TYPE_0_VALUES!r}")

from typing import Literal, cast

GetOneGroupIncludeType0 = Literal["group-members", "group-members.end-user", "image", "type"]

GET_ONE_GROUP_INCLUDE_TYPE_0_VALUES: set[GetOneGroupIncludeType0] = {
    "group-members",
    "group-members.end-user",
    "image",
    "type",
}


def check_get_one_group_include_type_0(value: str) -> GetOneGroupIncludeType0:
    if value in GET_ONE_GROUP_INCLUDE_TYPE_0_VALUES:
        return cast(GetOneGroupIncludeType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_GROUP_INCLUDE_TYPE_0_VALUES!r}")

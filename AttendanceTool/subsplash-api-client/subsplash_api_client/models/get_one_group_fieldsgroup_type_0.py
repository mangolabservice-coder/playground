from typing import Literal, cast

GetOneGroupFieldsgroupType0 = Literal["member_count"]

GET_ONE_GROUP_FIELDSGROUP_TYPE_0_VALUES: set[GetOneGroupFieldsgroupType0] = {
    "member_count",
}


def check_get_one_group_fieldsgroup_type_0(value: str) -> GetOneGroupFieldsgroupType0:
    if value in GET_ONE_GROUP_FIELDSGROUP_TYPE_0_VALUES:
        return cast(GetOneGroupFieldsgroupType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_GROUP_FIELDSGROUP_TYPE_0_VALUES!r}")

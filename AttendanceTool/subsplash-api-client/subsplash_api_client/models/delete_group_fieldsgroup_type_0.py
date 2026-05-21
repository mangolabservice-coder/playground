from typing import Literal, cast

DeleteGroupFieldsgroupType0 = Literal["member_count"]

DELETE_GROUP_FIELDSGROUP_TYPE_0_VALUES: set[DeleteGroupFieldsgroupType0] = {
    "member_count",
}


def check_delete_group_fieldsgroup_type_0(value: str) -> DeleteGroupFieldsgroupType0:
    if value in DELETE_GROUP_FIELDSGROUP_TYPE_0_VALUES:
        return cast(DeleteGroupFieldsgroupType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_GROUP_FIELDSGROUP_TYPE_0_VALUES!r}")

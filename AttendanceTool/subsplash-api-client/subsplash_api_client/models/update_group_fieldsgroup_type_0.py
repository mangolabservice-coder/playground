from typing import Literal, cast

UpdateGroupFieldsgroupType0 = Literal["member_count"]

UPDATE_GROUP_FIELDSGROUP_TYPE_0_VALUES: set[UpdateGroupFieldsgroupType0] = {
    "member_count",
}


def check_update_group_fieldsgroup_type_0(value: str) -> UpdateGroupFieldsgroupType0:
    if value in UPDATE_GROUP_FIELDSGROUP_TYPE_0_VALUES:
        return cast(UpdateGroupFieldsgroupType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_GROUP_FIELDSGROUP_TYPE_0_VALUES!r}")

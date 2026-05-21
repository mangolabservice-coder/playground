from typing import Literal, cast

ListProfilesSortType0 = Literal[
    "-created_at",
    "-email",
    "-first_name",
    "-id",
    "-last_name",
    "-updated_at",
    "created_at",
    "email",
    "first_name",
    "id",
    "last_name",
    "updated_at",
]

LIST_PROFILES_SORT_TYPE_0_VALUES: set[ListProfilesSortType0] = {
    "-created_at",
    "-email",
    "-first_name",
    "-id",
    "-last_name",
    "-updated_at",
    "created_at",
    "email",
    "first_name",
    "id",
    "last_name",
    "updated_at",
}


def check_list_profiles_sort_type_0(value: str) -> ListProfilesSortType0:
    if value in LIST_PROFILES_SORT_TYPE_0_VALUES:
        return cast(ListProfilesSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PROFILES_SORT_TYPE_0_VALUES!r}")

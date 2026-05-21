from typing import Literal, cast

PeopleListType = Literal["static"]

PEOPLE_LIST_TYPE_VALUES: set[PeopleListType] = {
    "static",
}


def check_people_list_type(value: str) -> PeopleListType:
    if value in PEOPLE_LIST_TYPE_VALUES:
        return cast(PeopleListType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PEOPLE_LIST_TYPE_VALUES!r}")

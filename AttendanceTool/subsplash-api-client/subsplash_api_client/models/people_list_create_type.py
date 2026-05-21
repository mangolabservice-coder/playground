from typing import Literal, cast

PeopleListCreateType = Literal["static"]

PEOPLE_LIST_CREATE_TYPE_VALUES: set[PeopleListCreateType] = {
    "static",
}


def check_people_list_create_type(value: str) -> PeopleListCreateType:
    if value in PEOPLE_LIST_CREATE_TYPE_VALUES:
        return cast(PeopleListCreateType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PEOPLE_LIST_CREATE_TYPE_VALUES!r}")

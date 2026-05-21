from typing import Literal, cast

ListHouseholdsFilterstatus = Literal["*", "active", "archived", "gdpr", "merged"]

LIST_HOUSEHOLDS_FILTERSTATUS_VALUES: set[ListHouseholdsFilterstatus] = {
    "*",
    "active",
    "archived",
    "gdpr",
    "merged",
}


def check_list_households_filterstatus(value: str) -> ListHouseholdsFilterstatus:
    if value in LIST_HOUSEHOLDS_FILTERSTATUS_VALUES:
        return cast(ListHouseholdsFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_HOUSEHOLDS_FILTERSTATUS_VALUES!r}")

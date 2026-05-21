from typing import Literal, cast

ListProfilesFilterstatus = Literal["*", "active", "archived", "gdpr", "merged"]

LIST_PROFILES_FILTERSTATUS_VALUES: set[ListProfilesFilterstatus] = {
    "*",
    "active",
    "archived",
    "gdpr",
    "merged",
}


def check_list_profiles_filterstatus(value: str) -> ListProfilesFilterstatus:
    if value in LIST_PROFILES_FILTERSTATUS_VALUES:
        return cast(ListProfilesFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PROFILES_FILTERSTATUS_VALUES!r}")

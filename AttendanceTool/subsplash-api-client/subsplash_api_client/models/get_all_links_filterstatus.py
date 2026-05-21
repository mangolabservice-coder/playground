from typing import Literal, cast

GetAllLinksFilterstatus = Literal["draft", "published", "scheduled"]

GET_ALL_LINKS_FILTERSTATUS_VALUES: set[GetAllLinksFilterstatus] = {
    "draft",
    "published",
    "scheduled",
}


def check_get_all_links_filterstatus(value: str) -> GetAllLinksFilterstatus:
    if value in GET_ALL_LINKS_FILTERSTATUS_VALUES:
        return cast(GetAllLinksFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_LINKS_FILTERSTATUS_VALUES!r}")

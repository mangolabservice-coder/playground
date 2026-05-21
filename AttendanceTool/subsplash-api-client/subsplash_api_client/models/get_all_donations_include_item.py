from typing import Literal, cast

GetAllDonationsIncludeItem = Literal["campuses", "funds", "profile"]

GET_ALL_DONATIONS_INCLUDE_ITEM_VALUES: set[GetAllDonationsIncludeItem] = {
    "campuses",
    "funds",
    "profile",
}


def check_get_all_donations_include_item(value: str) -> GetAllDonationsIncludeItem:
    if value in GET_ALL_DONATIONS_INCLUDE_ITEM_VALUES:
        return cast(GetAllDonationsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_INCLUDE_ITEM_VALUES!r}")

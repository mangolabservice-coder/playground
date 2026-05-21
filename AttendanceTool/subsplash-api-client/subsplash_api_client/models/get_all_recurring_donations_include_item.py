from typing import Literal, cast

GetAllRecurringDonationsIncludeItem = Literal["campuses", "funds", "profile"]

GET_ALL_RECURRING_DONATIONS_INCLUDE_ITEM_VALUES: set[GetAllRecurringDonationsIncludeItem] = {
    "campuses",
    "funds",
    "profile",
}


def check_get_all_recurring_donations_include_item(value: str) -> GetAllRecurringDonationsIncludeItem:
    if value in GET_ALL_RECURRING_DONATIONS_INCLUDE_ITEM_VALUES:
        return cast(GetAllRecurringDonationsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_RECURRING_DONATIONS_INCLUDE_ITEM_VALUES!r}")

from typing import Literal, cast

GetOneRecurringDonationIncludeItem = Literal["campuses", "funds", "profile"]

GET_ONE_RECURRING_DONATION_INCLUDE_ITEM_VALUES: set[GetOneRecurringDonationIncludeItem] = {
    "campuses",
    "funds",
    "profile",
}


def check_get_one_recurring_donation_include_item(value: str) -> GetOneRecurringDonationIncludeItem:
    if value in GET_ONE_RECURRING_DONATION_INCLUDE_ITEM_VALUES:
        return cast(GetOneRecurringDonationIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_RECURRING_DONATION_INCLUDE_ITEM_VALUES!r}")

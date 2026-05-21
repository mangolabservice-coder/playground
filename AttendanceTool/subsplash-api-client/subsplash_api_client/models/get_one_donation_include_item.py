from typing import Literal, cast

GetOneDonationIncludeItem = Literal["adjustments", "campuses", "funds", "instrument", "profile"]

GET_ONE_DONATION_INCLUDE_ITEM_VALUES: set[GetOneDonationIncludeItem] = {
    "adjustments",
    "campuses",
    "funds",
    "instrument",
    "profile",
}


def check_get_one_donation_include_item(value: str) -> GetOneDonationIncludeItem:
    if value in GET_ONE_DONATION_INCLUDE_ITEM_VALUES:
        return cast(GetOneDonationIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_DONATION_INCLUDE_ITEM_VALUES!r}")

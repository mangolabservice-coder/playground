from typing import Literal, cast

GetAllDonationTerminalsIncludeItem = Literal["unpublished-campuses", "unpublished-funds"]

GET_ALL_DONATION_TERMINALS_INCLUDE_ITEM_VALUES: set[GetAllDonationTerminalsIncludeItem] = {
    "unpublished-campuses",
    "unpublished-funds",
}


def check_get_all_donation_terminals_include_item(value: str) -> GetAllDonationTerminalsIncludeItem:
    if value in GET_ALL_DONATION_TERMINALS_INCLUDE_ITEM_VALUES:
        return cast(GetAllDonationTerminalsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATION_TERMINALS_INCLUDE_ITEM_VALUES!r}")

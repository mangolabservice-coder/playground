from typing import Literal, cast

GetAllPledgesIncludeItem = Literal["campaigns", "campaigns.funds", "given", "profiles"]

GET_ALL_PLEDGES_INCLUDE_ITEM_VALUES: set[GetAllPledgesIncludeItem] = {
    "campaigns",
    "campaigns.funds",
    "given",
    "profiles",
}


def check_get_all_pledges_include_item(value: str) -> GetAllPledgesIncludeItem:
    if value in GET_ALL_PLEDGES_INCLUDE_ITEM_VALUES:
        return cast(GetAllPledgesIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_PLEDGES_INCLUDE_ITEM_VALUES!r}")

from typing import Literal, cast

GetAllCampaignsIncludeItem = Literal["funds"]

GET_ALL_CAMPAIGNS_INCLUDE_ITEM_VALUES: set[GetAllCampaignsIncludeItem] = {
    "funds",
}


def check_get_all_campaigns_include_item(value: str) -> GetAllCampaignsIncludeItem:
    if value in GET_ALL_CAMPAIGNS_INCLUDE_ITEM_VALUES:
        return cast(GetAllCampaignsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_CAMPAIGNS_INCLUDE_ITEM_VALUES!r}")

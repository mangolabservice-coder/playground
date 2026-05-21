from typing import Literal, cast

GetOneCampaignIncludeItem = Literal["fund"]

GET_ONE_CAMPAIGN_INCLUDE_ITEM_VALUES: set[GetOneCampaignIncludeItem] = {
    "fund",
}


def check_get_one_campaign_include_item(value: str) -> GetOneCampaignIncludeItem:
    if value in GET_ONE_CAMPAIGN_INCLUDE_ITEM_VALUES:
        return cast(GetOneCampaignIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_CAMPAIGN_INCLUDE_ITEM_VALUES!r}")

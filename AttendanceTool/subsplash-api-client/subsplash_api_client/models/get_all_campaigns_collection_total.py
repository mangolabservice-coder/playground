from typing import Literal, cast

GetAllCampaignsCollectionTotal = Literal["include", "omit"]

GET_ALL_CAMPAIGNS_COLLECTION_TOTAL_VALUES: set[GetAllCampaignsCollectionTotal] = {
    "include",
    "omit",
}


def check_get_all_campaigns_collection_total(value: str) -> GetAllCampaignsCollectionTotal:
    if value in GET_ALL_CAMPAIGNS_COLLECTION_TOTAL_VALUES:
        return cast(GetAllCampaignsCollectionTotal, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_CAMPAIGNS_COLLECTION_TOTAL_VALUES!r}")

from typing import Literal, cast

GetAllCampaignsFilterstate = Literal["active", "done", "draft", "scheduled"]

GET_ALL_CAMPAIGNS_FILTERSTATE_VALUES: set[GetAllCampaignsFilterstate] = {
    "active",
    "done",
    "draft",
    "scheduled",
}


def check_get_all_campaigns_filterstate(value: str) -> GetAllCampaignsFilterstate:
    if value in GET_ALL_CAMPAIGNS_FILTERSTATE_VALUES:
        return cast(GetAllCampaignsFilterstate, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_CAMPAIGNS_FILTERSTATE_VALUES!r}")

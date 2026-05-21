from typing import Literal, cast

GetAllCampaignsSortType0 = Literal[
    "-created_at", "-end_date", "-start_date", "-updated_at", "created_at", "end_date", "start_date", "updated_at"
]

GET_ALL_CAMPAIGNS_SORT_TYPE_0_VALUES: set[GetAllCampaignsSortType0] = {
    "-created_at",
    "-end_date",
    "-start_date",
    "-updated_at",
    "created_at",
    "end_date",
    "start_date",
    "updated_at",
}


def check_get_all_campaigns_sort_type_0(value: str) -> GetAllCampaignsSortType0:
    if value in GET_ALL_CAMPAIGNS_SORT_TYPE_0_VALUES:
        return cast(GetAllCampaignsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_CAMPAIGNS_SORT_TYPE_0_VALUES!r}")

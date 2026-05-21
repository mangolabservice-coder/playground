from typing import Literal, cast

GetOneCampaignContributionsAccept = Literal["application/hal+json", "text/csv"]

GET_ONE_CAMPAIGN_CONTRIBUTIONS_ACCEPT_VALUES: set[GetOneCampaignContributionsAccept] = {
    "application/hal+json",
    "text/csv",
}


def check_get_one_campaign_contributions_accept(value: str) -> GetOneCampaignContributionsAccept:
    if value in GET_ONE_CAMPAIGN_CONTRIBUTIONS_ACCEPT_VALUES:
        return cast(GetOneCampaignContributionsAccept, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_CAMPAIGN_CONTRIBUTIONS_ACCEPT_VALUES!r}")

from typing import Literal, cast

LatestMembershipStatusChangeStatus = Literal["former_attender", "member", "newcomer", "regular_attender", "visitor"]

LATEST_MEMBERSHIP_STATUS_CHANGE_STATUS_VALUES: set[LatestMembershipStatusChangeStatus] = {
    "former_attender",
    "member",
    "newcomer",
    "regular_attender",
    "visitor",
}


def check_latest_membership_status_change_status(value: str) -> LatestMembershipStatusChangeStatus:
    if value in LATEST_MEMBERSHIP_STATUS_CHANGE_STATUS_VALUES:
        return cast(LatestMembershipStatusChangeStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LATEST_MEMBERSHIP_STATUS_CHANGE_STATUS_VALUES!r}")

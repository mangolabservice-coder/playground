from typing import Literal, cast

GetOneRecurringDonationFilterstatus = Literal["active", "canceled", "failed"]

GET_ONE_RECURRING_DONATION_FILTERSTATUS_VALUES: set[GetOneRecurringDonationFilterstatus] = {
    "active",
    "canceled",
    "failed",
}


def check_get_one_recurring_donation_filterstatus(value: str) -> GetOneRecurringDonationFilterstatus:
    if value in GET_ONE_RECURRING_DONATION_FILTERSTATUS_VALUES:
        return cast(GetOneRecurringDonationFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_RECURRING_DONATION_FILTERSTATUS_VALUES!r}")

from typing import Literal, cast

GetAllRecurringDonationsFilterstatus = Literal["active", "canceled", "failed"]

GET_ALL_RECURRING_DONATIONS_FILTERSTATUS_VALUES: set[GetAllRecurringDonationsFilterstatus] = {
    "active",
    "canceled",
    "failed",
}


def check_get_all_recurring_donations_filterstatus(value: str) -> GetAllRecurringDonationsFilterstatus:
    if value in GET_ALL_RECURRING_DONATIONS_FILTERSTATUS_VALUES:
        return cast(GetAllRecurringDonationsFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_RECURRING_DONATIONS_FILTERSTATUS_VALUES!r}")

from typing import Literal, cast

GetAllRecurringDonationsAccept = Literal["application/hal+json", "text/csv"]

GET_ALL_RECURRING_DONATIONS_ACCEPT_VALUES: set[GetAllRecurringDonationsAccept] = {
    "application/hal+json",
    "text/csv",
}


def check_get_all_recurring_donations_accept(value: str) -> GetAllRecurringDonationsAccept:
    if value in GET_ALL_RECURRING_DONATIONS_ACCEPT_VALUES:
        return cast(GetAllRecurringDonationsAccept, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_RECURRING_DONATIONS_ACCEPT_VALUES!r}")

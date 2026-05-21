from typing import Literal, cast

GetAllDonationsAccept = Literal["application/hal+json", "text/csv"]

GET_ALL_DONATIONS_ACCEPT_VALUES: set[GetAllDonationsAccept] = {
    "application/hal+json",
    "text/csv",
}


def check_get_all_donations_accept(value: str) -> GetAllDonationsAccept:
    if value in GET_ALL_DONATIONS_ACCEPT_VALUES:
        return cast(GetAllDonationsAccept, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_ACCEPT_VALUES!r}")

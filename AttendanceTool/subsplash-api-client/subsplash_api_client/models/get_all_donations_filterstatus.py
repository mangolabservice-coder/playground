from typing import Literal, cast

GetAllDonationsFilterstatus = Literal[
    "batched", "deleted", "disputed", "failed", "paid", "pending", "refunded", "transfer pending", "transfer_pending"
]

GET_ALL_DONATIONS_FILTERSTATUS_VALUES: set[GetAllDonationsFilterstatus] = {
    "batched",
    "deleted",
    "disputed",
    "failed",
    "paid",
    "pending",
    "refunded",
    "transfer pending",
    "transfer_pending",
}


def check_get_all_donations_filterstatus(value: str) -> GetAllDonationsFilterstatus:
    if value in GET_ALL_DONATIONS_FILTERSTATUS_VALUES:
        return cast(GetAllDonationsFilterstatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_FILTERSTATUS_VALUES!r}")

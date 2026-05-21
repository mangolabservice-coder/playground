from typing import Literal, cast

DonationResponseStatus = Literal[
    "batched", "deleted", "disputed", "failed", "paid", "partial refund", "pending", "refunded", "transfer pending"
]

DONATION_RESPONSE_STATUS_VALUES: set[DonationResponseStatus] = {
    "batched",
    "deleted",
    "disputed",
    "failed",
    "paid",
    "partial refund",
    "pending",
    "refunded",
    "transfer pending",
}


def check_donation_response_status(value: str) -> DonationResponseStatus:
    if value in DONATION_RESPONSE_STATUS_VALUES:
        return cast(DonationResponseStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DONATION_RESPONSE_STATUS_VALUES!r}")

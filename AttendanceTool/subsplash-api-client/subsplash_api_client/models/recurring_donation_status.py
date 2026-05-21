from typing import Literal, cast

RecurringDonationStatus = Literal["active", "canceled", "failed"]

RECURRING_DONATION_STATUS_VALUES: set[RecurringDonationStatus] = {
    "active",
    "canceled",
    "failed",
}


def check_recurring_donation_status(value: str) -> RecurringDonationStatus:
    if value in RECURRING_DONATION_STATUS_VALUES:
        return cast(RecurringDonationStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECURRING_DONATION_STATUS_VALUES!r}")

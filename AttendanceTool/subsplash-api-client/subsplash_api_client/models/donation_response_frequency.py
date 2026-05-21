from typing import Literal, cast

DonationResponseFrequency = Literal["one_time", "recurring"]

DONATION_RESPONSE_FREQUENCY_VALUES: set[DonationResponseFrequency] = {
    "one_time",
    "recurring",
}


def check_donation_response_frequency(value: str) -> DonationResponseFrequency:
    if value in DONATION_RESPONSE_FREQUENCY_VALUES:
        return cast(DonationResponseFrequency, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DONATION_RESPONSE_FREQUENCY_VALUES!r}")

from typing import Literal, cast

PaymentAccountRatesTier = Literal["giving_only", "standard"]

PAYMENT_ACCOUNT_RATES_TIER_VALUES: set[PaymentAccountRatesTier] = {
    "giving_only",
    "standard",
}


def check_payment_account_rates_tier(value: str) -> PaymentAccountRatesTier:
    if value in PAYMENT_ACCOUNT_RATES_TIER_VALUES:
        return cast(PaymentAccountRatesTier, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_RATES_TIER_VALUES!r}")

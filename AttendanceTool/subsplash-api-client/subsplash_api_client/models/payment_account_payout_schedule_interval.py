from typing import Literal, cast

PaymentAccountPayoutScheduleInterval = Literal["daily", "manual", "monthly", "weekly"]

PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_INTERVAL_VALUES: set[PaymentAccountPayoutScheduleInterval] = {
    "daily",
    "manual",
    "monthly",
    "weekly",
}


def check_payment_account_payout_schedule_interval(value: str) -> PaymentAccountPayoutScheduleInterval:
    if value in PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_INTERVAL_VALUES:
        return cast(PaymentAccountPayoutScheduleInterval, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_INTERVAL_VALUES!r}")

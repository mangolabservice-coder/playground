from typing import Literal, cast

PaymentAccountPayoutScheduleWeeklyAnchor = Literal[
    "friday", "monday", "saturday", "sunday", "thursday", "tuesday", "wednesday"
]

PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_WEEKLY_ANCHOR_VALUES: set[PaymentAccountPayoutScheduleWeeklyAnchor] = {
    "friday",
    "monday",
    "saturday",
    "sunday",
    "thursday",
    "tuesday",
    "wednesday",
}


def check_payment_account_payout_schedule_weekly_anchor(value: str) -> PaymentAccountPayoutScheduleWeeklyAnchor:
    if value in PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_WEEKLY_ANCHOR_VALUES:
        return cast(PaymentAccountPayoutScheduleWeeklyAnchor, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_PAYOUT_SCHEDULE_WEEKLY_ANCHOR_VALUES!r}"
    )

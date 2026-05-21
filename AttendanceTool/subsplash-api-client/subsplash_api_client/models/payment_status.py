from typing import Literal, cast

PaymentStatus = Literal["disputed", "failure", "partial refund", "pending", "refunded", "success", "transfer pending"]

PAYMENT_STATUS_VALUES: set[PaymentStatus] = {
    "disputed",
    "failure",
    "partial refund",
    "pending",
    "refunded",
    "success",
    "transfer pending",
}


def check_payment_status(value: str) -> PaymentStatus:
    if value in PAYMENT_STATUS_VALUES:
        return cast(PaymentStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_STATUS_VALUES!r}")

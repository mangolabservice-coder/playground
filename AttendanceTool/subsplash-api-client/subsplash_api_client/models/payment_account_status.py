from typing import Literal, cast

PaymentAccountStatus = Literal["active", "disabled", "pending", "unknown"]

PAYMENT_ACCOUNT_STATUS_VALUES: set[PaymentAccountStatus] = {
    "active",
    "disabled",
    "pending",
    "unknown",
}


def check_payment_account_status(value: str) -> PaymentAccountStatus:
    if value in PAYMENT_ACCOUNT_STATUS_VALUES:
        return cast(PaymentAccountStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_STATUS_VALUES!r}")

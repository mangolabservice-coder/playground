from typing import Literal, cast

PaymentState = Literal[
    "achAccountClosed",
    "achAccountFrozen",
    "achAccountRestricted",
    "achInsufficientFunds",
    "achInvalidAccountNumber",
    "achInvalidCurrency",
    "achNoAccount",
    "achNotAuthorized",
    "achPending",
    "achSubmitted",
    "achSuccess",
    "authorized",
    "batched",
    "chargedBack",
    "declined",
    "error",
    "preSubmit",
    "successfullyRepresented",
]

PAYMENT_STATE_VALUES: set[PaymentState] = {
    "achAccountClosed",
    "achAccountFrozen",
    "achAccountRestricted",
    "achInsufficientFunds",
    "achInvalidAccountNumber",
    "achInvalidCurrency",
    "achNoAccount",
    "achNotAuthorized",
    "achPending",
    "achSubmitted",
    "achSuccess",
    "authorized",
    "batched",
    "chargedBack",
    "declined",
    "error",
    "preSubmit",
    "successfullyRepresented",
}


def check_payment_state(value: str) -> PaymentState:
    if value in PAYMENT_STATE_VALUES:
        return cast(PaymentState, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_STATE_VALUES!r}")

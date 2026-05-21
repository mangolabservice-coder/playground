from typing import Literal, cast

PaymentAmountCurrency = Literal["CAD", "USD"]

PAYMENT_AMOUNT_CURRENCY_VALUES: set[PaymentAmountCurrency] = {
    "CAD",
    "USD",
}


def check_payment_amount_currency(value: str) -> PaymentAmountCurrency:
    if value in PAYMENT_AMOUNT_CURRENCY_VALUES:
        return cast(PaymentAmountCurrency, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_AMOUNT_CURRENCY_VALUES!r}")

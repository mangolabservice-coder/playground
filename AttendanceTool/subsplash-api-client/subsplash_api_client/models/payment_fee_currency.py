from typing import Literal, cast

PaymentFeeCurrency = Literal["CAD", "USD"]

PAYMENT_FEE_CURRENCY_VALUES: set[PaymentFeeCurrency] = {
    "CAD",
    "USD",
}


def check_payment_fee_currency(value: str) -> PaymentFeeCurrency:
    if value in PAYMENT_FEE_CURRENCY_VALUES:
        return cast(PaymentFeeCurrency, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_FEE_CURRENCY_VALUES!r}")

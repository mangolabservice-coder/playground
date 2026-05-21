from typing import Literal, cast

PaymentInstrumentType = Literal[
    "ACH", "American Express", "Card", "Cash", "Check", "Diners Club", "Discover", "JCB", "MasterCard", "Other", "Visa"
]

PAYMENT_INSTRUMENT_TYPE_VALUES: set[PaymentInstrumentType] = {
    "ACH",
    "American Express",
    "Card",
    "Cash",
    "Check",
    "Diners Club",
    "Discover",
    "JCB",
    "MasterCard",
    "Other",
    "Visa",
}


def check_payment_instrument_type(value: str) -> PaymentInstrumentType:
    if value in PAYMENT_INSTRUMENT_TYPE_VALUES:
        return cast(PaymentInstrumentType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_INSTRUMENT_TYPE_VALUES!r}")

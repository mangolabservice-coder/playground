from typing import Literal, cast

PaymentAccountInstrumentSupportItem = Literal["ACH", "American Express", "Discover", "JCB", "MasterCard", "Visa"]

PAYMENT_ACCOUNT_INSTRUMENT_SUPPORT_ITEM_VALUES: set[PaymentAccountInstrumentSupportItem] = {
    "ACH",
    "American Express",
    "Discover",
    "JCB",
    "MasterCard",
    "Visa",
}


def check_payment_account_instrument_support_item(value: str) -> PaymentAccountInstrumentSupportItem:
    if value in PAYMENT_ACCOUNT_INSTRUMENT_SUPPORT_ITEM_VALUES:
        return cast(PaymentAccountInstrumentSupportItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_INSTRUMENT_SUPPORT_ITEM_VALUES!r}")

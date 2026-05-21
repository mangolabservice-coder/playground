from typing import Literal, cast

PaymentAccountCardFundSupportItem = Literal["credit", "debit", "prepaid", "unknown"]

PAYMENT_ACCOUNT_CARD_FUND_SUPPORT_ITEM_VALUES: set[PaymentAccountCardFundSupportItem] = {
    "credit",
    "debit",
    "prepaid",
    "unknown",
}


def check_payment_account_card_fund_support_item(value: str) -> PaymentAccountCardFundSupportItem:
    if value in PAYMENT_ACCOUNT_CARD_FUND_SUPPORT_ITEM_VALUES:
        return cast(PaymentAccountCardFundSupportItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_ACCOUNT_CARD_FUND_SUPPORT_ITEM_VALUES!r}")

from typing import Literal, cast

GetOnePaymentInclude = Literal[
    "donation",
    "end-user",
    "end-user.profiles",
    "form-response",
    "form-response.form",
    "instrument",
    "payout",
    "profile",
    "refunds",
    "refunds.issued-by",
    "remote-deposit-item",
    "submission",
    "submission.payment-form",
]

GET_ONE_PAYMENT_INCLUDE_VALUES: set[GetOnePaymentInclude] = {
    "donation",
    "end-user",
    "end-user.profiles",
    "form-response",
    "form-response.form",
    "instrument",
    "payout",
    "profile",
    "refunds",
    "refunds.issued-by",
    "remote-deposit-item",
    "submission",
    "submission.payment-form",
}


def check_get_one_payment_include(value: str) -> GetOnePaymentInclude:
    if value in GET_ONE_PAYMENT_INCLUDE_VALUES:
        return cast(GetOnePaymentInclude, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_PAYMENT_INCLUDE_VALUES!r}")

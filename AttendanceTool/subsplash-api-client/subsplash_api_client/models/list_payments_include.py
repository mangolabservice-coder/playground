from typing import Literal, cast

ListPaymentsInclude = Literal[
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

LIST_PAYMENTS_INCLUDE_VALUES: set[ListPaymentsInclude] = {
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


def check_list_payments_include(value: str) -> ListPaymentsInclude:
    if value in LIST_PAYMENTS_INCLUDE_VALUES:
        return cast(ListPaymentsInclude, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_INCLUDE_VALUES!r}")

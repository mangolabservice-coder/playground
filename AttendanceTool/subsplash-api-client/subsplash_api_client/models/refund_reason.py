from typing import Literal, cast

RefundReason = Literal["duplicate", "fraudulent", "requested_by_customer"]

REFUND_REASON_VALUES: set[RefundReason] = {
    "duplicate",
    "fraudulent",
    "requested_by_customer",
}


def check_refund_reason(value: str) -> RefundReason:
    if value in REFUND_REASON_VALUES:
        return cast(RefundReason, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REFUND_REASON_VALUES!r}")

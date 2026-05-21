from typing import Literal, cast

FundUpdateRequestState = Literal["archived", "published", "unpublished"]

FUND_UPDATE_REQUEST_STATE_VALUES: set[FundUpdateRequestState] = {
    "archived",
    "published",
    "unpublished",
}


def check_fund_update_request_state(value: str) -> FundUpdateRequestState:
    if value in FUND_UPDATE_REQUEST_STATE_VALUES:
        return cast(FundUpdateRequestState, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FUND_UPDATE_REQUEST_STATE_VALUES!r}")

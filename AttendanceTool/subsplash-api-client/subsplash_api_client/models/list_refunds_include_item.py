from typing import Literal, cast

ListRefundsIncludeItem = Literal["issued-by", "organization", "payment", "payout"]

LIST_REFUNDS_INCLUDE_ITEM_VALUES: set[ListRefundsIncludeItem] = {
    "issued-by",
    "organization",
    "payment",
    "payout",
}


def check_list_refunds_include_item(value: str) -> ListRefundsIncludeItem:
    if value in LIST_REFUNDS_INCLUDE_ITEM_VALUES:
        return cast(ListRefundsIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_REFUNDS_INCLUDE_ITEM_VALUES!r}")

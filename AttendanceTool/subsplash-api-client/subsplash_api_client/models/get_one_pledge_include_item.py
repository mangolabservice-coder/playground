from typing import Literal, cast

GetOnePledgeIncludeItem = Literal["given", "profile"]

GET_ONE_PLEDGE_INCLUDE_ITEM_VALUES: set[GetOnePledgeIncludeItem] = {
    "given",
    "profile",
}


def check_get_one_pledge_include_item(value: str) -> GetOnePledgeIncludeItem:
    if value in GET_ONE_PLEDGE_INCLUDE_ITEM_VALUES:
        return cast(GetOnePledgeIncludeItem, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ONE_PLEDGE_INCLUDE_ITEM_VALUES!r}")

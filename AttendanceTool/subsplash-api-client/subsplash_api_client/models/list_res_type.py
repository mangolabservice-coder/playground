from typing import Literal, cast

ListResType = Literal["dynamic", "standard"]

LIST_RES_TYPE_VALUES: set[ListResType] = {
    "dynamic",
    "standard",
}


def check_list_res_type(value: str) -> ListResType:
    if value in LIST_RES_TYPE_VALUES:
        return cast(ListResType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_RES_TYPE_VALUES!r}")

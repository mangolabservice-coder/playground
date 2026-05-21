from typing import Literal, cast

GetAllDonationsFilterfrequencyType0 = Literal["one-time", "recurring"]

GET_ALL_DONATIONS_FILTERFREQUENCY_TYPE_0_VALUES: set[GetAllDonationsFilterfrequencyType0] = {
    "one-time",
    "recurring",
}


def check_get_all_donations_filterfrequency_type_0(value: str) -> GetAllDonationsFilterfrequencyType0:
    if value in GET_ALL_DONATIONS_FILTERFREQUENCY_TYPE_0_VALUES:
        return cast(GetAllDonationsFilterfrequencyType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_FILTERFREQUENCY_TYPE_0_VALUES!r}")

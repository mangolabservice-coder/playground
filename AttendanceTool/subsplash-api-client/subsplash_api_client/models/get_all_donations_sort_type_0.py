from typing import Literal, cast

GetAllDonationsSortType0 = Literal[
    "-amount",
    "-auth_date",
    "-created_at",
    "-id",
    "-sequence_number",
    "-updated_at",
    "amount",
    "auth_date",
    "created_at",
    "id",
    "sequence_number",
    "updated_at",
]

GET_ALL_DONATIONS_SORT_TYPE_0_VALUES: set[GetAllDonationsSortType0] = {
    "-amount",
    "-auth_date",
    "-created_at",
    "-id",
    "-sequence_number",
    "-updated_at",
    "amount",
    "auth_date",
    "created_at",
    "id",
    "sequence_number",
    "updated_at",
}


def check_get_all_donations_sort_type_0(value: str) -> GetAllDonationsSortType0:
    if value in GET_ALL_DONATIONS_SORT_TYPE_0_VALUES:
        return cast(GetAllDonationsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_SORT_TYPE_0_VALUES!r}")

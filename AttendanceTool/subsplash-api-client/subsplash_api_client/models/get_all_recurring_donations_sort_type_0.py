from typing import Literal, cast

GetAllRecurringDonationsSortType0 = Literal[
    "-amount",
    "-created_at",
    "-id",
    "-last_processed_at",
    "-next_process_at",
    "-updated_at",
    "amount",
    "created_at",
    "id",
    "last_processed_at",
    "next_process_at",
    "updated_at",
]

GET_ALL_RECURRING_DONATIONS_SORT_TYPE_0_VALUES: set[GetAllRecurringDonationsSortType0] = {
    "-amount",
    "-created_at",
    "-id",
    "-last_processed_at",
    "-next_process_at",
    "-updated_at",
    "amount",
    "created_at",
    "id",
    "last_processed_at",
    "next_process_at",
    "updated_at",
}


def check_get_all_recurring_donations_sort_type_0(value: str) -> GetAllRecurringDonationsSortType0:
    if value in GET_ALL_RECURRING_DONATIONS_SORT_TYPE_0_VALUES:
        return cast(GetAllRecurringDonationsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_RECURRING_DONATIONS_SORT_TYPE_0_VALUES!r}")

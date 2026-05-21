from typing import Literal, cast

GetAllDonationsCollectionTotal = Literal["include"]

GET_ALL_DONATIONS_COLLECTION_TOTAL_VALUES: set[GetAllDonationsCollectionTotal] = {
    "include",
}


def check_get_all_donations_collection_total(value: str) -> GetAllDonationsCollectionTotal:
    if value in GET_ALL_DONATIONS_COLLECTION_TOTAL_VALUES:
        return cast(GetAllDonationsCollectionTotal, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_COLLECTION_TOTAL_VALUES!r}")

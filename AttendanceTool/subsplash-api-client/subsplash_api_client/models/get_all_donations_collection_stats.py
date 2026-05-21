from typing import Literal, cast

GetAllDonationsCollectionStats = Literal["include"]

GET_ALL_DONATIONS_COLLECTION_STATS_VALUES: set[GetAllDonationsCollectionStats] = {
    "include",
}


def check_get_all_donations_collection_stats(value: str) -> GetAllDonationsCollectionStats:
    if value in GET_ALL_DONATIONS_COLLECTION_STATS_VALUES:
        return cast(GetAllDonationsCollectionStats, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_COLLECTION_STATS_VALUES!r}")

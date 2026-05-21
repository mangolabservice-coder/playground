from typing import Literal, cast

ListBaseSortType = Literal[
    "alphabetical", "newest", "newest_date", "oldest", "oldest_date", "position", "reverse_alphabetical"
]

LIST_BASE_SORT_TYPE_VALUES: set[ListBaseSortType] = {
    "alphabetical",
    "newest",
    "newest_date",
    "oldest",
    "oldest_date",
    "position",
    "reverse_alphabetical",
}


def check_list_base_sort_type(value: str) -> ListBaseSortType:
    if value in LIST_BASE_SORT_TYPE_VALUES:
        return cast(ListBaseSortType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_BASE_SORT_TYPE_VALUES!r}")

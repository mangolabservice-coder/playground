from typing import Literal, cast

GetAllTopicsSortType0 = Literal["-created_at", "created_at"]

GET_ALL_TOPICS_SORT_TYPE_0_VALUES: set[GetAllTopicsSortType0] = {
    "-created_at",
    "created_at",
}


def check_get_all_topics_sort_type_0(value: str) -> GetAllTopicsSortType0:
    if value in GET_ALL_TOPICS_SORT_TYPE_0_VALUES:
        return cast(GetAllTopicsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_TOPICS_SORT_TYPE_0_VALUES!r}")

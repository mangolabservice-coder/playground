from typing import Literal, cast

GetAllTopicsSortType1 = Literal["-deactivated_at", "deactivated_at"]

GET_ALL_TOPICS_SORT_TYPE_1_VALUES: set[GetAllTopicsSortType1] = {
    "-deactivated_at",
    "deactivated_at",
}


def check_get_all_topics_sort_type_1(value: str) -> GetAllTopicsSortType1:
    if value in GET_ALL_TOPICS_SORT_TYPE_1_VALUES:
        return cast(GetAllTopicsSortType1, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_TOPICS_SORT_TYPE_1_VALUES!r}")

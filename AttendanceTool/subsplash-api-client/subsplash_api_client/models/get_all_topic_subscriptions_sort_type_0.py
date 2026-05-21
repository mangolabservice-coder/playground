from typing import Literal, cast

GetAllTopicSubscriptionsSortType0 = Literal["-created_at", "created_at"]

GET_ALL_TOPIC_SUBSCRIPTIONS_SORT_TYPE_0_VALUES: set[GetAllTopicSubscriptionsSortType0] = {
    "-created_at",
    "created_at",
}


def check_get_all_topic_subscriptions_sort_type_0(value: str) -> GetAllTopicSubscriptionsSortType0:
    if value in GET_ALL_TOPIC_SUBSCRIPTIONS_SORT_TYPE_0_VALUES:
        return cast(GetAllTopicSubscriptionsSortType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_TOPIC_SUBSCRIPTIONS_SORT_TYPE_0_VALUES!r}")

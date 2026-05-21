from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.topic_subscription import TopicSubscription


T = TypeVar("T", bound="GetAllTopicSubscriptionsResponse200Embedded")


@_attrs_define
class GetAllTopicSubscriptionsResponse200Embedded:
    """
    Attributes:
        topic_subscriptions (list[TopicSubscription] | Unset):
    """

    topic_subscriptions: list[TopicSubscription] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        topic_subscriptions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.topic_subscriptions, Unset):
            topic_subscriptions = []
            for topic_subscriptions_item_data in self.topic_subscriptions:
                topic_subscriptions_item = topic_subscriptions_item_data.to_dict()
                topic_subscriptions.append(topic_subscriptions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if topic_subscriptions is not UNSET:
            field_dict["topic-subscriptions"] = topic_subscriptions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topic_subscription import TopicSubscription

        d = dict(src_dict)
        _topic_subscriptions = d.pop("topic-subscriptions", UNSET)
        topic_subscriptions: list[TopicSubscription] | Unset = UNSET
        if _topic_subscriptions is not UNSET:
            topic_subscriptions = []
            for topic_subscriptions_item_data in _topic_subscriptions:
                topic_subscriptions_item = TopicSubscription.from_dict(topic_subscriptions_item_data)

                topic_subscriptions.append(topic_subscriptions_item)

        get_all_topic_subscriptions_response_200_embedded = cls(
            topic_subscriptions=topic_subscriptions,
        )

        get_all_topic_subscriptions_response_200_embedded.additional_properties = d
        return get_all_topic_subscriptions_response_200_embedded

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

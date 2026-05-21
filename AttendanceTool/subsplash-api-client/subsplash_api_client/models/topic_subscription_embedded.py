from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.platform_endpoint import PlatformEndpoint
    from ..models.topic import Topic


T = TypeVar("T", bound="TopicSubscriptionEmbedded")


@_attrs_define
class TopicSubscriptionEmbedded:
    """Embedded properties of topic subscription.

    Attributes:
        platform_endpoint (PlatformEndpoint | Unset): A Platform Endpoint represents the device end of a communication
            channel used for push notifications.
        topic (Topic | Unset): A Topic represents a group of users that is used with push notifications.
    """

    platform_endpoint: PlatformEndpoint | Unset = UNSET
    topic: Topic | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform_endpoint: dict[str, Any] | Unset = UNSET
        if not isinstance(self.platform_endpoint, Unset):
            platform_endpoint = self.platform_endpoint.to_dict()

        topic: dict[str, Any] | Unset = UNSET
        if not isinstance(self.topic, Unset):
            topic = self.topic.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if platform_endpoint is not UNSET:
            field_dict["platform-endpoint"] = platform_endpoint
        if topic is not UNSET:
            field_dict["topic"] = topic

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.platform_endpoint import PlatformEndpoint
        from ..models.topic import Topic

        d = dict(src_dict)
        _platform_endpoint = d.pop("platform-endpoint", UNSET)
        platform_endpoint: PlatformEndpoint | Unset
        if isinstance(_platform_endpoint, Unset):
            platform_endpoint = UNSET
        else:
            platform_endpoint = PlatformEndpoint.from_dict(_platform_endpoint)

        _topic = d.pop("topic", UNSET)
        topic: Topic | Unset
        if isinstance(_topic, Unset):
            topic = UNSET
        else:
            topic = Topic.from_dict(_topic)

        topic_subscription_embedded = cls(
            platform_endpoint=platform_endpoint,
            topic=topic,
        )

        topic_subscription_embedded.additional_properties = d
        return topic_subscription_embedded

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

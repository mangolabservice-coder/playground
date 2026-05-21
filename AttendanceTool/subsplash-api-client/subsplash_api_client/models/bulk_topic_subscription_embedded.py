from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_user import ExternalUser
    from ..models.topic import Topic


T = TypeVar("T", bound="BulkTopicSubscriptionEmbedded")


@_attrs_define
class BulkTopicSubscriptionEmbedded:
    """Embedded properties of topic subscription.

    Attributes:
        external_user (ExternalUser | Unset): Describes a user external to the Subsplash system using a user id known by
            an external system (auth provider) and the id of the
            external auth provider. Note this object allows multiple external user ids as long as they are from the same
            auth provider.
        topic (Topic | Unset): A Topic represents a group of users that is used with push notifications.
    """

    external_user: ExternalUser | Unset = UNSET
    topic: Topic | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.external_user, Unset):
            external_user = self.external_user.to_dict()

        topic: dict[str, Any] | Unset = UNSET
        if not isinstance(self.topic, Unset):
            topic = self.topic.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if external_user is not UNSET:
            field_dict["external-user"] = external_user
        if topic is not UNSET:
            field_dict["topic"] = topic

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_user import ExternalUser
        from ..models.topic import Topic

        d = dict(src_dict)
        _external_user = d.pop("external-user", UNSET)
        external_user: ExternalUser | Unset
        if isinstance(_external_user, Unset):
            external_user = UNSET
        else:
            external_user = ExternalUser.from_dict(_external_user)

        _topic = d.pop("topic", UNSET)
        topic: Topic | Unset
        if isinstance(_topic, Unset):
            topic = UNSET
        else:
            topic = Topic.from_dict(_topic)

        bulk_topic_subscription_embedded = cls(
            external_user=external_user,
            topic=topic,
        )

        bulk_topic_subscription_embedded.additional_properties = d
        return bulk_topic_subscription_embedded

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

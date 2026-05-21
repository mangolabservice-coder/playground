from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attachment import Attachment
    from ..models.notification_embedded_external_user import NotificationEmbeddedExternalUser
    from ..models.topic import Topic


T = TypeVar("T", bound="NotificationEmbedded")


@_attrs_define
class NotificationEmbedded:
    """Embedded properties of the notification. Note when sending a notification to an `external-user`, `topic` is not
    allowed.

        Attributes:
            attachments (list[Attachment] | Unset):
            external_user (NotificationEmbeddedExternalUser | Unset):
            topics (list[Topic] | Unset):
    """

    attachments: list[Attachment] | Unset = UNSET
    external_user: NotificationEmbeddedExternalUser | Unset = UNSET
    topics: list[Topic] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        external_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.external_user, Unset):
            external_user = self.external_user.to_dict()

        topics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.topics, Unset):
            topics = []
            for topics_item_data in self.topics:
                topics_item = topics_item_data.to_dict()
                topics.append(topics_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if external_user is not UNSET:
            field_dict["external-user"] = external_user
        if topics is not UNSET:
            field_dict["topics"] = topics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attachment import Attachment
        from ..models.notification_embedded_external_user import NotificationEmbeddedExternalUser
        from ..models.topic import Topic

        d = dict(src_dict)
        _attachments = d.pop("attachments", UNSET)
        attachments: list[Attachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = Attachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        _external_user = d.pop("external-user", UNSET)
        external_user: NotificationEmbeddedExternalUser | Unset
        if isinstance(_external_user, Unset):
            external_user = UNSET
        else:
            external_user = NotificationEmbeddedExternalUser.from_dict(_external_user)

        _topics = d.pop("topics", UNSET)
        topics: list[Topic] | Unset = UNSET
        if _topics is not UNSET:
            topics = []
            for topics_item_data in _topics:
                topics_item = Topic.from_dict(topics_item_data)

                topics.append(topics_item)

        notification_embedded = cls(
            attachments=attachments,
            external_user=external_user,
            topics=topics,
        )

        notification_embedded.additional_properties = d
        return notification_embedded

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

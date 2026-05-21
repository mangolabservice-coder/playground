from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.self_link_public import SelfLinkPublic
    from ..models.topic_embedded import TopicEmbedded


T = TypeVar("T", bound="Topic")


@_attrs_define
class Topic:
    """A Topic represents a group of users that is used with push notifications.

    Attributes:
        field_embedded (TopicEmbedded | Unset): Embedded properties of the topic
        field_links (SelfLinkPublic | Unset):
        app_key (str | Unset): Six character app code
        aws_sns_topic_arn (str | Unset): Topic Amazon Resource Name
        created_at (datetime.datetime | Unset): Moment when the topic was created
        deactivated_at (datetime.datetime | Unset): Moment when the topic was deactivated
        deleted_at (datetime.datetime | Unset): Moment when the topic was deleted
        id (UUID | Unset): Unique identifier of topic object
        is_general (bool | Unset): Indicates whether the topic is general (vs specific)
        is_private (bool | Unset): Indicates whether the topic private (vs public)
        num_subscribers (int | Unset): The number of subscriptions on this topic
        title (str | Unset): The title of the topic
        updated_at (datetime.datetime | Unset): Moment when the topic was updated
    """

    field_embedded: TopicEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    app_key: str | Unset = UNSET
    aws_sns_topic_arn: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deactivated_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    is_general: bool | Unset = UNSET
    is_private: bool | Unset = UNSET
    num_subscribers: int | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        app_key = self.app_key

        aws_sns_topic_arn = self.aws_sns_topic_arn

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deactivated_at: str | Unset = UNSET
        if not isinstance(self.deactivated_at, Unset):
            deactivated_at = self.deactivated_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        is_general = self.is_general

        is_private = self.is_private

        num_subscribers = self.num_subscribers

        title = self.title

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if aws_sns_topic_arn is not UNSET:
            field_dict["aws_sns_topic_arn"] = aws_sns_topic_arn
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deactivated_at is not UNSET:
            field_dict["deactivated_at"] = deactivated_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if id is not UNSET:
            field_dict["id"] = id
        if is_general is not UNSET:
            field_dict["is_general"] = is_general
        if is_private is not UNSET:
            field_dict["is_private"] = is_private
        if num_subscribers is not UNSET:
            field_dict["num_subscribers"] = num_subscribers
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.self_link_public import SelfLinkPublic
        from ..models.topic_embedded import TopicEmbedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: TopicEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = TopicEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        aws_sns_topic_arn = d.pop("aws_sns_topic_arn", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _deactivated_at = d.pop("deactivated_at", UNSET)
        deactivated_at: datetime.datetime | Unset
        if isinstance(_deactivated_at, Unset):
            deactivated_at = UNSET
        else:
            deactivated_at = isoparse(_deactivated_at)

        _deleted_at = d.pop("deleted_at", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = isoparse(_deleted_at)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        is_general = d.pop("is_general", UNSET)

        is_private = d.pop("is_private", UNSET)

        num_subscribers = d.pop("num_subscribers", UNSET)

        title = d.pop("title", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        topic = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            aws_sns_topic_arn=aws_sns_topic_arn,
            created_at=created_at,
            deactivated_at=deactivated_at,
            deleted_at=deleted_at,
            id=id,
            is_general=is_general,
            is_private=is_private,
            num_subscribers=num_subscribers,
            title=title,
            updated_at=updated_at,
        )

        topic.additional_properties = d
        return topic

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

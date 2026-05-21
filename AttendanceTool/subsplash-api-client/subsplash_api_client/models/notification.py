from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_status import NotificationStatus, check_notification_status
from ..models.notification_type import NotificationType, check_notification_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_embedded import NotificationEmbedded
    from ..models.self_link_public import SelfLinkPublic


T = TypeVar("T", bound="Notification")


@_attrs_define
class Notification:
    """Notification is a representation of a push notification.

    Attributes:
        field_embedded (NotificationEmbedded | Unset): Embedded properties of the notification. Note when sending a
            notification to an `external-user`, `topic` is not allowed.
        field_links (SelfLinkPublic | Unset):
        additional_description (str | Unset): Text that is displayed in the notification detail view in the app.
        app_key (str | Unset): Six character app code.
        body (str | Unset): Text that is displayed in the notification on the lock screen, Notification Center, and
            inbox in the app.
        created_at (datetime.datetime | Unset): Moment when the notification was created.
        deleted_at (datetime.datetime | Unset): Moment when the notification was deleted.
        displayed_count (int | Unset): Number of devices that displayed this notification.
        id (UUID | Unset): Unique identifier of notification object.
        is_live_stream_integrated (bool | Unset): Whether the notification is integrated into a live stream.
        minutes_before_published (int | Unset): Represents how many minutes before a livestream starts should the
            notification be sent.
        opened_count (int | Unset): Number of devices that opened this notification.
        pending_at (datetime.datetime | Unset): Moment when notification was marked as pending by the push agent.
        published_at (datetime.datetime | Unset): Moment when notification will be sent by the push agent.
        received_count (int | Unset): Number of devices that received this notification.
        send_err_msg (str | Unset): The error that occurred when sending the notification
        sent (bool | Unset): Represents whether a message has been sent.
        sent_at (datetime.datetime | Unset): Moment when notification was sent as recorded by the push agent.
        sent_count (int | Unset): Number of devices this notification was sent to.
        sns_message_ids (list[str] | Unset): Unique identifiers assigned to the published message in SNS.
        status (NotificationStatus | Unset): Computed property based on the notifications `published_at`, `pending_at`,
            `sent_at`, and `deleted_at` properties.
        subtitle (str | Unset): Subtitle of a notification.
        title (str | Unset): Title of a notification that is displayed and bolded at the top of the notification on the
            lock screen and in the Notification Center.
        type_ (NotificationType | Unset): The Notification type for any special handling of the notification when
            sending, when unspecified a notification is handled normally.
        updated_at (datetime.datetime | Unset): Moment when the notification was updated.
    """

    field_embedded: NotificationEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    additional_description: str | Unset = UNSET
    app_key: str | Unset = UNSET
    body: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    displayed_count: int | Unset = UNSET
    id: UUID | Unset = UNSET
    is_live_stream_integrated: bool | Unset = UNSET
    minutes_before_published: int | Unset = UNSET
    opened_count: int | Unset = UNSET
    pending_at: datetime.datetime | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    received_count: int | Unset = UNSET
    send_err_msg: str | Unset = UNSET
    sent: bool | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET
    sent_count: int | Unset = UNSET
    sns_message_ids: list[str] | Unset = UNSET
    status: NotificationStatus | Unset = UNSET
    subtitle: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: NotificationType | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        additional_description = self.additional_description

        app_key = self.app_key

        body = self.body

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        displayed_count = self.displayed_count

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        is_live_stream_integrated = self.is_live_stream_integrated

        minutes_before_published = self.minutes_before_published

        opened_count = self.opened_count

        pending_at: str | Unset = UNSET
        if not isinstance(self.pending_at, Unset):
            pending_at = self.pending_at.isoformat()

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        received_count = self.received_count

        send_err_msg = self.send_err_msg

        sent = self.sent

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        sent_count = self.sent_count

        sns_message_ids: list[str] | Unset = UNSET
        if not isinstance(self.sns_message_ids, Unset):
            sns_message_ids = self.sns_message_ids

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        title = self.title

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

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
        if additional_description is not UNSET:
            field_dict["additional_description"] = additional_description
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if body is not UNSET:
            field_dict["body"] = body
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if displayed_count is not UNSET:
            field_dict["displayed_count"] = displayed_count
        if id is not UNSET:
            field_dict["id"] = id
        if is_live_stream_integrated is not UNSET:
            field_dict["is_live_stream_integrated"] = is_live_stream_integrated
        if minutes_before_published is not UNSET:
            field_dict["minutes_before_published"] = minutes_before_published
        if opened_count is not UNSET:
            field_dict["opened_count"] = opened_count
        if pending_at is not UNSET:
            field_dict["pending_at"] = pending_at
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if received_count is not UNSET:
            field_dict["received_count"] = received_count
        if send_err_msg is not UNSET:
            field_dict["send_err_msg"] = send_err_msg
        if sent is not UNSET:
            field_dict["sent"] = sent
        if sent_at is not UNSET:
            field_dict["sent_at"] = sent_at
        if sent_count is not UNSET:
            field_dict["sent_count"] = sent_count
        if sns_message_ids is not UNSET:
            field_dict["sns_message_ids"] = sns_message_ids
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if title is not UNSET:
            field_dict["title"] = title
        if type_ is not UNSET:
            field_dict["type"] = type_
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_embedded import NotificationEmbedded
        from ..models.self_link_public import SelfLinkPublic

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: NotificationEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = NotificationEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        additional_description = d.pop("additional_description", UNSET)

        app_key = d.pop("app_key", UNSET)

        body = d.pop("body", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _deleted_at = d.pop("deleted_at", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = isoparse(_deleted_at)

        displayed_count = d.pop("displayed_count", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        is_live_stream_integrated = d.pop("is_live_stream_integrated", UNSET)

        minutes_before_published = d.pop("minutes_before_published", UNSET)

        opened_count = d.pop("opened_count", UNSET)

        _pending_at = d.pop("pending_at", UNSET)
        pending_at: datetime.datetime | Unset
        if isinstance(_pending_at, Unset):
            pending_at = UNSET
        else:
            pending_at = isoparse(_pending_at)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        received_count = d.pop("received_count", UNSET)

        send_err_msg = d.pop("send_err_msg", UNSET)

        sent = d.pop("sent", UNSET)

        _sent_at = d.pop("sent_at", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at, Unset):
            sent_at = UNSET
        else:
            sent_at = isoparse(_sent_at)

        sent_count = d.pop("sent_count", UNSET)

        sns_message_ids = cast(list[str], d.pop("sns_message_ids", UNSET))

        _status = d.pop("status", UNSET)
        status: NotificationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_notification_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        title = d.pop("title", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: NotificationType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_notification_type(_type_)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        notification = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            additional_description=additional_description,
            app_key=app_key,
            body=body,
            created_at=created_at,
            deleted_at=deleted_at,
            displayed_count=displayed_count,
            id=id,
            is_live_stream_integrated=is_live_stream_integrated,
            minutes_before_published=minutes_before_published,
            opened_count=opened_count,
            pending_at=pending_at,
            published_at=published_at,
            received_count=received_count,
            send_err_msg=send_err_msg,
            sent=sent,
            sent_at=sent_at,
            sent_count=sent_count,
            sns_message_ids=sns_message_ids,
            status=status,
            subtitle=subtitle,
            title=title,
            type_=type_,
            updated_at=updated_at,
        )

        notification.additional_properties = d
        return notification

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

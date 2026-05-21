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
    from ..models.link_embedded import LinkEmbedded
    from ..models.self_link_public import SelfLinkPublic


T = TypeVar("T", bound="AttachmentEmbeddedLink")


@_attrs_define
class AttachmentEmbeddedLink:
    """
    Attributes:
        field_embedded (LinkEmbedded | Unset):
        field_links (SelfLinkPublic | Unset):
        app_key (str | Unset): Six character app code.
        created_at (datetime.datetime | Unset): Moment when the pages link was created
        deleted_at (datetime.datetime | Unset): Moment when the pages link was deleted
        destination_url (str | Unset): The destination url of the pages link
        id (UUID | Unset): Unique identifier of pages link object
        published_at (datetime.datetime | Unset): The date and time the pages link was published
        short_code (str | Unset): Short unique identifier of the pages link
        status (str | Unset): The status of the pages link
        subtitle (str | Unset): The subtitle of the pages link
        title (str | Unset): The title of the pages link
        type_ (str | Unset): The type of the pages link
        updated_at (datetime.datetime | Unset): Moment when the pages link was updated
    """

    field_embedded: LinkEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    app_key: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    destination_url: str | Unset = UNSET
    id: UUID | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    short_code: str | Unset = UNSET
    status: str | Unset = UNSET
    subtitle: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: str | Unset = UNSET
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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        destination_url = self.destination_url

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        short_code = self.short_code

        status = self.status

        subtitle = self.subtitle

        title = self.title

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
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if destination_url is not UNSET:
            field_dict["destination_url"] = destination_url
        if id is not UNSET:
            field_dict["id"] = id
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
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
        from ..models.link_embedded import LinkEmbedded
        from ..models.self_link_public import SelfLinkPublic

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: LinkEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = LinkEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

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

        destination_url = d.pop("destination_url", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        short_code = d.pop("short_code", UNSET)

        status = d.pop("status", UNSET)

        subtitle = d.pop("subtitle", UNSET)

        title = d.pop("title", UNSET)

        type_ = d.pop("type", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        attachment_embedded_link = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            created_at=created_at,
            deleted_at=deleted_at,
            destination_url=destination_url,
            id=id,
            published_at=published_at,
            short_code=short_code,
            status=status,
            subtitle=subtitle,
            title=title,
            type_=type_,
            updated_at=updated_at,
        )

        attachment_embedded_link.additional_properties = d
        return attachment_embedded_link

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

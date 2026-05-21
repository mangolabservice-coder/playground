from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.link_status import LinkStatus, check_link_status
from ..models.link_type import LinkType, check_link_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="Link")


@_attrs_define
class Link:
    """A Link is a library item that represents a link to some external content.

    Attributes:
        app_key (str): ID of App that owns the resource.
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        deleted_at (datetime.datetime | Unset): Moment when the resource was deleted.
        destination_url (str | Unset): URL that the link points to.
        has_tap (bool | Unset): Whether the link has tap functionality enabled. Default: False.
        id (UUID | Unset): Unique identifier for the resource.
        published_at (datetime.datetime | Unset): Moment when the resource was or will be published.
        short_code (str | Unset): Short unique identifier.
        snappages_page_id (str | Unset): The ID of a snappages page the link is related to.
        status (LinkStatus | Unset): Publishing status of resource. Default: 'published'.
        subtitle (str | Unset): Link subtitle.
        title (str | Unset): Link title.
        type_ (LinkType | Unset): Type of the link that determines how it is opened. Default: 'external_browser'.
        updated_at (datetime.datetime | Unset): Moment when the resource was last changed.
    """

    app_key: str
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    destination_url: str | Unset = UNSET
    has_tap: bool | Unset = False
    id: UUID | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    short_code: str | Unset = UNSET
    snappages_page_id: str | Unset = UNSET
    status: LinkStatus | Unset = "published"
    subtitle: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: LinkType | Unset = "external_browser"
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_key = self.app_key

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        destination_url = self.destination_url

        has_tap = self.has_tap

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        short_code = self.short_code

        snappages_page_id = self.snappages_page_id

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
        field_dict.update(
            {
                "app_key": app_key,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if destination_url is not UNSET:
            field_dict["destination_url"] = destination_url
        if has_tap is not UNSET:
            field_dict["has_tap"] = has_tap
        if id is not UNSET:
            field_dict["id"] = id
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if snappages_page_id is not UNSET:
            field_dict["snappages_page_id"] = snappages_page_id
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
        d = dict(src_dict)
        app_key = d.pop("app_key")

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

        has_tap = d.pop("has_tap", UNSET)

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

        snappages_page_id = d.pop("snappages_page_id", UNSET)

        _status = d.pop("status", UNSET)
        status: LinkStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_link_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        title = d.pop("title", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: LinkType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_link_type(_type_)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        link = cls(
            app_key=app_key,
            created_at=created_at,
            deleted_at=deleted_at,
            destination_url=destination_url,
            has_tap=has_tap,
            id=id,
            published_at=published_at,
            short_code=short_code,
            snappages_page_id=snappages_page_id,
            status=status,
            subtitle=subtitle,
            title=title,
            type_=type_,
            updated_at=updated_at,
        )

        link.additional_properties = d
        return link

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

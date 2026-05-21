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
    from ..models.app_embedded import AppEmbedded
    from ..models.self_link_public import SelfLinkPublic
    from ..models.timezone import Timezone


T = TypeVar("T", bound="App")


@_attrs_define
class App:
    """
    Attributes:
        field_embedded (AppEmbedded | Unset): Embedded proeprties of the app.
        field_links (SelfLinkPublic | Unset):
        cancelled (bool | Unset): Indicates whether the app is cancelled
        created_at (datetime.datetime | Unset): Moment when the app was created
        deleted_at (datetime.datetime | Unset): Moment when the app was deleted
        id (UUID | Unset): Unique identifier of app object
        internal_title (str | Unset): The internal title of the app.
        is_container (bool | Unset): Indicates whether the app is a container
        short_code (str | Unset): Short unique identifier of the app.
        timezone (Timezone | Unset):
        title (str | Unset): The title of the app.
        updated_at (datetime.datetime | Unset): Moment when the app was updated
    """

    field_embedded: AppEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    cancelled: bool | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    internal_title: str | Unset = UNSET
    is_container: bool | Unset = UNSET
    short_code: str | Unset = UNSET
    timezone: Timezone | Unset = UNSET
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

        cancelled = self.cancelled

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        internal_title = self.internal_title

        is_container = self.is_container

        short_code = self.short_code

        timezone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.timezone, Unset):
            timezone = self.timezone.to_dict()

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
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if id is not UNSET:
            field_dict["id"] = id
        if internal_title is not UNSET:
            field_dict["internal_title"] = internal_title
        if is_container is not UNSET:
            field_dict["is_container"] = is_container
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_embedded import AppEmbedded
        from ..models.self_link_public import SelfLinkPublic
        from ..models.timezone import Timezone

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: AppEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = AppEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        cancelled = d.pop("cancelled", UNSET)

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

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        internal_title = d.pop("internal_title", UNSET)

        is_container = d.pop("is_container", UNSET)

        short_code = d.pop("short_code", UNSET)

        _timezone = d.pop("timezone", UNSET)
        timezone: Timezone | Unset
        if isinstance(_timezone, Unset):
            timezone = UNSET
        else:
            timezone = Timezone.from_dict(_timezone)

        title = d.pop("title", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        app = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            cancelled=cancelled,
            created_at=created_at,
            deleted_at=deleted_at,
            id=id,
            internal_title=internal_title,
            is_container=is_container,
            short_code=short_code,
            timezone=timezone,
            title=title,
            updated_at=updated_at,
        )

        app.additional_properties = d
        return app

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

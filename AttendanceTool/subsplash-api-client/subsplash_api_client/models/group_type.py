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
    from ..models.group_type_embedded import GroupTypeEmbedded
    from ..models.links import Links


T = TypeVar("T", bound="GroupType")


@_attrs_define
class GroupType:
    """A GroupType represents a custom group type created by the user

    Attributes:
        name (str): the custom name of a particular GroupType.
        field_embedded (GroupTypeEmbedded | Unset):
        field_links (Links | Unset):
        app_key (str | Unset): Six character app code.
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        id (UUID | Unset): Unique identifier for the resource.
        org_key (str | Unset): Eight character org code.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    name: str
    field_embedded: GroupTypeEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    app_key: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    org_key: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        org_key = self.org_key

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_type_embedded import GroupTypeEmbedded
        from ..models.links import Links

        d = dict(src_dict)
        name = d.pop("name")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: GroupTypeEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = GroupTypeEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        org_key = d.pop("org_key", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        group_type = cls(
            name=name,
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            created_at=created_at,
            id=id,
            org_key=org_key,
            updated_at=updated_at,
        )

        group_type.additional_properties = d
        return group_type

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

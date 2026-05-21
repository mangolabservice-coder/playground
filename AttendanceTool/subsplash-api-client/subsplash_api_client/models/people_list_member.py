from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.people_list_member_created_by import PeopleListMemberCreatedBy
    from ..models.people_list_member_embedded_type_0 import PeopleListMemberEmbeddedType0
    from ..models.people_list_member_last_updated_by import PeopleListMemberLastUpdatedBy


T = TypeVar("T", bound="PeopleListMember")


@_attrs_define
class PeopleListMember:
    """The PeopleListMember resource represents a profile that is a member of a people list.

    Attributes:
        created_at (datetime.datetime): Moment when the resource was created.
        id (UUID): Unique identifier for the resource.
        org_key (str): The identifier for the owning organization.
        updated_at (datetime.datetime): Moment when the resource was updated most recently by the last updated by actor.
        field_embedded (None | PeopleListMemberEmbeddedType0 | Unset):
        field_links (Links | Unset):
        created_by (PeopleListMemberCreatedBy | Unset): Information about the actor that created the people list member.
        last_updated_by (PeopleListMemberLastUpdatedBy | Unset): Information about the actor that last updated the
            people list member.
    """

    created_at: datetime.datetime
    id: UUID
    org_key: str
    updated_at: datetime.datetime
    field_embedded: None | PeopleListMemberEmbeddedType0 | Unset = UNSET
    field_links: Links | Unset = UNSET
    created_by: PeopleListMemberCreatedBy | Unset = UNSET
    last_updated_by: PeopleListMemberLastUpdatedBy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.people_list_member_embedded_type_0 import PeopleListMemberEmbeddedType0

        created_at = self.created_at.isoformat()

        id = str(self.id)

        org_key = self.org_key

        updated_at = self.updated_at.isoformat()

        field_embedded: dict[str, Any] | None | Unset
        if isinstance(self.field_embedded, Unset):
            field_embedded = UNSET
        elif isinstance(self.field_embedded, PeopleListMemberEmbeddedType0):
            field_embedded = self.field_embedded.to_dict()
        else:
            field_embedded = self.field_embedded

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        last_updated_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_updated_by, Unset):
            last_updated_by = self.last_updated_by.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "org_key": org_key,
                "updated_at": updated_at,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if last_updated_by is not UNSET:
            field_dict["last_updated_by"] = last_updated_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.people_list_member_created_by import PeopleListMemberCreatedBy
        from ..models.people_list_member_embedded_type_0 import PeopleListMemberEmbeddedType0
        from ..models.people_list_member_last_updated_by import PeopleListMemberLastUpdatedBy

        d = dict(src_dict)
        created_at = isoparse(d.pop("created_at"))

        id = UUID(d.pop("id"))

        org_key = d.pop("org_key")

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_field_embedded(data: object) -> None | PeopleListMemberEmbeddedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                field_embedded_type_0 = PeopleListMemberEmbeddedType0.from_dict(data)

                return field_embedded_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleListMemberEmbeddedType0 | Unset, data)

        field_embedded = _parse_field_embedded(d.pop("_embedded", UNSET))

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _created_by = d.pop("created_by", UNSET)
        created_by: PeopleListMemberCreatedBy | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = PeopleListMemberCreatedBy.from_dict(_created_by)

        _last_updated_by = d.pop("last_updated_by", UNSET)
        last_updated_by: PeopleListMemberLastUpdatedBy | Unset
        if isinstance(_last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = PeopleListMemberLastUpdatedBy.from_dict(_last_updated_by)

        people_list_member = cls(
            created_at=created_at,
            id=id,
            org_key=org_key,
            updated_at=updated_at,
            field_embedded=field_embedded,
            field_links=field_links,
            created_by=created_by,
            last_updated_by=last_updated_by,
        )

        people_list_member.additional_properties = d
        return people_list_member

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

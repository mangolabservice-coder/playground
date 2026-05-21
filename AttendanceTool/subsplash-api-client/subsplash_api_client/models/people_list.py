from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.people_list_type import PeopleListType, check_people_list_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.people_list_created_by import PeopleListCreatedBy
    from ..models.people_list_last_updated_by import PeopleListLastUpdatedBy


T = TypeVar("T", bound="PeopleList")


@_attrs_define
class PeopleList:
    """The PeopleList resource represents a list of people. Static lists are manually managed.

    Attributes:
        created_at (datetime.datetime): Moment when the resource was created.
        created_by (PeopleListCreatedBy): Information about the actor that created the people list.
        id (UUID): Unique identifier for the resource.
        last_updated_by (PeopleListLastUpdatedBy): Information about the actor that last updated the people list.
            Actions that fall under the scope of updating include:
            - Adding or removing profiles from the list
            - Updating the name or description of the list
            - Deleting the list
        member_count (int): The number of profiles that are currently in the people list.
        name (str): The client defined name of the people list.
        org_key (str): The identifier for the owning organization.
        type_ (PeopleListType): The type of the people list. Dictates how the list is populated.
            - `static` = Profiles are manually added or removed. There are no filters that dictate which profiles are
            included.
        updated_at (datetime.datetime): Moment when the resource was updated most recently by the last updated by actor.
            Actions that fall under the scope of updating include:
            - Adding or removing profiles from the list
            - Updating the name or description of the list
            - Deleting the list
        field_links (Links | Unset):
        description (None | str | Unset): Client defined additional information about the people list.
    """

    created_at: datetime.datetime
    created_by: PeopleListCreatedBy
    id: UUID
    last_updated_by: PeopleListLastUpdatedBy
    member_count: int
    name: str
    org_key: str
    type_: PeopleListType
    updated_at: datetime.datetime
    field_links: Links | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        created_by = self.created_by.to_dict()

        id = str(self.id)

        last_updated_by = self.last_updated_by.to_dict()

        member_count = self.member_count

        name = self.name

        org_key = self.org_key

        type_: str = self.type_

        updated_at = self.updated_at.isoformat()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "created_by": created_by,
                "id": id,
                "last_updated_by": last_updated_by,
                "member_count": member_count,
                "name": name,
                "org_key": org_key,
                "type": type_,
                "updated_at": updated_at,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.people_list_created_by import PeopleListCreatedBy
        from ..models.people_list_last_updated_by import PeopleListLastUpdatedBy

        d = dict(src_dict)
        created_at = isoparse(d.pop("created_at"))

        created_by = PeopleListCreatedBy.from_dict(d.pop("created_by"))

        id = UUID(d.pop("id"))

        last_updated_by = PeopleListLastUpdatedBy.from_dict(d.pop("last_updated_by"))

        member_count = d.pop("member_count")

        name = d.pop("name")

        org_key = d.pop("org_key")

        type_ = check_people_list_type(d.pop("type"))

        updated_at = isoparse(d.pop("updated_at"))

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        people_list = cls(
            created_at=created_at,
            created_by=created_by,
            id=id,
            last_updated_by=last_updated_by,
            member_count=member_count,
            name=name,
            org_key=org_key,
            type_=type_,
            updated_at=updated_at,
            field_links=field_links,
            description=description,
        )

        people_list.additional_properties = d
        return people_list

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.people_list_create_type import PeopleListCreateType, check_people_list_create_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.people_list_create_created_by import PeopleListCreateCreatedBy


T = TypeVar("T", bound="PeopleListCreate")


@_attrs_define
class PeopleListCreate:
    """Available fields used to create a PeopleList.

    Attributes:
        name (str): The client defined name of the people list.
        org_key (str): The organization key for the people list.
        type_ (PeopleListCreateType): The type of the people list. Dictates how the list is populated.
            - `static` = Profiles are manually added or removed. There are no filters that dictate which profiles are
            included.
        created_by (PeopleListCreateCreatedBy | Unset): Optional metadata about who created the people list.

            For service tokens from the data-import service, this field is required and must include `service`,
            `resource_type`, and `resource_id`.

            For user tokens from Accounts or Tokens services, this field is optional. If not provided, it will default to
            the authenticated user's information. If provided, the values must match the authenticated user's information.
        description (None | str | Unset): Client defined additional information about the people list.
    """

    name: str
    org_key: str
    type_: PeopleListCreateType
    created_by: PeopleListCreateCreatedBy | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        org_key = self.org_key

        type_: str = self.type_

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "org_key": org_key,
                "type": type_,
            }
        )
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.people_list_create_created_by import PeopleListCreateCreatedBy

        d = dict(src_dict)
        name = d.pop("name")

        org_key = d.pop("org_key")

        type_ = check_people_list_create_type(d.pop("type"))

        _created_by = d.pop("created_by", UNSET)
        created_by: PeopleListCreateCreatedBy | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = PeopleListCreateCreatedBy.from_dict(_created_by)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        people_list_create = cls(
            name=name,
            org_key=org_key,
            type_=type_,
            created_by=created_by,
            description=description,
        )

        people_list_create.additional_properties = d
        return people_list_create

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.people_list_member_create_created_by import PeopleListMemberCreateCreatedBy
    from ..models.people_list_member_create_embedded import PeopleListMemberCreateEmbedded


T = TypeVar("T", bound="PeopleListMemberCreate")


@_attrs_define
class PeopleListMemberCreate:
    """Available fields used to create a PeopleListMember (add a profile to a people list).

    Attributes:
        field_embedded (PeopleListMemberCreateEmbedded): Embedded resources required for creating a people list member.
        org_key (str): The organization key for the people list member.
        created_by (PeopleListMemberCreateCreatedBy | Unset): Optional metadata about who created the people list
            member.

            For service tokens from the data-import service, this field is required and must include `service`,
            `resource_type`, and `resource_id`.

            For user tokens from Accounts or Tokens services, this field is optional. If not provided, it will default to
            the authenticated user's information. If provided, the values must match the authenticated user's information.
    """

    field_embedded: PeopleListMemberCreateEmbedded
    org_key: str
    created_by: PeopleListMemberCreateCreatedBy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded = self.field_embedded.to_dict()

        org_key = self.org_key

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_embedded": field_embedded,
                "org_key": org_key,
            }
        )
        if created_by is not UNSET:
            field_dict["created_by"] = created_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.people_list_member_create_created_by import PeopleListMemberCreateCreatedBy
        from ..models.people_list_member_create_embedded import PeopleListMemberCreateEmbedded

        d = dict(src_dict)
        field_embedded = PeopleListMemberCreateEmbedded.from_dict(d.pop("_embedded"))

        org_key = d.pop("org_key")

        _created_by = d.pop("created_by", UNSET)
        created_by: PeopleListMemberCreateCreatedBy | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = PeopleListMemberCreateCreatedBy.from_dict(_created_by)

        people_list_member_create = cls(
            field_embedded=field_embedded,
            org_key=org_key,
            created_by=created_by,
        )

        people_list_member_create.additional_properties = d
        return people_list_member_create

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

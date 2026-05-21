from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PeopleListMemberCreateCreatedBy")


@_attrs_define
class PeopleListMemberCreateCreatedBy:
    """Optional metadata about who created the people list member.

    For service tokens from the data-import service, this field is required and must include `service`, `resource_type`,
    and `resource_id`.

    For user tokens from Accounts or Tokens services, this field is optional. If not provided, it will default to the
    authenticated user's information. If provided, the values must match the authenticated user's information.

        Attributes:
            resource_id (UUID | Unset): The ID of the resource that created the people list member.
            resource_type (str | Unset): The type of the resource that created the people list member.
                - For Accounts service tokens: must be "user"
                - For Tokens service tokens: must be "api_client"
                - For data-import service tokens: must be "import"
            service (str | Unset): The service that created the resource.
    """

    resource_id: UUID | Unset = UNSET
    resource_type: str | Unset = UNSET
    service: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_id: str | Unset = UNSET
        if not isinstance(self.resource_id, Unset):
            resource_id = str(self.resource_id)

        resource_type = self.resource_type

        service = self.service

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _resource_id = d.pop("resource_id", UNSET)
        resource_id: UUID | Unset
        if isinstance(_resource_id, Unset):
            resource_id = UNSET
        else:
            resource_id = UUID(_resource_id)

        resource_type = d.pop("resource_type", UNSET)

        service = d.pop("service", UNSET)

        people_list_member_create_created_by = cls(
            resource_id=resource_id,
            resource_type=resource_type,
            service=service,
        )

        people_list_member_create_created_by.additional_properties = d
        return people_list_member_create_created_by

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.custom_field_definition_type import CustomFieldDefinitionType, check_custom_field_definition_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomFieldValueCustomFieldDefinition")


@_attrs_define
class CustomFieldValueCustomFieldDefinition:
    """The related custom field definition. See
    <#tag/CustomFieldDefinition>

        Attributes:
            id (UUID): The id for the custom field definition.
            name (str | Unset): The name of the custom field.
            revision_id (UUID | Unset): The revision id for the custom field definition.
            type_ (CustomFieldDefinitionType | Unset): The type of the custom field. New types may be added without being
                considered a breaking change.
    """

    id: UUID
    name: str | Unset = UNSET
    revision_id: UUID | Unset = UNSET
    type_: CustomFieldDefinitionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name", UNSET)

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        _type_ = d.pop("type", UNSET)
        type_: CustomFieldDefinitionType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_custom_field_definition_type(_type_)

        custom_field_value_custom_field_definition = cls(
            id=id,
            name=name,
            revision_id=revision_id,
            type_=type_,
        )

        custom_field_value_custom_field_definition.additional_properties = d
        return custom_field_value_custom_field_definition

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

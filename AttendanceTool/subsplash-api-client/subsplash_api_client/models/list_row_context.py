from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_row_context_type import ListRowContextType, check_list_row_context_type

T = TypeVar("T", bound="ListRowContext")


@_attrs_define
class ListRowContext:
    """
    Attributes:
        resource_id (UUID):  Example: d290f1ee-6c54-4b01-90e6-d701748f0851.
        type_ (ListRowContextType):
    """

    resource_id: UUID
    type_: ListRowContextType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_id = str(self.resource_id)

        type_: str = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_id": resource_id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_id = UUID(d.pop("resource_id"))

        type_ = check_list_row_context_type(d.pop("type"))

        list_row_context = cls(
            resource_id=resource_id,
            type_=type_,
        )

        list_row_context.additional_properties = d
        return list_row_context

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

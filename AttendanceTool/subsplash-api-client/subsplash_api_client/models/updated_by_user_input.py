from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.updated_by_user_input_type import UpdatedByUserInputType, check_updated_by_user_input_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdatedByUserInput")


@_attrs_define
class UpdatedByUserInput:
    """Information about the type and UUID of the entity performing the update. Note that only a service can set this data
    directly on a request.
    Otherwise, this data is derived from token claims.

        Attributes:
            type_ (UpdatedByUserInputType | Unset): The type for the entity performing the update.
            uuid (UUID | Unset): The id for the entity performing the update. It can represent an Accounts User, an End User
                or a Service.
    """

    type_: UpdatedByUserInputType | Unset = UNSET
    uuid: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        uuid: str | Unset = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: UpdatedByUserInputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_updated_by_user_input_type(_type_)

        _uuid = d.pop("uuid", UNSET)
        uuid: UUID | Unset
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        updated_by_user_input = cls(
            type_=type_,
            uuid=uuid,
        )

        updated_by_user_input.additional_properties = d
        return updated_by_user_input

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalUser")


@_attrs_define
class ExternalUser:
    """Describes a user external to the Subsplash system using a user id known by an external system (auth provider) and
    the id of the
    external auth provider. Note this object allows multiple external user ids as long as they are from the same auth
    provider.

        Attributes:
            auth_provider_id (UUID | Unset): Unique identifier of an auth provider
            user_ids (list[str] | Unset): An array of External user ids recognized by an auth provider
    """

    auth_provider_id: UUID | Unset = UNSET
    user_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_provider_id: str | Unset = UNSET
        if not isinstance(self.auth_provider_id, Unset):
            auth_provider_id = str(self.auth_provider_id)

        user_ids: list[str] | Unset = UNSET
        if not isinstance(self.user_ids, Unset):
            user_ids = self.user_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_provider_id is not UNSET:
            field_dict["auth_provider_id"] = auth_provider_id
        if user_ids is not UNSET:
            field_dict["user_ids"] = user_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _auth_provider_id = d.pop("auth_provider_id", UNSET)
        auth_provider_id: UUID | Unset
        if isinstance(_auth_provider_id, Unset):
            auth_provider_id = UNSET
        else:
            auth_provider_id = UUID(_auth_provider_id)

        user_ids = cast(list[str], d.pop("user_ids", UNSET))

        external_user = cls(
            auth_provider_id=auth_provider_id,
            user_ids=user_ids,
        )

        external_user.additional_properties = d
        return external_user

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

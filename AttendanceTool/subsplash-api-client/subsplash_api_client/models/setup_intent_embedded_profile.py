from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupIntentEmbeddedProfile")


@_attrs_define
class SetupIntentEmbeddedProfile:
    """The profile associated with this Setup Intent. Required for
    guests. See
    https://api-docs.subsplash.net/end-user-auth/#tag/Profile/operation/GetOneProfile

        Attributes:
            email (str | Unset): The email of the profile associated with this Setup Intent. Required for guests. Example:
                t.wambsgans@waystarroycompany.com.
            first_name (str | Unset): The first name of the profile associated with this Setup Intent. Required for guests.
                Example: Tom.
            id (UUID | Unset): The ID of the profile Example: 97b76855-d1d5-0fc9-d759-08b280f3b230.
            last_name (str | Unset): The last name of the profile associated with this Setup Intent. Required for guests.
                Example: Wambsgans.
    """

    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    id: UUID | Unset = UNSET
    last_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        first_name = self.first_name

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_name = self.last_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if id is not UNSET:
            field_dict["id"] = id
        if last_name is not UNSET:
            field_dict["last_name"] = last_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        last_name = d.pop("last_name", UNSET)

        setup_intent_embedded_profile = cls(
            email=email,
            first_name=first_name,
            id=id,
            last_name=last_name,
        )

        setup_intent_embedded_profile.additional_properties = d
        return setup_intent_embedded_profile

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

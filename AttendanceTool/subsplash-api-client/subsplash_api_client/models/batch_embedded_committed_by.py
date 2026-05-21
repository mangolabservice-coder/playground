from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BatchEmbeddedCommittedBy")


@_attrs_define
class BatchEmbeddedCommittedBy:
    """Client account this batch was committed by.

    Attributes:
        id (UUID): The unique identifier for this client_account.
        email (str | Unset):  Example: bob@loblaw.com.
        first_name (str | Unset):  Example: Bob.
        is_primary_contact (bool | Unset): Whether or not the client account is a primary contact.
        last_name (str | Unset):  Example: Loblaw.
        org_key (str | Unset): The organization to whom this client account belongs. Example: SUBSPLSH.
        phone (str | Unset): An un-formatted phone number. Follows the E.164 standard which allows for up to 15 digits
            for a complete international phone number. Example: 5058425662.
    """

    id: UUID
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    is_primary_contact: bool | Unset = UNSET
    last_name: str | Unset = UNSET
    org_key: str | Unset = UNSET
    phone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        first_name = self.first_name

        is_primary_contact = self.is_primary_contact

        last_name = self.last_name

        org_key = self.org_key

        phone = self.phone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if is_primary_contact is not UNSET:
            field_dict["is_primary_contact"] = is_primary_contact
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        is_primary_contact = d.pop("is_primary_contact", UNSET)

        last_name = d.pop("last_name", UNSET)

        org_key = d.pop("org_key", UNSET)

        phone = d.pop("phone", UNSET)

        batch_embedded_committed_by = cls(
            id=id,
            email=email,
            first_name=first_name,
            is_primary_contact=is_primary_contact,
            last_name=last_name,
            org_key=org_key,
            phone=phone,
        )

        batch_embedded_committed_by.additional_properties = d
        return batch_embedded_committed_by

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

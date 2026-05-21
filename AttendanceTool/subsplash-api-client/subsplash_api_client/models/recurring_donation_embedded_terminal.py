from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecurringDonationEmbeddedTerminal")


@_attrs_define
class RecurringDonationEmbeddedTerminal:
    """
    Attributes:
        dba (str | Unset): Terminal dba which is usually the same as the client name.
        email (str | Unset): Support email for the terminal.
    """

    dba: str | Unset = UNSET
    email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dba = self.dba

        email = self.email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dba is not UNSET:
            field_dict["dba"] = dba
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dba = d.pop("dba", UNSET)

        email = d.pop("email", UNSET)

        recurring_donation_embedded_terminal = cls(
            dba=dba,
            email=email,
        )

        recurring_donation_embedded_terminal.additional_properties = d
        return recurring_donation_embedded_terminal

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

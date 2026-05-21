from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DonationResponseEmbeddedInstrument")


@_attrs_define
class DonationResponseEmbeddedInstrument:
    """The payment method for the donation. See <https://api.docs.subsplash.net/payments/#tag/Instrument>.

    Attributes:
        id (UUID | Unset): An instrument ID.
        last_four (str | Unset): The last four digits of the instrument identification number. This field will not
            appear for instruments with a type of `cash`, `check`, or `other`. Example: 4242.
        type_ (str | Unset): An instrument type Example: visa.
    """

    id: UUID | Unset = UNSET
    last_four: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_four = self.last_four

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if last_four is not UNSET:
            field_dict["last_four"] = last_four
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        last_four = d.pop("last_four", UNSET)

        type_ = d.pop("type", UNSET)

        donation_response_embedded_instrument = cls(
            id=id,
            last_four=last_four,
            type_=type_,
        )

        donation_response_embedded_instrument.additional_properties = d
        return donation_response_embedded_instrument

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

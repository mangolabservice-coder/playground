from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.instrument_verification_type import InstrumentVerificationType, check_instrument_verification_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="InstrumentVerification")


@_attrs_define
class InstrumentVerification:
    """Instrument verification is either two micro deposits or a descriptor code to verify ownership of an instrument
    by an end-user. When reading an instrument that needs verification, a type field will be present containing
    either 'amounts' or 'descriptor_code' to inform the caller how to
    verify.

        Attributes:
            amounts (list[int] | Unset):
            descriptor_code (str | Unset):  Example: SM11AA.
            type_ (InstrumentVerificationType | Unset):  Example: descriptor_code.
    """

    amounts: list[int] | Unset = UNSET
    descriptor_code: str | Unset = UNSET
    type_: InstrumentVerificationType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amounts: list[int] | Unset = UNSET
        if not isinstance(self.amounts, Unset):
            amounts = self.amounts

        descriptor_code = self.descriptor_code

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amounts is not UNSET:
            field_dict["amounts"] = amounts
        if descriptor_code is not UNSET:
            field_dict["descriptor_code"] = descriptor_code
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amounts = cast(list[int], d.pop("amounts", UNSET))

        descriptor_code = d.pop("descriptor_code", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: InstrumentVerificationType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_instrument_verification_type(_type_)

        instrument_verification = cls(
            amounts=amounts,
            descriptor_code=descriptor_code,
            type_=type_,
        )

        instrument_verification.additional_properties = d
        return instrument_verification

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

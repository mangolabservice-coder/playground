from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.instrument_type import InstrumentType, check_instrument_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.designation import Designation


T = TypeVar("T", bound="DonationRequest")


@_attrs_define
class DonationRequest:
    """
    Attributes:
        designations (list[Designation]): A designation is a way for a user to specify that a percentage of their total
            gift will be directed towards a particular fund and campus.
        instrument_type (InstrumentType): The type of payment instrument (e.g., Cash, Check, Other, etc.). Example:
            Check.
        instrument_description (str | Unset): Optional details about the payment method (instrument_type) used. Example
            for Cash equivalent might be `30 shares of Apple stock`
    """

    designations: list[Designation]
    instrument_type: InstrumentType
    instrument_description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        designations = []
        for componentsschemas_designations_item_data in self.designations:
            componentsschemas_designations_item = componentsschemas_designations_item_data.to_dict()
            designations.append(componentsschemas_designations_item)

        instrument_type: str = self.instrument_type

        instrument_description = self.instrument_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "designations": designations,
                "instrument_type": instrument_type,
            }
        )
        if instrument_description is not UNSET:
            field_dict["instrument_description"] = instrument_description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.designation import Designation

        d = dict(src_dict)
        designations = []
        _designations = d.pop("designations")
        for componentsschemas_designations_item_data in _designations:
            componentsschemas_designations_item = Designation.from_dict(componentsschemas_designations_item_data)

            designations.append(componentsschemas_designations_item)

        instrument_type = check_instrument_type(d.pop("instrument_type"))

        instrument_description = d.pop("instrument_description", UNSET)

        donation_request = cls(
            designations=designations,
            instrument_type=instrument_type,
            instrument_description=instrument_description,
        )

        donation_request.additional_properties = d
        return donation_request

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

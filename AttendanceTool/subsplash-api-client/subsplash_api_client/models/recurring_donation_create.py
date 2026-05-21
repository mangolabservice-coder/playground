from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.designation import Designation


T = TypeVar("T", bound="RecurringDonationCreate")


@_attrs_define
class RecurringDonationCreate:
    """
    Attributes:
        designations (list[Designation]): A designation is a way for a user to specify that a percentage of their total
            gift will be directed towards a particular fund and campus.
    """

    designations: list[Designation]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        designations = []
        for componentsschemas_designations_item_data in self.designations:
            componentsschemas_designations_item = componentsschemas_designations_item_data.to_dict()
            designations.append(componentsschemas_designations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "designations": designations,
            }
        )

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

        recurring_donation_create = cls(
            designations=designations,
        )

        recurring_donation_create.additional_properties = d
        return recurring_donation_create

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

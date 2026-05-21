from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recurring_donation import RecurringDonation


T = TypeVar("T", bound="GetAllRecurringDonationsResponse200Embedded")


@_attrs_define
class GetAllRecurringDonationsResponse200Embedded:
    """
    Attributes:
        recurring_donations (list[RecurringDonation] | Unset):
    """

    recurring_donations: list[RecurringDonation] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recurring_donations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recurring_donations, Unset):
            recurring_donations = []
            for recurring_donations_item_data in self.recurring_donations:
                recurring_donations_item = recurring_donations_item_data.to_dict()
                recurring_donations.append(recurring_donations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recurring_donations is not UNSET:
            field_dict["recurring-donations"] = recurring_donations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recurring_donation import RecurringDonation

        d = dict(src_dict)
        _recurring_donations = d.pop("recurring-donations", UNSET)
        recurring_donations: list[RecurringDonation] | Unset = UNSET
        if _recurring_donations is not UNSET:
            recurring_donations = []
            for recurring_donations_item_data in _recurring_donations:
                recurring_donations_item = RecurringDonation.from_dict(recurring_donations_item_data)

                recurring_donations.append(recurring_donations_item)

        get_all_recurring_donations_response_200_embedded = cls(
            recurring_donations=recurring_donations,
        )

        get_all_recurring_donations_response_200_embedded.additional_properties = d
        return get_all_recurring_donations_response_200_embedded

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.designation import Designation
    from ..models.links import Links
    from ..models.money import Money


T = TypeVar("T", bound="Schedule")


@_attrs_define
class Schedule:
    """A schedule represents a recurring donation that is ready to be processed by the Donation Scheduler system.
    This is a simplified model compared to RecurringDonation, containing only the fields needed for processing.
    Schedules are fetched based on their next_process_at timestamp.

        Attributes:
            field_links (Links | Unset):
            amount (Money | Unset): An object representing a monetary value with a value and currency units.
            designations (list[Designation] | Unset): A designation is a way for a user to specify that a percentage of
                their total gift will be directed towards a particular fund and campus.
    """

    field_links: Links | Unset = UNSET
    amount: Money | Unset = UNSET
    designations: list[Designation] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        designations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.designations, Unset):
            designations = []
            for componentsschemas_designations_item_data in self.designations:
                componentsschemas_designations_item = componentsschemas_designations_item_data.to_dict()
                designations.append(componentsschemas_designations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if amount is not UNSET:
            field_dict["amount"] = amount
        if designations is not UNSET:
            field_dict["designations"] = designations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.designation import Designation
        from ..models.links import Links
        from ..models.money import Money

        d = dict(src_dict)
        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _amount = d.pop("amount", UNSET)
        amount: Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = Money.from_dict(_amount)

        _designations = d.pop("designations", UNSET)
        designations: list[Designation] | Unset = UNSET
        if _designations is not UNSET:
            designations = []
            for componentsschemas_designations_item_data in _designations:
                componentsschemas_designations_item = Designation.from_dict(componentsschemas_designations_item_data)

                designations.append(componentsschemas_designations_item)

        schedule = cls(
            field_links=field_links,
            amount=amount,
            designations=designations,
        )

        schedule.additional_properties = d
        return schedule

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

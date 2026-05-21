from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="CampaignInfo")


@_attrs_define
class CampaignInfo:
    """An aggregation of data for the given campaign.

    Attributes:
        given_amount (Money | Unset): An object representing a monetary value with a value and currency units.
        goal_amount (Money | Unset): An object representing a monetary value with a value and currency units.
        pledged_amount (Money | Unset): An object representing a monetary value with a value and currency units.
        total_fees (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    given_amount: Money | Unset = UNSET
    goal_amount: Money | Unset = UNSET
    pledged_amount: Money | Unset = UNSET
    total_fees: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        given_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.given_amount, Unset):
            given_amount = self.given_amount.to_dict()

        goal_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.goal_amount, Unset):
            goal_amount = self.goal_amount.to_dict()

        pledged_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pledged_amount, Unset):
            pledged_amount = self.pledged_amount.to_dict()

        total_fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_fees, Unset):
            total_fees = self.total_fees.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if given_amount is not UNSET:
            field_dict["given_amount"] = given_amount
        if goal_amount is not UNSET:
            field_dict["goal_amount"] = goal_amount
        if pledged_amount is not UNSET:
            field_dict["pledged_amount"] = pledged_amount
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money

        d = dict(src_dict)
        _given_amount = d.pop("given_amount", UNSET)
        given_amount: Money | Unset
        if isinstance(_given_amount, Unset):
            given_amount = UNSET
        else:
            given_amount = Money.from_dict(_given_amount)

        _goal_amount = d.pop("goal_amount", UNSET)
        goal_amount: Money | Unset
        if isinstance(_goal_amount, Unset):
            goal_amount = UNSET
        else:
            goal_amount = Money.from_dict(_goal_amount)

        _pledged_amount = d.pop("pledged_amount", UNSET)
        pledged_amount: Money | Unset
        if isinstance(_pledged_amount, Unset):
            pledged_amount = UNSET
        else:
            pledged_amount = Money.from_dict(_pledged_amount)

        _total_fees = d.pop("total_fees", UNSET)
        total_fees: Money | Unset
        if isinstance(_total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = Money.from_dict(_total_fees)

        campaign_info = cls(
            given_amount=given_amount,
            goal_amount=goal_amount,
            pledged_amount=pledged_amount,
            total_fees=total_fees,
        )

        campaign_info.additional_properties = d
        return campaign_info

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

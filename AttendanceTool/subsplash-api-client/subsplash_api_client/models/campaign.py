from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="Campaign")


@_attrs_define
class Campaign:
    """A campaign drive featuring an optional financial goal and optionally time bound that end-users can donate to.

    Attributes:
        given (Money | Unset): An object representing a monetary value with a value and currency units.
        goal (Money | Unset): An object representing a monetary value with a value and currency units.
        gross_given (Money | Unset): An object representing a monetary value with a value and currency units.
        pledged_amount (Money | Unset): An object representing a monetary value with a value and currency units.
        total_fees (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    given: Money | Unset = UNSET
    goal: Money | Unset = UNSET
    gross_given: Money | Unset = UNSET
    pledged_amount: Money | Unset = UNSET
    total_fees: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        given: dict[str, Any] | Unset = UNSET
        if not isinstance(self.given, Unset):
            given = self.given.to_dict()

        goal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.goal, Unset):
            goal = self.goal.to_dict()

        gross_given: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gross_given, Unset):
            gross_given = self.gross_given.to_dict()

        pledged_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pledged_amount, Unset):
            pledged_amount = self.pledged_amount.to_dict()

        total_fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_fees, Unset):
            total_fees = self.total_fees.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if given is not UNSET:
            field_dict["given"] = given
        if goal is not UNSET:
            field_dict["goal"] = goal
        if gross_given is not UNSET:
            field_dict["gross_given"] = gross_given
        if pledged_amount is not UNSET:
            field_dict["pledged_amount"] = pledged_amount
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money

        d = dict(src_dict)
        _given = d.pop("given", UNSET)
        given: Money | Unset
        if isinstance(_given, Unset):
            given = UNSET
        else:
            given = Money.from_dict(_given)

        _goal = d.pop("goal", UNSET)
        goal: Money | Unset
        if isinstance(_goal, Unset):
            goal = UNSET
        else:
            goal = Money.from_dict(_goal)

        _gross_given = d.pop("gross_given", UNSET)
        gross_given: Money | Unset
        if isinstance(_gross_given, Unset):
            gross_given = UNSET
        else:
            gross_given = Money.from_dict(_gross_given)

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

        campaign = cls(
            given=given,
            goal=goal,
            gross_given=gross_given,
            pledged_amount=pledged_amount,
            total_fees=total_fees,
        )

        campaign.additional_properties = d
        return campaign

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

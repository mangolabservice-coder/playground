from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="AnalyticsSummary")


@_attrs_define
class AnalyticsSummary:
    """
    Attributes:
        average_gift_amount (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    average_gift_amount: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        average_gift_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.average_gift_amount, Unset):
            average_gift_amount = self.average_gift_amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if average_gift_amount is not UNSET:
            field_dict["average_gift_amount"] = average_gift_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money

        d = dict(src_dict)
        _average_gift_amount = d.pop("average_gift_amount", UNSET)
        average_gift_amount: Money | Unset
        if isinstance(_average_gift_amount, Unset):
            average_gift_amount = UNSET
        else:
            average_gift_amount = Money.from_dict(_average_gift_amount)

        analytics_summary = cls(
            average_gift_amount=average_gift_amount,
        )

        analytics_summary.additional_properties = d
        return analytics_summary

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

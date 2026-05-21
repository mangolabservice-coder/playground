from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="FundSummary")


@_attrs_define
class FundSummary:
    """
    Attributes:
        offline_gift_total (Money): An object representing a monetary value with a value and currency units.
        online_gift_total (Money): An object representing a monetary value with a value and currency units.
        grand_total (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    offline_gift_total: Money
    online_gift_total: Money
    grand_total: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offline_gift_total = self.offline_gift_total.to_dict()

        online_gift_total = self.online_gift_total.to_dict()

        grand_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grand_total, Unset):
            grand_total = self.grand_total.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offline_gift_total": offline_gift_total,
                "online_gift_total": online_gift_total,
            }
        )
        if grand_total is not UNSET:
            field_dict["grand_total"] = grand_total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money

        d = dict(src_dict)
        offline_gift_total = Money.from_dict(d.pop("offline_gift_total"))

        online_gift_total = Money.from_dict(d.pop("online_gift_total"))

        _grand_total = d.pop("grand_total", UNSET)
        grand_total: Money | Unset
        if isinstance(_grand_total, Unset):
            grand_total = UNSET
        else:
            grand_total = Money.from_dict(_grand_total)

        fund_summary = cls(
            offline_gift_total=offline_gift_total,
            online_gift_total=online_gift_total,
            grand_total=grand_total,
        )

        fund_summary.additional_properties = d
        return fund_summary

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

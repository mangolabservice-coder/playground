from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RatesCredit")


@_attrs_define
class RatesCredit:
    """
    Attributes:
        flat_fee (int | Unset): The flat fee in cents per payment applied to each credit card type payment.
        percent_fee (float | Unset): The percentage fee applied to a payment for a credit card type payment.
    """

    flat_fee: int | Unset = UNSET
    percent_fee: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        flat_fee = self.flat_fee

        percent_fee = self.percent_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if flat_fee is not UNSET:
            field_dict["flat_fee"] = flat_fee
        if percent_fee is not UNSET:
            field_dict["percent_fee"] = percent_fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        flat_fee = d.pop("flat_fee", UNSET)

        percent_fee = d.pop("percent_fee", UNSET)

        rates_credit = cls(
            flat_fee=flat_fee,
            percent_fee=percent_fee,
        )

        rates_credit.additional_properties = d
        return rates_credit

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

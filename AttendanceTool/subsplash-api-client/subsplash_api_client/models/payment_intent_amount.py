from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentIntentAmount")


@_attrs_define
class PaymentIntentAmount:
    """The money object specifying the amount and currency for the current payment.

    Attributes:
        currency (str | Unset): Three-letter ISO currency code, in lowercase. Must be a supported currency for the
            payfac and account. For Check21 deposits from SmartPay RDC, the currency will ALWAYS be USD.
        value (int | Unset): The integer amount of funds transferred for the payment in whole units of the smallest unit
            of measure for the specified currency.
    """

    currency: str | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        value = d.pop("value", UNSET)

        payment_intent_amount = cls(
            currency=currency,
            value=value,
        )

        payment_intent_amount.additional_properties = d
        return payment_intent_amount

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

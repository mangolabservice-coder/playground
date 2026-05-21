from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_fee_currency import PaymentFeeCurrency, check_payment_fee_currency
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentFee")


@_attrs_define
class PaymentFee:
    """the money object specifying the amount and currency (should be the same as the amount) of the fee to be paid on this
    payment.

        Attributes:
            currency (PaymentFeeCurrency | Unset): Three-letter ISO currency code <https://www.iso.org/iso-4217-currency-
                codes.html>, in lowercase. Must be a supported currency <https://stripe.com/docs/currencies> for the payfac and
                account. Example: USD.
            value (int | Unset): The payment fee collected by the payments platform in the same units as amount. Example:
                100.
    """

    currency: PaymentFeeCurrency | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency: str | Unset = UNSET
        if not isinstance(self.currency, Unset):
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
        _currency = d.pop("currency", UNSET)
        currency: PaymentFeeCurrency | Unset
        if isinstance(_currency, Unset):
            currency = UNSET
        else:
            currency = check_payment_fee_currency(_currency)

        value = d.pop("value", UNSET)

        payment_fee = cls(
            currency=currency,
            value=value,
        )

        payment_fee.additional_properties = d
        return payment_fee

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

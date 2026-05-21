from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rates import Rates


T = TypeVar("T", bound="DonationTerminalEmbeddedPaymentAccountRates")


@_attrs_define
class DonationTerminalEmbeddedPaymentAccountRates:
    """The rates information defines the base and customized fee options for a given payment account. The base rates are
    based on which tier (standard/giving_only) a client is a part of. The rate fee values are either percentage based or
    flat and apply when the platform executes payments of different types, using different instruments, and the payments
    service takes a portion of the amount transferred. The payments service controls what are known as the "base" rates,
    which are applied to the majority of accounts, but in some circumstances we negotiate custom rates with specific
    clients which the payments service applies on a per-account basis.

    For example, if both credit.flat_fee and card.flat_fee are defined, but debit.flat_fee is not, then a payment with a
    credit card will use the rate from credit.flat_fee, but a payment with a debit card will use the rate from
    card.flat_fee because it's a type of card and there's no option defined for debit.flat_fee.

        Attributes:
            base (Rates | Unset): The specific fee values for different transaction types.
    """

    base: Rates | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base, Unset):
            base = self.base.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if base is not UNSET:
            field_dict["base"] = base

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rates import Rates

        d = dict(src_dict)
        _base = d.pop("base", UNSET)
        base: Rates | Unset
        if isinstance(_base, Unset):
            base = UNSET
        else:
            base = Rates.from_dict(_base)

        donation_terminal_embedded_payment_account_rates = cls(
            base=base,
        )

        donation_terminal_embedded_payment_account_rates.additional_properties = d
        return donation_terminal_embedded_payment_account_rates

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

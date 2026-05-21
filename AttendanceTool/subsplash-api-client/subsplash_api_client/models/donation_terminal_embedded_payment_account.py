from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.donation_terminal_embedded_payment_account_rates import DonationTerminalEmbeddedPaymentAccountRates


T = TypeVar("T", bound="DonationTerminalEmbeddedPaymentAccount")


@_attrs_define
class DonationTerminalEmbeddedPaymentAccount:
    """The base Payment Account resource. This will only be included when using the short_code filter, and will NOT include
    the payment_account rates "tier" value, due to account privacy considerations.

        Attributes:
            currency (str | Unset): The selected currency for the payfac for payouts. The set of valid codes are defined in
                [ISO 4217](https://en.wikipedia.org/wiki/ISO_4217).
            rates (DonationTerminalEmbeddedPaymentAccountRates | Unset): The rates information defines the base and
                customized fee options for a given payment account. The base rates are based on which tier
                (standard/giving_only) a client is a part of. The rate fee values are either percentage based or flat and apply
                when the platform executes payments of different types, using different instruments, and the payments service
                takes a portion of the amount transferred. The payments service controls what are known as the "base" rates,
                which are applied to the majority of accounts, but in some circumstances we negotiate custom rates with specific
                clients which the payments service applies on a per-account basis.

                For example, if both credit.flat_fee and card.flat_fee are defined, but debit.flat_fee is not, then a payment
                with a credit card will use the rate from credit.flat_fee, but a payment with a debit card will use the rate
                from card.flat_fee because it's a type of card and there's no option defined for debit.flat_fee.
    """

    currency: str | Unset = UNSET
    rates: DonationTerminalEmbeddedPaymentAccountRates | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if rates is not UNSET:
            field_dict["rates"] = rates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.donation_terminal_embedded_payment_account_rates import (
            DonationTerminalEmbeddedPaymentAccountRates,
        )

        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        _rates = d.pop("rates", UNSET)
        rates: DonationTerminalEmbeddedPaymentAccountRates | Unset
        if isinstance(_rates, Unset):
            rates = UNSET
        else:
            rates = DonationTerminalEmbeddedPaymentAccountRates.from_dict(_rates)

        donation_terminal_embedded_payment_account = cls(
            currency=currency,
            rates=rates,
        )

        donation_terminal_embedded_payment_account.additional_properties = d
        return donation_terminal_embedded_payment_account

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

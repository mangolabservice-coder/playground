from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campus import Campus
    from ..models.donation_terminal_embedded_funds_item import DonationTerminalEmbeddedFundsItem
    from ..models.donation_terminal_embedded_payment_account import DonationTerminalEmbeddedPaymentAccount
    from ..models.donation_terminal_embedded_terminal import DonationTerminalEmbeddedTerminal


T = TypeVar("T", bound="DonationTerminalEmbedded")


@_attrs_define
class DonationTerminalEmbedded:
    """
    Attributes:
        terminal (DonationTerminalEmbeddedTerminal): The base Payment Terminal resource.
        campuses (list[Campus] | Unset): A sorted list of campuses associated with this terminal. Campuses also includes
            a sorted list of funds that are available to the campus.

            Campuses are only returned if the `short_code` filter is provided.
            Campuses without published funds are excluded.
        funds (list[DonationTerminalEmbeddedFundsItem] | Unset): A sorted list of Payment Funds associated with this
            terminal.

            Funds are only returned if the `short_code` filter is provided.
        payment_account (DonationTerminalEmbeddedPaymentAccount | Unset): The base Payment Account resource. This will
            only be included when using the short_code filter, and will NOT include the payment_account rates "tier" value,
            due to account privacy considerations.
    """

    terminal: DonationTerminalEmbeddedTerminal
    campuses: list[Campus] | Unset = UNSET
    funds: list[DonationTerminalEmbeddedFundsItem] | Unset = UNSET
    payment_account: DonationTerminalEmbeddedPaymentAccount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        terminal = self.terminal.to_dict()

        campuses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.campuses, Unset):
            campuses = []
            for campuses_item_data in self.campuses:
                campuses_item = campuses_item_data.to_dict()
                campuses.append(campuses_item)

        funds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.funds, Unset):
            funds = []
            for funds_item_data in self.funds:
                funds_item = funds_item_data.to_dict()
                funds.append(funds_item)

        payment_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_account, Unset):
            payment_account = self.payment_account.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "terminal": terminal,
            }
        )
        if campuses is not UNSET:
            field_dict["campuses"] = campuses
        if funds is not UNSET:
            field_dict["funds"] = funds
        if payment_account is not UNSET:
            field_dict["payment_account"] = payment_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campus import Campus
        from ..models.donation_terminal_embedded_funds_item import DonationTerminalEmbeddedFundsItem
        from ..models.donation_terminal_embedded_payment_account import DonationTerminalEmbeddedPaymentAccount
        from ..models.donation_terminal_embedded_terminal import DonationTerminalEmbeddedTerminal

        d = dict(src_dict)
        terminal = DonationTerminalEmbeddedTerminal.from_dict(d.pop("terminal"))

        _campuses = d.pop("campuses", UNSET)
        campuses: list[Campus] | Unset = UNSET
        if _campuses is not UNSET:
            campuses = []
            for campuses_item_data in _campuses:
                campuses_item = Campus.from_dict(campuses_item_data)

                campuses.append(campuses_item)

        _funds = d.pop("funds", UNSET)
        funds: list[DonationTerminalEmbeddedFundsItem] | Unset = UNSET
        if _funds is not UNSET:
            funds = []
            for funds_item_data in _funds:
                funds_item = DonationTerminalEmbeddedFundsItem.from_dict(funds_item_data)

                funds.append(funds_item)

        _payment_account = d.pop("payment_account", UNSET)
        payment_account: DonationTerminalEmbeddedPaymentAccount | Unset
        if isinstance(_payment_account, Unset):
            payment_account = UNSET
        else:
            payment_account = DonationTerminalEmbeddedPaymentAccount.from_dict(_payment_account)

        donation_terminal_embedded = cls(
            terminal=terminal,
            campuses=campuses,
            funds=funds,
            payment_account=payment_account,
        )

        donation_terminal_embedded.additional_properties = d
        return donation_terminal_embedded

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rates_ach import RatesAch
    from ..models.rates_card import RatesCard
    from ..models.rates_credit import RatesCredit
    from ..models.rates_debit import RatesDebit


T = TypeVar("T", bound="Rates")


@_attrs_define
class Rates:
    """The specific fee values for different transaction types.

    Attributes:
        ach (RatesAch | Unset):
        card (RatesCard | Unset):
        credit (RatesCredit | Unset):
        debit (RatesDebit | Unset):
    """

    ach: RatesAch | Unset = UNSET
    card: RatesCard | Unset = UNSET
    credit: RatesCredit | Unset = UNSET
    debit: RatesDebit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ach: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ach, Unset):
            ach = self.ach.to_dict()

        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        credit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit, Unset):
            credit = self.credit.to_dict()

        debit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.debit, Unset):
            debit = self.debit.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ach is not UNSET:
            field_dict["ach"] = ach
        if card is not UNSET:
            field_dict["card"] = card
        if credit is not UNSET:
            field_dict["credit"] = credit
        if debit is not UNSET:
            field_dict["debit"] = debit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rates_ach import RatesAch
        from ..models.rates_card import RatesCard
        from ..models.rates_credit import RatesCredit
        from ..models.rates_debit import RatesDebit

        d = dict(src_dict)
        _ach = d.pop("ach", UNSET)
        ach: RatesAch | Unset
        if isinstance(_ach, Unset):
            ach = UNSET
        else:
            ach = RatesAch.from_dict(_ach)

        _card = d.pop("card", UNSET)
        card: RatesCard | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = RatesCard.from_dict(_card)

        _credit = d.pop("credit", UNSET)
        credit: RatesCredit | Unset
        if isinstance(_credit, Unset):
            credit = UNSET
        else:
            credit = RatesCredit.from_dict(_credit)

        _debit = d.pop("debit", UNSET)
        debit: RatesDebit | Unset
        if isinstance(_debit, Unset):
            debit = UNSET
        else:
            debit = RatesDebit.from_dict(_debit)

        rates = cls(
            ach=ach,
            card=card,
            credit=credit,
            debit=debit,
        )

        rates.additional_properties = d
        return rates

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

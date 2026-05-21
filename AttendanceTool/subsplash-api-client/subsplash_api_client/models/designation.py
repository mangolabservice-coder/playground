from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="Designation")


@_attrs_define
class Designation:
    """A single designation specifying how a portion of a donation is allocated to a fund and campus.

    Attributes:
        amount (Money): An object representing a monetary value with a value and currency units.
        fund (UUID): A fund is a way for clients to organize and group donations together. A fund (or sub-fund) can
            belong to a campus.
        campus (UUID | Unset): Campuses are a way for clients to organize their funds. A client can have 0 to many
            campuses. A campus can have 0 to many funds.
        fee (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    amount: Money
    fund: UUID
    campus: UUID | Unset = UNSET
    fee: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount.to_dict()

        fund = str(self.fund)

        campus: str | Unset = UNSET
        if not isinstance(self.campus, Unset):
            campus = str(self.campus)

        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "fund": fund,
            }
        )
        if campus is not UNSET:
            field_dict["campus"] = campus
        if fee is not UNSET:
            field_dict["fee"] = fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money

        d = dict(src_dict)
        amount = Money.from_dict(d.pop("amount"))

        fund = UUID(d.pop("fund"))

        _campus = d.pop("campus", UNSET)
        campus: UUID | Unset
        if isinstance(_campus, Unset):
            campus = UNSET
        else:
            campus = UUID(_campus)

        _fee = d.pop("fee", UNSET)
        fee: Money | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = Money.from_dict(_fee)

        designation = cls(
            amount=amount,
            fund=fund,
            campus=campus,
            fee=fee,
        )

        designation.additional_properties = d
        return designation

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.money import Money


T = TypeVar("T", bound="PledgeResponse")


@_attrs_define
class PledgeResponse:
    """
    Attributes:
        field_links (Links | Unset):
        amount (Money | Unset): An object representing a monetary value with a value and currency units.
        gross_given (Money | Unset): An object representing a monetary value with a value and currency units.
    """

    field_links: Links | Unset = UNSET
    amount: Money | Unset = UNSET
    gross_given: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        gross_given: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gross_given, Unset):
            gross_given = self.gross_given.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if amount is not UNSET:
            field_dict["amount"] = amount
        if gross_given is not UNSET:
            field_dict["gross_given"] = gross_given

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.money import Money

        d = dict(src_dict)
        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _amount = d.pop("amount", UNSET)
        amount: Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = Money.from_dict(_amount)

        _gross_given = d.pop("gross_given", UNSET)
        gross_given: Money | Unset
        if isinstance(_gross_given, Unset):
            gross_given = UNSET
        else:
            gross_given = Money.from_dict(_gross_given)

        pledge_response = cls(
            field_links=field_links,
            amount=amount,
            gross_given=gross_given,
        )

        pledge_response.additional_properties = d
        return pledge_response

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

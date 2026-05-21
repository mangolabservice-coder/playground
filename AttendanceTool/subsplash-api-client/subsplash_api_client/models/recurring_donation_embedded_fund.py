from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recurring_donation_embedded_fund_parent import RecurringDonationEmbeddedFundParent


T = TypeVar("T", bound="RecurringDonationEmbeddedFund")


@_attrs_define
class RecurringDonationEmbeddedFund:
    """
    Attributes:
        id (UUID | Unset): Primary fund the donation is linked to even if subfund.
        name (str | Unset): Fund name for fund this donation is linked to.
        parent (RecurringDonationEmbeddedFundParent | Unset):
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    parent: RecurringDonationEmbeddedFundParent | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        parent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parent, Unset):
            parent = self.parent.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if parent is not UNSET:
            field_dict["parent"] = parent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recurring_donation_embedded_fund_parent import RecurringDonationEmbeddedFundParent

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _parent = d.pop("parent", UNSET)
        parent: RecurringDonationEmbeddedFundParent | Unset
        if isinstance(_parent, Unset):
            parent = UNSET
        else:
            parent = RecurringDonationEmbeddedFundParent.from_dict(_parent)

        recurring_donation_embedded_fund = cls(
            id=id,
            name=name,
            parent=parent,
        )

        recurring_donation_embedded_fund.additional_properties = d
        return recurring_donation_embedded_fund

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.donation_response_embedded_funds_item_embedded_parent_fund import (
        DonationResponseEmbeddedFundsItemEmbeddedParentFund,
    )


T = TypeVar("T", bound="DonationResponseEmbeddedFundsItemEmbedded")


@_attrs_define
class DonationResponseEmbeddedFundsItemEmbedded:
    """
    Attributes:
        parent_fund (DonationResponseEmbeddedFundsItemEmbeddedParentFund | Unset): The parent of this particular fund.
    """

    parent_fund: DonationResponseEmbeddedFundsItemEmbeddedParentFund | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        parent_fund: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parent_fund, Unset):
            parent_fund = self.parent_fund.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if parent_fund is not UNSET:
            field_dict["parent-fund"] = parent_fund

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.donation_response_embedded_funds_item_embedded_parent_fund import (
            DonationResponseEmbeddedFundsItemEmbeddedParentFund,
        )

        d = dict(src_dict)
        _parent_fund = d.pop("parent-fund", UNSET)
        parent_fund: DonationResponseEmbeddedFundsItemEmbeddedParentFund | Unset
        if isinstance(_parent_fund, Unset):
            parent_fund = UNSET
        else:
            parent_fund = DonationResponseEmbeddedFundsItemEmbeddedParentFund.from_dict(_parent_fund)

        donation_response_embedded_funds_item_embedded = cls(
            parent_fund=parent_fund,
        )

        donation_response_embedded_funds_item_embedded.additional_properties = d
        return donation_response_embedded_funds_item_embedded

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

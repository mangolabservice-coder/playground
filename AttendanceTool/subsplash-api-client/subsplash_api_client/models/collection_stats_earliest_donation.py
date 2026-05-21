from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.collection_stats_earliest_donation_amount import CollectionStatsEarliestDonationAmount


T = TypeVar("T", bound="CollectionStatsEarliestDonation")


@_attrs_define
class CollectionStatsEarliestDonation:
    """
    Attributes:
        amount (CollectionStatsEarliestDonationAmount | Unset):
        created_at (datetime.datetime | Unset):
    """

    amount: CollectionStatsEarliestDonationAmount | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.collection_stats_earliest_donation_amount import CollectionStatsEarliestDonationAmount

        d = dict(src_dict)
        _amount = d.pop("amount", UNSET)
        amount: CollectionStatsEarliestDonationAmount | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = CollectionStatsEarliestDonationAmount.from_dict(_amount)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        collection_stats_earliest_donation = cls(
            amount=amount,
            created_at=created_at,
        )

        collection_stats_earliest_donation.additional_properties = d
        return collection_stats_earliest_donation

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

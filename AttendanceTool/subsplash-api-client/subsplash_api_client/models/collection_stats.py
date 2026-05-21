from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.collection_stats_average_amount import CollectionStatsAverageAmount
    from ..models.collection_stats_earliest_donation import CollectionStatsEarliestDonation
    from ..models.collection_stats_latest_donation import CollectionStatsLatestDonation
    from ..models.collection_stats_total_amount import CollectionStatsTotalAmount
    from ..models.collection_stats_ytd_amount import CollectionStatsYtdAmount


T = TypeVar("T", bound="CollectionStats")


@_attrs_define
class CollectionStats:
    """only included when the Collection-Stats header param is sent

    Attributes:
        average_amount (CollectionStatsAverageAmount | Unset):
        earliest_donation (CollectionStatsEarliestDonation | Unset):
        latest_donation (CollectionStatsLatestDonation | Unset):
        total_amount (CollectionStatsTotalAmount | Unset):
        ytd_amount (CollectionStatsYtdAmount | Unset):
    """

    average_amount: CollectionStatsAverageAmount | Unset = UNSET
    earliest_donation: CollectionStatsEarliestDonation | Unset = UNSET
    latest_donation: CollectionStatsLatestDonation | Unset = UNSET
    total_amount: CollectionStatsTotalAmount | Unset = UNSET
    ytd_amount: CollectionStatsYtdAmount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        average_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.average_amount, Unset):
            average_amount = self.average_amount.to_dict()

        earliest_donation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.earliest_donation, Unset):
            earliest_donation = self.earliest_donation.to_dict()

        latest_donation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_donation, Unset):
            latest_donation = self.latest_donation.to_dict()

        total_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_amount, Unset):
            total_amount = self.total_amount.to_dict()

        ytd_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ytd_amount, Unset):
            ytd_amount = self.ytd_amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if average_amount is not UNSET:
            field_dict["average_amount"] = average_amount
        if earliest_donation is not UNSET:
            field_dict["earliest_donation"] = earliest_donation
        if latest_donation is not UNSET:
            field_dict["latest_donation"] = latest_donation
        if total_amount is not UNSET:
            field_dict["total_amount"] = total_amount
        if ytd_amount is not UNSET:
            field_dict["ytd_amount"] = ytd_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.collection_stats_average_amount import CollectionStatsAverageAmount
        from ..models.collection_stats_earliest_donation import CollectionStatsEarliestDonation
        from ..models.collection_stats_latest_donation import CollectionStatsLatestDonation
        from ..models.collection_stats_total_amount import CollectionStatsTotalAmount
        from ..models.collection_stats_ytd_amount import CollectionStatsYtdAmount

        d = dict(src_dict)
        _average_amount = d.pop("average_amount", UNSET)
        average_amount: CollectionStatsAverageAmount | Unset
        if isinstance(_average_amount, Unset):
            average_amount = UNSET
        else:
            average_amount = CollectionStatsAverageAmount.from_dict(_average_amount)

        _earliest_donation = d.pop("earliest_donation", UNSET)
        earliest_donation: CollectionStatsEarliestDonation | Unset
        if isinstance(_earliest_donation, Unset):
            earliest_donation = UNSET
        else:
            earliest_donation = CollectionStatsEarliestDonation.from_dict(_earliest_donation)

        _latest_donation = d.pop("latest_donation", UNSET)
        latest_donation: CollectionStatsLatestDonation | Unset
        if isinstance(_latest_donation, Unset):
            latest_donation = UNSET
        else:
            latest_donation = CollectionStatsLatestDonation.from_dict(_latest_donation)

        _total_amount = d.pop("total_amount", UNSET)
        total_amount: CollectionStatsTotalAmount | Unset
        if isinstance(_total_amount, Unset):
            total_amount = UNSET
        else:
            total_amount = CollectionStatsTotalAmount.from_dict(_total_amount)

        _ytd_amount = d.pop("ytd_amount", UNSET)
        ytd_amount: CollectionStatsYtdAmount | Unset
        if isinstance(_ytd_amount, Unset):
            ytd_amount = UNSET
        else:
            ytd_amount = CollectionStatsYtdAmount.from_dict(_ytd_amount)

        collection_stats = cls(
            average_amount=average_amount,
            earliest_donation=earliest_donation,
            latest_donation=latest_donation,
            total_amount=total_amount,
            ytd_amount=ytd_amount,
        )

        collection_stats.additional_properties = d
        return collection_stats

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

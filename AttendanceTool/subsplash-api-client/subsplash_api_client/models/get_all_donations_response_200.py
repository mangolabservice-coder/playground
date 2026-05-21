from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.collection_links import CollectionLinks
    from ..models.collection_stats import CollectionStats
    from ..models.get_all_donations_response_200_embedded import GetAllDonationsResponse200Embedded


T = TypeVar("T", bound="GetAllDonationsResponse200")


@_attrs_define
class GetAllDonationsResponse200:
    """
    Attributes:
        count (int | Unset): Number of resources on current page.
        total (int | Unset): Total number of resources across all pages.
        field_embedded (GetAllDonationsResponse200Embedded | Unset):
        field_links (CollectionLinks | Unset):
        stats (CollectionStats | Unset): only included when the Collection-Stats header param is sent
    """

    count: int | Unset = UNSET
    total: int | Unset = UNSET
    field_embedded: GetAllDonationsResponse200Embedded | Unset = UNSET
    field_links: CollectionLinks | Unset = UNSET
    stats: CollectionStats | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        total = self.total

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if total is not UNSET:
            field_dict["total"] = total
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if stats is not UNSET:
            field_dict["stats"] = stats

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.collection_links import CollectionLinks
        from ..models.collection_stats import CollectionStats
        from ..models.get_all_donations_response_200_embedded import GetAllDonationsResponse200Embedded

        d = dict(src_dict)
        count = d.pop("count", UNSET)

        total = d.pop("total", UNSET)

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: GetAllDonationsResponse200Embedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = GetAllDonationsResponse200Embedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: CollectionLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = CollectionLinks.from_dict(_field_links)

        _stats = d.pop("stats", UNSET)
        stats: CollectionStats | Unset
        if isinstance(_stats, Unset):
            stats = UNSET
        else:
            stats = CollectionStats.from_dict(_stats)

        get_all_donations_response_200 = cls(
            count=count,
            total=total,
            field_embedded=field_embedded,
            field_links=field_links,
            stats=stats,
        )

        get_all_donations_response_200.additional_properties = d
        return get_all_donations_response_200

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

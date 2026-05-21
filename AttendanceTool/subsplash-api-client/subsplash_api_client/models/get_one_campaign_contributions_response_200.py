from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campaign_info import CampaignInfo
    from ..models.get_one_campaign_contributions_response_200_embedded import (
        GetOneCampaignContributionsResponse200Embedded,
    )
    from ..models.links import Links


T = TypeVar("T", bound="GetOneCampaignContributionsResponse200")


@_attrs_define
class GetOneCampaignContributionsResponse200:
    """
    Attributes:
        field_embedded (GetOneCampaignContributionsResponse200Embedded | Unset):
        field_links (Links | Unset):
        campaign_info (CampaignInfo | Unset): An aggregation of data for the given campaign.
        count (int | Unset): Number of contributions on current page. Example: 1.
        total (int | Unset): Total number of pledges for the campaign, regardless of filters. Example: 1.
    """

    field_embedded: GetOneCampaignContributionsResponse200Embedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    campaign_info: CampaignInfo | Unset = UNSET
    count: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        campaign_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.campaign_info, Unset):
            campaign_info = self.campaign_info.to_dict()

        count = self.count

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if campaign_info is not UNSET:
            field_dict["campaign_info"] = campaign_info
        if count is not UNSET:
            field_dict["count"] = count
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_info import CampaignInfo
        from ..models.get_one_campaign_contributions_response_200_embedded import (
            GetOneCampaignContributionsResponse200Embedded,
        )
        from ..models.links import Links

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: GetOneCampaignContributionsResponse200Embedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = GetOneCampaignContributionsResponse200Embedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _campaign_info = d.pop("campaign_info", UNSET)
        campaign_info: CampaignInfo | Unset
        if isinstance(_campaign_info, Unset):
            campaign_info = UNSET
        else:
            campaign_info = CampaignInfo.from_dict(_campaign_info)

        count = d.pop("count", UNSET)

        total = d.pop("total", UNSET)

        get_one_campaign_contributions_response_200 = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            campaign_info=campaign_info,
            count=count,
            total=total,
        )

        get_one_campaign_contributions_response_200.additional_properties = d
        return get_one_campaign_contributions_response_200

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campaign_contribution import CampaignContribution


T = TypeVar("T", bound="GetOneCampaignContributionsResponse200Embedded")


@_attrs_define
class GetOneCampaignContributionsResponse200Embedded:
    """
    Attributes:
        contributions (list[CampaignContribution] | Unset):
    """

    contributions: list[CampaignContribution] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contributions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contributions, Unset):
            contributions = []
            for contributions_item_data in self.contributions:
                contributions_item = contributions_item_data.to_dict()
                contributions.append(contributions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contributions is not UNSET:
            field_dict["contributions"] = contributions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_contribution import CampaignContribution

        d = dict(src_dict)
        _contributions = d.pop("contributions", UNSET)
        contributions: list[CampaignContribution] | Unset = UNSET
        if _contributions is not UNSET:
            contributions = []
            for contributions_item_data in _contributions:
                contributions_item = CampaignContribution.from_dict(contributions_item_data)

                contributions.append(contributions_item)

        get_one_campaign_contributions_response_200_embedded = cls(
            contributions=contributions,
        )

        get_one_campaign_contributions_response_200_embedded.additional_properties = d
        return get_one_campaign_contributions_response_200_embedded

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

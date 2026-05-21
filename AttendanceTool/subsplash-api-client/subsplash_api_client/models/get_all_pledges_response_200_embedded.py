from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pledge_response import PledgeResponse


T = TypeVar("T", bound="GetAllPledgesResponse200Embedded")


@_attrs_define
class GetAllPledgesResponse200Embedded:
    """
    Attributes:
        pledges (list[PledgeResponse] | Unset):
    """

    pledges: list[PledgeResponse] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pledges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pledges, Unset):
            pledges = []
            for pledges_item_data in self.pledges:
                pledges_item = pledges_item_data.to_dict()
                pledges.append(pledges_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pledges is not UNSET:
            field_dict["pledges"] = pledges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pledge_response import PledgeResponse

        d = dict(src_dict)
        _pledges = d.pop("pledges", UNSET)
        pledges: list[PledgeResponse] | Unset = UNSET
        if _pledges is not UNSET:
            pledges = []
            for pledges_item_data in _pledges:
                pledges_item = PledgeResponse.from_dict(pledges_item_data)

                pledges.append(pledges_item)

        get_all_pledges_response_200_embedded = cls(
            pledges=pledges,
        )

        get_all_pledges_response_200_embedded.additional_properties = d
        return get_all_pledges_response_200_embedded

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

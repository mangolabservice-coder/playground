from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campus_embedded_funds_item import CampusEmbeddedFundsItem


T = TypeVar("T", bound="CampusEmbedded")


@_attrs_define
class CampusEmbedded:
    """The embedded resources on a campus.

    Attributes:
        funds (list[CampusEmbeddedFundsItem] | Unset): A sorted array of funds that are available to the campus.
    """

    funds: list[CampusEmbeddedFundsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        funds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.funds, Unset):
            funds = []
            for funds_item_data in self.funds:
                funds_item = funds_item_data.to_dict()
                funds.append(funds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if funds is not UNSET:
            field_dict["funds"] = funds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campus_embedded_funds_item import CampusEmbeddedFundsItem

        d = dict(src_dict)
        _funds = d.pop("funds", UNSET)
        funds: list[CampusEmbeddedFundsItem] | Unset = UNSET
        if _funds is not UNSET:
            funds = []
            for funds_item_data in _funds:
                funds_item = CampusEmbeddedFundsItem.from_dict(funds_item_data)

                funds.append(funds_item)

        campus_embedded = cls(
            funds=funds,
        )

        campus_embedded.additional_properties = d
        return campus_embedded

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

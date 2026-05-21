from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.donation_response_embedded_funds_item_embedded import DonationResponseEmbeddedFundsItemEmbedded


T = TypeVar("T", bound="DonationResponseEmbeddedFundsItem")


@_attrs_define
class DonationResponseEmbeddedFundsItem:
    """The fund this donation belongs to.

    Attributes:
        field_embedded (DonationResponseEmbeddedFundsItemEmbedded | Unset):
        id (UUID | Unset): Unique identifier for the resource.
        name (str | Unset): The name of the fund.
    """

    field_embedded: DonationResponseEmbeddedFundsItemEmbedded | Unset = UNSET
    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.donation_response_embedded_funds_item_embedded import DonationResponseEmbeddedFundsItemEmbedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: DonationResponseEmbeddedFundsItemEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = DonationResponseEmbeddedFundsItemEmbedded.from_dict(_field_embedded)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        donation_response_embedded_funds_item = cls(
            field_embedded=field_embedded,
            id=id,
            name=name,
        )

        donation_response_embedded_funds_item.additional_properties = d
        return donation_response_embedded_funds_item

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

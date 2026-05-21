from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecurringDonationEmbeddedOrg")


@_attrs_define
class RecurringDonationEmbeddedOrg:
    """Wallet API Client object.

    Attributes:
        bc_id (int | Unset): Wallet legacy database id for backwards compatibility.
        id (UUID | Unset):
        time_zone (str | Unset): Time zone for the given client in the IANA standard format, useful for making sure
            dates are shown in the client timezone instead of UTC.
    """

    bc_id: int | Unset = UNSET
    id: UUID | Unset = UNSET
    time_zone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bc_id = self.bc_id

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bc_id is not UNSET:
            field_dict["bc_id"] = bc_id
        if id is not UNSET:
            field_dict["id"] = id
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bc_id = d.pop("bc_id", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        time_zone = d.pop("time_zone", UNSET)

        recurring_donation_embedded_org = cls(
            bc_id=bc_id,
            id=id,
            time_zone=time_zone,
        )

        recurring_donation_embedded_org.additional_properties = d
        return recurring_donation_embedded_org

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="DonationResponseEmbeddedTransfer")


@_attrs_define
class DonationResponseEmbeddedTransfer:
    """
    Attributes:
        created_at (datetime.datetime | Unset): Moment when the transfer was created in UTC.
        id (UUID | Unset): The unique identifier for this transfer. Example: ec194b59-9fe2-4a2e-8c1d-91d0c32f8e5c.
        short_id (int | Unset): A more human friendly, short, unique, integer id for the Transfer. Example: 12345.
    """

    created_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    short_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        short_id = self.short_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if short_id is not UNSET:
            field_dict["short_id"] = short_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        short_id = d.pop("short_id", UNSET)

        donation_response_embedded_transfer = cls(
            created_at=created_at,
            id=id,
            short_id=short_id,
        )

        donation_response_embedded_transfer.additional_properties = d
        return donation_response_embedded_transfer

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

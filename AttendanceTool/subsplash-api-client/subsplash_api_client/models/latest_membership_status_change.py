from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.latest_membership_status_change_status import (
    LatestMembershipStatusChangeStatus,
    check_latest_membership_status_change_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="LatestMembershipStatusChange")


@_attrs_define
class LatestMembershipStatusChange:
    """A LatestMembershipStatusChange is a resource that represents the most recent Membership Status Change for a given
    Profile.

        Attributes:
            effective_on (datetime.date | Unset): The date the membership status change took place.
            id (UUID | Unset): Unique identifier for the resource.
            status (LatestMembershipStatusChangeStatus | Unset): The name of the membership status to which the profile was
                changed. `null` means the status is unknown.
    """

    effective_on: datetime.date | Unset = UNSET
    id: UUID | Unset = UNSET
    status: LatestMembershipStatusChangeStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        effective_on: str | Unset = UNSET
        if not isinstance(self.effective_on, Unset):
            effective_on = self.effective_on.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if effective_on is not UNSET:
            field_dict["effective_on"] = effective_on
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _effective_on = d.pop("effective_on", UNSET)
        effective_on: datetime.date | Unset
        if isinstance(_effective_on, Unset):
            effective_on = UNSET
        else:
            effective_on = isoparse(_effective_on).date()

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _status = d.pop("status", UNSET)
        status: LatestMembershipStatusChangeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_latest_membership_status_change_status(_status)

        latest_membership_status_change = cls(
            effective_on=effective_on,
            id=id,
            status=status,
        )

        latest_membership_status_change.additional_properties = d
        return latest_membership_status_change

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

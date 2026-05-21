from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adjustment_summary_changes_item import AdjustmentSummaryChangesItem
    from ..models.adjustment_summary_user import AdjustmentSummaryUser


T = TypeVar("T", bound="AdjustmentSummary")


@_attrs_define
class AdjustmentSummary:
    """A summary of the adjustments made in a semi-human-readable format

    Attributes:
        changes (list[AdjustmentSummaryChangesItem] | Unset): A collection of changes derived from the adjustments
        created_at (datetime.datetime | Unset): Moment when the adjustment was created in UTC.
        user (AdjustmentSummaryUser | Unset): The user who initiated the change
    """

    changes: list[AdjustmentSummaryChangesItem] | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    user: AdjustmentSummaryUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changes is not UNSET:
            field_dict["changes"] = changes
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adjustment_summary_changes_item import AdjustmentSummaryChangesItem
        from ..models.adjustment_summary_user import AdjustmentSummaryUser

        d = dict(src_dict)
        _changes = d.pop("changes", UNSET)
        changes: list[AdjustmentSummaryChangesItem] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = AdjustmentSummaryChangesItem.from_dict(changes_item_data)

                changes.append(changes_item)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _user = d.pop("user", UNSET)
        user: AdjustmentSummaryUser | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = AdjustmentSummaryUser.from_dict(_user)

        adjustment_summary = cls(
            changes=changes,
            created_at=created_at,
            user=user,
        )

        adjustment_summary.additional_properties = d
        return adjustment_summary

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.batch_state import BatchState, check_batch_state
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.batch_embedded import BatchEmbedded
    from ..models.money import Money


T = TypeVar("T", bound="Batch")


@_attrs_define
class Batch:
    """A batch is a collection of donations typically organized by the name of the batch. Batches also provide a summary of
    data for the collection of donations.

        Attributes:
            field_embedded (BatchEmbedded | Unset): The embedded resources on a batch.
            committed_at (datetime.datetime | Unset): Moment when the resource was committed in UTC.
            created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
            designation_count (int | Unset): The computed number of designations in this batch. Example: 3.
            donation_count (int | Unset): The computed number of donations in this batch. Example: 3.
            id (UUID | Unset): The unique identifier for this batch. Example: e15ec359-1959-4b8e-a3f5-379d413e67d3.
            imported (bool | Unset): Whether or not the batch was imported.
            name (str | Unset): The name of the batch. Example: Sunny City First Service.
            org_key (str | Unset): The organization to whom this batch belongs. Example: SUBSPLSH.
            state (BatchState | Unset): The state of the batch. Example: in_progress.
            total (Money | Unset): An object representing a monetary value with a value and currency units.
            updated_at (datetime.datetime | Unset): Moment when the resource was most recently updated in UTC.
    """

    field_embedded: BatchEmbedded | Unset = UNSET
    committed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    designation_count: int | Unset = UNSET
    donation_count: int | Unset = UNSET
    id: UUID | Unset = UNSET
    imported: bool | Unset = UNSET
    name: str | Unset = UNSET
    org_key: str | Unset = UNSET
    state: BatchState | Unset = UNSET
    total: Money | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        committed_at: str | Unset = UNSET
        if not isinstance(self.committed_at, Unset):
            committed_at = self.committed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        designation_count = self.designation_count

        donation_count = self.donation_count

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        imported = self.imported

        name = self.name

        org_key = self.org_key

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if committed_at is not UNSET:
            field_dict["committed_at"] = committed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if designation_count is not UNSET:
            field_dict["designation_count"] = designation_count
        if donation_count is not UNSET:
            field_dict["donation_count"] = donation_count
        if id is not UNSET:
            field_dict["id"] = id
        if imported is not UNSET:
            field_dict["imported"] = imported
        if name is not UNSET:
            field_dict["name"] = name
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if state is not UNSET:
            field_dict["state"] = state
        if total is not UNSET:
            field_dict["total"] = total
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.batch_embedded import BatchEmbedded
        from ..models.money import Money

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: BatchEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = BatchEmbedded.from_dict(_field_embedded)

        _committed_at = d.pop("committed_at", UNSET)
        committed_at: datetime.datetime | Unset
        if isinstance(_committed_at, Unset):
            committed_at = UNSET
        else:
            committed_at = isoparse(_committed_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        designation_count = d.pop("designation_count", UNSET)

        donation_count = d.pop("donation_count", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        imported = d.pop("imported", UNSET)

        name = d.pop("name", UNSET)

        org_key = d.pop("org_key", UNSET)

        _state = d.pop("state", UNSET)
        state: BatchState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_batch_state(_state)

        _total = d.pop("total", UNSET)
        total: Money | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = Money.from_dict(_total)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        batch = cls(
            field_embedded=field_embedded,
            committed_at=committed_at,
            created_at=created_at,
            designation_count=designation_count,
            donation_count=donation_count,
            id=id,
            imported=imported,
            name=name,
            org_key=org_key,
            state=state,
            total=total,
            updated_at=updated_at,
        )

        batch.additional_properties = d
        return batch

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

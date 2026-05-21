from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.refund_reason import RefundReason, check_refund_reason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.refund_embedded import RefundEmbedded


T = TypeVar("T", bound="Refund")


@_attrs_define
class Refund:
    """A refund is a reversal of a payment that was previously been created but not yet fully refunded. Funds are
    transferred back to the payment instrument that was originally charged. A refund is primarily performed on a payment
    via the giving dashboard from a client account.

        Attributes:
            field_embedded (RefundEmbedded | Unset): Embedded resources.
            field_links (Links | Unset):
            amount (int | Unset): The amount of funds transferred for the payment in whole units of the smallest unit of
                measure for the specified currency.
            created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
            external_id (str | Unset): The identifier for the refund in the payfac.
                 Example: pyr_1234567890ABCabcABCabcaB.
            id (UUID | Unset): Unique identifier for the resource.
            internal_notes (str | Unset): Free form notes concerning this refund that are only visible to clients.
            local_created_at (datetime.datetime | Unset): Moment when the refund occurred in the timezone set for the
                Organization.
            public_notes (str | Unset): Free form notes concerning this refund that are sent to the end user.
            reason (RefundReason | Unset): The reason for the refund given by the customer. Default:
                'requested_by_customer'.
            updated_at (datetime.datetime | Unset): Moment when the resource was updated most recently.
    """

    field_embedded: RefundEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    amount: int | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    external_id: str | Unset = UNSET
    id: UUID | Unset = UNSET
    internal_notes: str | Unset = UNSET
    local_created_at: datetime.datetime | Unset = UNSET
    public_notes: str | Unset = UNSET
    reason: RefundReason | Unset = "requested_by_customer"
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        amount = self.amount

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        external_id = self.external_id

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        internal_notes = self.internal_notes

        local_created_at: str | Unset = UNSET
        if not isinstance(self.local_created_at, Unset):
            local_created_at = self.local_created_at.isoformat()

        public_notes = self.public_notes

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if amount is not UNSET:
            field_dict["amount"] = amount
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if id is not UNSET:
            field_dict["id"] = id
        if internal_notes is not UNSET:
            field_dict["internal_notes"] = internal_notes
        if local_created_at is not UNSET:
            field_dict["local_created_at"] = local_created_at
        if public_notes is not UNSET:
            field_dict["public_notes"] = public_notes
        if reason is not UNSET:
            field_dict["reason"] = reason
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.refund_embedded import RefundEmbedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: RefundEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = RefundEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        amount = d.pop("amount", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        external_id = d.pop("external_id", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        internal_notes = d.pop("internal_notes", UNSET)

        _local_created_at = d.pop("local_created_at", UNSET)
        local_created_at: datetime.datetime | Unset
        if isinstance(_local_created_at, Unset):
            local_created_at = UNSET
        else:
            local_created_at = isoparse(_local_created_at)

        public_notes = d.pop("public_notes", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: RefundReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_refund_reason(_reason)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        refund = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            amount=amount,
            created_at=created_at,
            external_id=external_id,
            id=id,
            internal_notes=internal_notes,
            local_created_at=local_created_at,
            public_notes=public_notes,
            reason=reason,
            updated_at=updated_at,
        )

        refund.additional_properties = d
        return refund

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

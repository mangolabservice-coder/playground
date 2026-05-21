from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.submission_embedded import SubmissionEmbedded
    from ..models.submission_unit_amount import SubmissionUnitAmount


T = TypeVar("T", bound="Submission")


@_attrs_define
class Submission:
    """The submission resource represents the successful filling out of a payment form's required information and
    processing of a payment, and record of the associated information entered by the end user.

        Attributes:
            field_embedded (SubmissionEmbedded | Unset): Embedded resources.
            field_links (Links | Unset):
            created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
            email (str | Unset): The email address of the user who submitted the submission.
            first_name (str | Unset): The first name of the user who submitted the submission.
            full_name (str | Unset): The full name of the user who submitted the submission.
            id (UUID | Unset): Unique identifier for the resource.
            last_name (str | Unset): The last name of the user who submitted the submission.
            org_key (str | Unset): The identifier for the owning organization.
            quantity (int | Unset): The selected quantity for the submission.
            short_id (int | Unset): A randomly generated integer ID used to identify the submission. Also referred to as the
                Order ID. This value is an unsigned 64-bit integer.
            tax_rate (int | Unset): The integer value of the taxation rate for the payment in units of thousandths of a
                percent.

                Note: If the tax_rate is passed during Submission creation, it is compared with what the backend will calculate
                to validate that the payment won't be charging a different amount from what the submitter is expecting.
                 Default: 0.
            unit_amount (SubmissionUnitAmount | Unset): The integer amount charged per unit sold in whole units of the
                smallest unit of measure for the specified currency.

                Note: If this amount is used during Submission creation, it is compared with what the backend will calculate to
                validate that the payment won't be charging a different amount from what the submitter is expecting.
    """

    field_embedded: SubmissionEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    full_name: str | Unset = UNSET
    id: UUID | Unset = UNSET
    last_name: str | Unset = UNSET
    org_key: str | Unset = UNSET
    quantity: int | Unset = UNSET
    short_id: int | Unset = UNSET
    tax_rate: int | Unset = 0
    unit_amount: SubmissionUnitAmount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        email = self.email

        first_name = self.first_name

        full_name = self.full_name

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_name = self.last_name

        org_key = self.org_key

        quantity = self.quantity

        short_id = self.short_id

        tax_rate = self.tax_rate

        unit_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unit_amount, Unset):
            unit_amount = self.unit_amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if id is not UNSET:
            field_dict["id"] = id
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if unit_amount is not UNSET:
            field_dict["unit_amount"] = unit_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.submission_embedded import SubmissionEmbedded
        from ..models.submission_unit_amount import SubmissionUnitAmount

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: SubmissionEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = SubmissionEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        full_name = d.pop("full_name", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        last_name = d.pop("last_name", UNSET)

        org_key = d.pop("org_key", UNSET)

        quantity = d.pop("quantity", UNSET)

        short_id = d.pop("short_id", UNSET)

        tax_rate = d.pop("tax_rate", UNSET)

        _unit_amount = d.pop("unit_amount", UNSET)
        unit_amount: SubmissionUnitAmount | Unset
        if isinstance(_unit_amount, Unset):
            unit_amount = UNSET
        else:
            unit_amount = SubmissionUnitAmount.from_dict(_unit_amount)

        submission = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            created_at=created_at,
            email=email,
            first_name=first_name,
            full_name=full_name,
            id=id,
            last_name=last_name,
            org_key=org_key,
            quantity=quantity,
            short_id=short_id,
            tax_rate=tax_rate,
            unit_amount=unit_amount,
        )

        submission.additional_properties = d
        return submission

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

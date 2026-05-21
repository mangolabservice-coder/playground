from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.donation_response_frequency import DonationResponseFrequency, check_donation_response_frequency
from ..models.donation_response_status import DonationResponseStatus, check_donation_response_status
from ..models.instrument_type import InstrumentType, check_instrument_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.designation import Designation
    from ..models.donation_response_embedded import DonationResponseEmbedded
    from ..models.links import Links
    from ..models.money import Money


T = TypeVar("T", bound="DonationResponse")


@_attrs_define
class DonationResponse:
    """
    Attributes:
        field_embedded (DonationResponseEmbedded | Unset):
        field_links (Links | Unset):
        auth_date (datetime.datetime | Unset): Date the donation was received for donation entries, or the moment an ACH
            or card transaction was authorized.
        check_number (str | Unset): Only used for check gifts. Example: 4001.
        created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
        designations (list[Designation] | Unset): A designation is a way for a user to specify that a percentage of
            their total gift will be directed towards a particular fund and campus.
        donor_covered_fees (bool | Unset): Whether or not the donor decided to cover the processing fees.
        frequency (DonationResponseFrequency | Unset): The frequency of the donation indicates if the donation came from
            a recurring gift or one time gift.
        has_adjustments (bool | Unset): Whether or not this donation has been modified. Example: True.
        id (UUID | Unset): The ID of the donation. Example: 69920afb-7a8c-7de4-906d-5340e76fa328.
        instrument_description (str | Unset): Optional details about the payment method (instrument_type) used. Example
            for Cash equivalent might be `30 shares of Apple stock`
        instrument_type (InstrumentType | Unset): The type of payment instrument (e.g., Cash, Check, Other, etc.).
            Example: Check.
        internal_notes (str | Unset): Notes left by the dashboard user. Example: Check failed to clear.
        memo (str | Unset): An optional message from the user. Example: Thank you!.
        org_key (str | Unset): The identifier for the owning organization. Example: BUSINESS.
        short_id (int | Unset): A more human friendly, short, unique, integer id for the Donation. Example: 10.
        status (DonationResponseStatus | Unset): The current status or state of the donation.

            - `paid`: An online donation that has been successfully transferred to the client's bank account.
            - `batched`: An offline donation that has been batched successfully.
            - `transfer pending`: An online donation that has been processed and is waiting to be transferred to a client's
            bank account.
            - `pending`: A donation that is currently processing or awaiting capture.
            - `failed`: A donation that has failed.
            - `refunded`: A donation that has been refunded.
            - `partial refund`: A donation that has been partially refunded.
            - `disputed`: An online donation that has been disputed by the donor as possible fraud/theft.
            - `deleted`: A donation that has been deleted.
             Example: pending.
        total_amount (Money | Unset): An object representing a monetary value with a value and currency units.
        total_fee (Money | Unset): An object representing a monetary value with a value and currency units.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated in UTC.
    """

    field_embedded: DonationResponseEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    auth_date: datetime.datetime | Unset = UNSET
    check_number: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    designations: list[Designation] | Unset = UNSET
    donor_covered_fees: bool | Unset = UNSET
    frequency: DonationResponseFrequency | Unset = UNSET
    has_adjustments: bool | Unset = UNSET
    id: UUID | Unset = UNSET
    instrument_description: str | Unset = UNSET
    instrument_type: InstrumentType | Unset = UNSET
    internal_notes: str | Unset = UNSET
    memo: str | Unset = UNSET
    org_key: str | Unset = UNSET
    short_id: int | Unset = UNSET
    status: DonationResponseStatus | Unset = UNSET
    total_amount: Money | Unset = UNSET
    total_fee: Money | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        auth_date: str | Unset = UNSET
        if not isinstance(self.auth_date, Unset):
            auth_date = self.auth_date.isoformat()

        check_number = self.check_number

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        designations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.designations, Unset):
            designations = []
            for componentsschemas_designations_item_data in self.designations:
                componentsschemas_designations_item = componentsschemas_designations_item_data.to_dict()
                designations.append(componentsschemas_designations_item)

        donor_covered_fees = self.donor_covered_fees

        frequency: str | Unset = UNSET
        if not isinstance(self.frequency, Unset):
            frequency = self.frequency

        has_adjustments = self.has_adjustments

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        instrument_description = self.instrument_description

        instrument_type: str | Unset = UNSET
        if not isinstance(self.instrument_type, Unset):
            instrument_type = self.instrument_type

        internal_notes = self.internal_notes

        memo = self.memo

        org_key = self.org_key

        short_id = self.short_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        total_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_amount, Unset):
            total_amount = self.total_amount.to_dict()

        total_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_fee, Unset):
            total_fee = self.total_fee.to_dict()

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
        if auth_date is not UNSET:
            field_dict["auth_date"] = auth_date
        if check_number is not UNSET:
            field_dict["check_number"] = check_number
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if designations is not UNSET:
            field_dict["designations"] = designations
        if donor_covered_fees is not UNSET:
            field_dict["donor_covered_fees"] = donor_covered_fees
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if has_adjustments is not UNSET:
            field_dict["has_adjustments"] = has_adjustments
        if id is not UNSET:
            field_dict["id"] = id
        if instrument_description is not UNSET:
            field_dict["instrument_description"] = instrument_description
        if instrument_type is not UNSET:
            field_dict["instrument_type"] = instrument_type
        if internal_notes is not UNSET:
            field_dict["internal_notes"] = internal_notes
        if memo is not UNSET:
            field_dict["memo"] = memo
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if status is not UNSET:
            field_dict["status"] = status
        if total_amount is not UNSET:
            field_dict["total_amount"] = total_amount
        if total_fee is not UNSET:
            field_dict["total_fee"] = total_fee
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.designation import Designation
        from ..models.donation_response_embedded import DonationResponseEmbedded
        from ..models.links import Links
        from ..models.money import Money

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: DonationResponseEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = DonationResponseEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _auth_date = d.pop("auth_date", UNSET)
        auth_date: datetime.datetime | Unset
        if isinstance(_auth_date, Unset):
            auth_date = UNSET
        else:
            auth_date = isoparse(_auth_date)

        check_number = d.pop("check_number", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _designations = d.pop("designations", UNSET)
        designations: list[Designation] | Unset = UNSET
        if _designations is not UNSET:
            designations = []
            for componentsschemas_designations_item_data in _designations:
                componentsschemas_designations_item = Designation.from_dict(componentsschemas_designations_item_data)

                designations.append(componentsschemas_designations_item)

        donor_covered_fees = d.pop("donor_covered_fees", UNSET)

        _frequency = d.pop("frequency", UNSET)
        frequency: DonationResponseFrequency | Unset
        if isinstance(_frequency, Unset):
            frequency = UNSET
        else:
            frequency = check_donation_response_frequency(_frequency)

        has_adjustments = d.pop("has_adjustments", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        instrument_description = d.pop("instrument_description", UNSET)

        _instrument_type = d.pop("instrument_type", UNSET)
        instrument_type: InstrumentType | Unset
        if isinstance(_instrument_type, Unset):
            instrument_type = UNSET
        else:
            instrument_type = check_instrument_type(_instrument_type)

        internal_notes = d.pop("internal_notes", UNSET)

        memo = d.pop("memo", UNSET)

        org_key = d.pop("org_key", UNSET)

        short_id = d.pop("short_id", UNSET)

        _status = d.pop("status", UNSET)
        status: DonationResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_donation_response_status(_status)

        _total_amount = d.pop("total_amount", UNSET)
        total_amount: Money | Unset
        if isinstance(_total_amount, Unset):
            total_amount = UNSET
        else:
            total_amount = Money.from_dict(_total_amount)

        _total_fee = d.pop("total_fee", UNSET)
        total_fee: Money | Unset
        if isinstance(_total_fee, Unset):
            total_fee = UNSET
        else:
            total_fee = Money.from_dict(_total_fee)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        donation_response = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            auth_date=auth_date,
            check_number=check_number,
            created_at=created_at,
            designations=designations,
            donor_covered_fees=donor_covered_fees,
            frequency=frequency,
            has_adjustments=has_adjustments,
            id=id,
            instrument_description=instrument_description,
            instrument_type=instrument_type,
            internal_notes=internal_notes,
            memo=memo,
            org_key=org_key,
            short_id=short_id,
            status=status,
            total_amount=total_amount,
            total_fee=total_fee,
            updated_at=updated_at,
        )

        donation_response.additional_properties = d
        return donation_response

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

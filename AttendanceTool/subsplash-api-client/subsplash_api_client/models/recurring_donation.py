from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.recurring_donation_status import RecurringDonationStatus, check_recurring_donation_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.designation import Designation
    from ..models.recurring_donation_embedded import RecurringDonationEmbedded


T = TypeVar("T", bound="RecurringDonation")


@_attrs_define
class RecurringDonation:
    """Representation of a recurring gift/donation to a given client and app, from a given donor with specifications for
    start date, frequency, interval etc.  This is a conceptual model representation of the give and recurring
    time_trigger currently in the wallet bc tables.

        Attributes:
            field_embedded (RecurringDonationEmbedded | Unset):
            amount (int | Unset): Total amount for this RecurringDonation in decimal format, to two decimal places.
            app_key (str | Unset): Six character app code.
            created_at (datetime.datetime | Unset): Date this recurring gift was created (ts_created in time_trigger
                record).
            currency (str | Unset): The currency of the above amount (currently only "USD" and "CAD" are supported).
            description (str | Unset): A human-readable description of the RRULE
            designations (list[Designation] | Unset): A designation is a way for a user to specify that a percentage of
                their total gift will be directed towards a particular fund and campus.
            donor_covered_fee (bool | Unset): Flag indicating if the donor opted to cover fees.
            donor_memo (str | Unset): optional donor memo they can add as a note to any donation or recurring donation.
            id (UUID | Unset): The unique identifier for this recurring donation.
            is_paused (bool | Unset): True when the recurring gift is paused (`time_triggers.flags` includes the paused bit,
                documented as the "c" flag).
            last_processed_at (datetime.datetime | Unset): References the most recent gift date related to this recurring
                donation.
            next_process_at (datetime.datetime | Unset): The next date/time this RecurringDonation should process (basically
                becomes the "start date" of the specified recurrence rule).
            org_key (str | Unset): The identifier for the owning organization. Example: SUBSPLSH.
            recurrence_rule (str | Unset): RRULE specification string containing the parameters for the recurring donation
                rules such as "FREQ=MONTHLY;BYMONTHDAY=15;INTERVAL=1".
            scheduler_migrated (bool | Unset): Indicates whether this recurring donation has been migrated to the new
                Donation Scheduler system. Exposed to support migration verification and debugging.
            short_id (int | Unset): A shorter identifier for this recurring donation.
            status (RecurringDonationStatus | Unset): Status indicates the current state of the `RecurringDonation`.

                `active` recurring donations are recurring donations that will process at the time of the `next_processed_at`
                date.

                `canceled` recurring donations are recurring donations that have been stopped by the end user or potentially an
                admin or employee.

                `failed` recurring donations are recurring donations that encountered an error while processing the transaction.
                This error could have come from the payfac (i.e Stripe) or within another Subsplash service.
                 Default: 'active'.
            updated_at (datetime.datetime | Unset): Moment when the resource was most recently updated in UTC.
    """

    field_embedded: RecurringDonationEmbedded | Unset = UNSET
    amount: int | Unset = UNSET
    app_key: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    currency: str | Unset = UNSET
    description: str | Unset = UNSET
    designations: list[Designation] | Unset = UNSET
    donor_covered_fee: bool | Unset = UNSET
    donor_memo: str | Unset = UNSET
    id: UUID | Unset = UNSET
    is_paused: bool | Unset = UNSET
    last_processed_at: datetime.datetime | Unset = UNSET
    next_process_at: datetime.datetime | Unset = UNSET
    org_key: str | Unset = UNSET
    recurrence_rule: str | Unset = UNSET
    scheduler_migrated: bool | Unset = UNSET
    short_id: int | Unset = UNSET
    status: RecurringDonationStatus | Unset = "active"
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        amount = self.amount

        app_key = self.app_key

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        currency = self.currency

        description = self.description

        designations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.designations, Unset):
            designations = []
            for componentsschemas_designations_item_data in self.designations:
                componentsschemas_designations_item = componentsschemas_designations_item_data.to_dict()
                designations.append(componentsschemas_designations_item)

        donor_covered_fee = self.donor_covered_fee

        donor_memo = self.donor_memo

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        is_paused = self.is_paused

        last_processed_at: str | Unset = UNSET
        if not isinstance(self.last_processed_at, Unset):
            last_processed_at = self.last_processed_at.isoformat()

        next_process_at: str | Unset = UNSET
        if not isinstance(self.next_process_at, Unset):
            next_process_at = self.next_process_at.isoformat()

        org_key = self.org_key

        recurrence_rule = self.recurrence_rule

        scheduler_migrated = self.scheduler_migrated

        short_id = self.short_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if amount is not UNSET:
            field_dict["amount"] = amount
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if description is not UNSET:
            field_dict["description"] = description
        if designations is not UNSET:
            field_dict["designations"] = designations
        if donor_covered_fee is not UNSET:
            field_dict["donor_covered_fee"] = donor_covered_fee
        if donor_memo is not UNSET:
            field_dict["donor_memo"] = donor_memo
        if id is not UNSET:
            field_dict["id"] = id
        if is_paused is not UNSET:
            field_dict["is_paused"] = is_paused
        if last_processed_at is not UNSET:
            field_dict["last_processed_at"] = last_processed_at
        if next_process_at is not UNSET:
            field_dict["next_process_at"] = next_process_at
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if recurrence_rule is not UNSET:
            field_dict["recurrence_rule"] = recurrence_rule
        if scheduler_migrated is not UNSET:
            field_dict["scheduler_migrated"] = scheduler_migrated
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.designation import Designation
        from ..models.recurring_donation_embedded import RecurringDonationEmbedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: RecurringDonationEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = RecurringDonationEmbedded.from_dict(_field_embedded)

        amount = d.pop("amount", UNSET)

        app_key = d.pop("app_key", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        currency = d.pop("currency", UNSET)

        description = d.pop("description", UNSET)

        _designations = d.pop("designations", UNSET)
        designations: list[Designation] | Unset = UNSET
        if _designations is not UNSET:
            designations = []
            for componentsschemas_designations_item_data in _designations:
                componentsschemas_designations_item = Designation.from_dict(componentsschemas_designations_item_data)

                designations.append(componentsschemas_designations_item)

        donor_covered_fee = d.pop("donor_covered_fee", UNSET)

        donor_memo = d.pop("donor_memo", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        is_paused = d.pop("is_paused", UNSET)

        _last_processed_at = d.pop("last_processed_at", UNSET)
        last_processed_at: datetime.datetime | Unset
        if isinstance(_last_processed_at, Unset):
            last_processed_at = UNSET
        else:
            last_processed_at = isoparse(_last_processed_at)

        _next_process_at = d.pop("next_process_at", UNSET)
        next_process_at: datetime.datetime | Unset
        if isinstance(_next_process_at, Unset):
            next_process_at = UNSET
        else:
            next_process_at = isoparse(_next_process_at)

        org_key = d.pop("org_key", UNSET)

        recurrence_rule = d.pop("recurrence_rule", UNSET)

        scheduler_migrated = d.pop("scheduler_migrated", UNSET)

        short_id = d.pop("short_id", UNSET)

        _status = d.pop("status", UNSET)
        status: RecurringDonationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_recurring_donation_status(_status)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        recurring_donation = cls(
            field_embedded=field_embedded,
            amount=amount,
            app_key=app_key,
            created_at=created_at,
            currency=currency,
            description=description,
            designations=designations,
            donor_covered_fee=donor_covered_fee,
            donor_memo=donor_memo,
            id=id,
            is_paused=is_paused,
            last_processed_at=last_processed_at,
            next_process_at=next_process_at,
            org_key=org_key,
            recurrence_rule=recurrence_rule,
            scheduler_migrated=scheduler_migrated,
            short_id=short_id,
            status=status,
            updated_at=updated_at,
        )

        recurring_donation.additional_properties = d
        return recurring_donation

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

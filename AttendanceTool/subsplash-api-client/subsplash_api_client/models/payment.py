from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.payment_instrument_type import PaymentInstrumentType, check_payment_instrument_type
from ..models.payment_state import PaymentState, check_payment_state
from ..models.payment_status import PaymentStatus, check_payment_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.payment_amount import PaymentAmount
    from ..models.payment_embedded import PaymentEmbedded
    from ..models.payment_fee import PaymentFee


T = TypeVar("T", bound="Payment")


@_attrs_define
class Payment:
    """A payment resource is a recorded transfer of money from one party to another via a payment instrument to an account.
    Payments go through several states to track their progress based on interactions with the payfac and the
    instrument's issuing company.

        Attributes:
            field_embedded (PaymentEmbedded | Unset): Embedded resources.
            field_links (Links | Unset):
            amount (PaymentAmount | Unset): The money object specifying the amount and currency for the current payment.
            auth_code (str | Unset): The 6 character authorization_code from the credit card processor for card type
                payments. Example: 123456.
            auth_date (datetime.datetime | Unset): The timestamp that the payment occurred on in the timezone for the
                Organization at the time of payment. Example: 2021-03-03T23:50:51Z.
            check_number (str | Unset): When instrument type is `Check`, a check number may be included. Example: 94038.
            created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
            error_reason (str | Unset): For failed/errored payments, this provides the reason as to why the payment failed.
                Example: card was declined..
            external_id (str | Unset): An external token representing this payment in the payment processor's system.
                Example: py_12345678.
            fee (PaymentFee | Unset): the money object specifying the amount and currency (should be the same as the amount)
                of the fee to be paid on this payment.
            id (UUID | Unset): Unique identifier for the resource.
            instrument_type (PaymentInstrumentType | Unset): The type of payment instrument used to make the payment.
                Example: Check.
            ip_address (str | Unset): The recorded ip address of the end user that initiated the payment. Example:
                105.65.38.124.
            memo (str | Unset): An optional message related to the payment. Often these are written on checks. Example: For
                Chase and John's summer camp registration..
            org_key (str | Unset): The identifier for the owning organization. Example: SUBSPLSH.
            short_id (int | Unset): A unique and opaque integer identifier to be exposed to clients and end users for any
                use cases where using a UUID would not be appropriate. Example: 1863295702.
            state (PaymentState | Unset): DEPRECATED -> The state of the payment. Example: batched.
            status (PaymentStatus | Unset): The readable status of a payment to display.
            tax_deductible (bool | Unset): Whether the payment is tax deductible or not. Payments from Giving will default
                to tax deductible. Example: True.
            updated_at (datetime.datetime | Unset): Moment when the resource was updated most recently.
    """

    field_embedded: PaymentEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    amount: PaymentAmount | Unset = UNSET
    auth_code: str | Unset = UNSET
    auth_date: datetime.datetime | Unset = UNSET
    check_number: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    error_reason: str | Unset = UNSET
    external_id: str | Unset = UNSET
    fee: PaymentFee | Unset = UNSET
    id: UUID | Unset = UNSET
    instrument_type: PaymentInstrumentType | Unset = UNSET
    ip_address: str | Unset = UNSET
    memo: str | Unset = UNSET
    org_key: str | Unset = UNSET
    short_id: int | Unset = UNSET
    state: PaymentState | Unset = UNSET
    status: PaymentStatus | Unset = UNSET
    tax_deductible: bool | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        auth_code = self.auth_code

        auth_date: str | Unset = UNSET
        if not isinstance(self.auth_date, Unset):
            auth_date = self.auth_date.isoformat()

        check_number = self.check_number

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        error_reason = self.error_reason

        external_id = self.external_id

        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        instrument_type: str | Unset = UNSET
        if not isinstance(self.instrument_type, Unset):
            instrument_type = self.instrument_type

        ip_address = self.ip_address

        memo = self.memo

        org_key = self.org_key

        short_id = self.short_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        tax_deductible = self.tax_deductible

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
        if auth_code is not UNSET:
            field_dict["auth_code"] = auth_code
        if auth_date is not UNSET:
            field_dict["auth_date"] = auth_date
        if check_number is not UNSET:
            field_dict["check_number"] = check_number
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if error_reason is not UNSET:
            field_dict["error_reason"] = error_reason
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if fee is not UNSET:
            field_dict["fee"] = fee
        if id is not UNSET:
            field_dict["id"] = id
        if instrument_type is not UNSET:
            field_dict["instrument_type"] = instrument_type
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if memo is not UNSET:
            field_dict["memo"] = memo
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if tax_deductible is not UNSET:
            field_dict["tax_deductible"] = tax_deductible
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.payment_amount import PaymentAmount
        from ..models.payment_embedded import PaymentEmbedded
        from ..models.payment_fee import PaymentFee

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: PaymentEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = PaymentEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _amount = d.pop("amount", UNSET)
        amount: PaymentAmount | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = PaymentAmount.from_dict(_amount)

        auth_code = d.pop("auth_code", UNSET)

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

        error_reason = d.pop("error_reason", UNSET)

        external_id = d.pop("external_id", UNSET)

        _fee = d.pop("fee", UNSET)
        fee: PaymentFee | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = PaymentFee.from_dict(_fee)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _instrument_type = d.pop("instrument_type", UNSET)
        instrument_type: PaymentInstrumentType | Unset
        if isinstance(_instrument_type, Unset):
            instrument_type = UNSET
        else:
            instrument_type = check_payment_instrument_type(_instrument_type)

        ip_address = d.pop("ip_address", UNSET)

        memo = d.pop("memo", UNSET)

        org_key = d.pop("org_key", UNSET)

        short_id = d.pop("short_id", UNSET)

        _state = d.pop("state", UNSET)
        state: PaymentState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_payment_state(_state)

        _status = d.pop("status", UNSET)
        status: PaymentStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_payment_status(_status)

        tax_deductible = d.pop("tax_deductible", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        payment = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            amount=amount,
            auth_code=auth_code,
            auth_date=auth_date,
            check_number=check_number,
            created_at=created_at,
            error_reason=error_reason,
            external_id=external_id,
            fee=fee,
            id=id,
            instrument_type=instrument_type,
            ip_address=ip_address,
            memo=memo,
            org_key=org_key,
            short_id=short_id,
            state=state,
            status=status,
            tax_deductible=tax_deductible,
            updated_at=updated_at,
        )

        payment.additional_properties = d
        return payment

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

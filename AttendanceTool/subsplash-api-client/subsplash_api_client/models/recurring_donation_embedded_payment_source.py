from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recurring_donation_embedded_payment_source_expiration import (
        RecurringDonationEmbeddedPaymentSourceExpiration,
    )


T = TypeVar("T", bound="RecurringDonationEmbeddedPaymentSource")


@_attrs_define
class RecurringDonationEmbeddedPaymentSource:
    """
    Attributes:
        expiration (RecurringDonationEmbeddedPaymentSourceExpiration | Unset): The year and month that the card expires.
            Omitted for banks. Example: {'month': 1, 'year': 2038}.
        id (UUID | Unset):
        last_four (str | Unset): The last four of the payment source, encrypted before stored.
        type_ (str | Unset): Type of payment source such as Visa or Bank.
    """

    expiration: RecurringDonationEmbeddedPaymentSourceExpiration | Unset = UNSET
    id: UUID | Unset = UNSET
    last_four: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expiration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiration, Unset):
            expiration = self.expiration.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_four = self.last_four

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expiration is not UNSET:
            field_dict["expiration"] = expiration
        if id is not UNSET:
            field_dict["id"] = id
        if last_four is not UNSET:
            field_dict["last_four"] = last_four
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recurring_donation_embedded_payment_source_expiration import (
            RecurringDonationEmbeddedPaymentSourceExpiration,
        )

        d = dict(src_dict)
        _expiration = d.pop("expiration", UNSET)
        expiration: RecurringDonationEmbeddedPaymentSourceExpiration | Unset
        if isinstance(_expiration, Unset):
            expiration = UNSET
        else:
            expiration = RecurringDonationEmbeddedPaymentSourceExpiration.from_dict(_expiration)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        last_four = d.pop("last_four", UNSET)

        type_ = d.pop("type", UNSET)

        recurring_donation_embedded_payment_source = cls(
            expiration=expiration,
            id=id,
            last_four=last_four,
            type_=type_,
        )

        recurring_donation_embedded_payment_source.additional_properties = d
        return recurring_donation_embedded_payment_source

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.payment_intent_amount import PaymentIntentAmount
    from ..models.payment_intent_embedded import PaymentIntentEmbedded


T = TypeVar("T", bound="PaymentIntent")


@_attrs_define
class PaymentIntent:
    """This is the request/response body when creating a Payment Intent

    Attributes:
        field_embedded (PaymentIntentEmbedded):
        amount (PaymentIntentAmount): The money object specifying the amount and currency for the current payment.
        app_key (str):  Example: CHURCH.
        automatic_payment_methods_enabled (bool | Unset):  Default: False.
        client_secret (str | Unset):  Example: pi_1M1hkgCyNv84EeVk75UONG4n_secret_MlE1DP0lqWwBKNxrIFdYlgBH9tNKQOc.
        created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
        id (str | Unset):  Example: pi_1M1hkgCyNv84EeVk75UONG4n.
        links (Links | Unset):
        manual_capture (bool | Unset): If `true`, the payment is authorized but not captured when the customer completes
            the payment. Use POST `/payment-intents/{id}/capture` later to capture the full amount. If `false` or omitted,
            the payment is captured automatically upon confirmation.
             Default: False.
        one_time (bool | Unset): Whether or not this should be considered a one time payment. Always true for guest
            users. Default: False.
        verification_token (str | Unset): The captcha verification token for the Payment Intent.
    """

    field_embedded: PaymentIntentEmbedded
    amount: PaymentIntentAmount
    app_key: str
    automatic_payment_methods_enabled: bool | Unset = False
    client_secret: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    id: str | Unset = UNSET
    links: Links | Unset = UNSET
    manual_capture: bool | Unset = False
    one_time: bool | Unset = False
    verification_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded = self.field_embedded.to_dict()

        amount = self.amount.to_dict()

        app_key = self.app_key

        automatic_payment_methods_enabled = self.automatic_payment_methods_enabled

        client_secret = self.client_secret

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        id = self.id

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()

        manual_capture = self.manual_capture

        one_time = self.one_time

        verification_token = self.verification_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_embedded": field_embedded,
                "amount": amount,
                "app_key": app_key,
            }
        )
        if automatic_payment_methods_enabled is not UNSET:
            field_dict["automatic_payment_methods_enabled"] = automatic_payment_methods_enabled
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if links is not UNSET:
            field_dict["links"] = links
        if manual_capture is not UNSET:
            field_dict["manual_capture"] = manual_capture
        if one_time is not UNSET:
            field_dict["one_time"] = one_time
        if verification_token is not UNSET:
            field_dict["verification_token"] = verification_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.payment_intent_amount import PaymentIntentAmount
        from ..models.payment_intent_embedded import PaymentIntentEmbedded

        d = dict(src_dict)
        field_embedded = PaymentIntentEmbedded.from_dict(d.pop("_embedded"))

        amount = PaymentIntentAmount.from_dict(d.pop("amount"))

        app_key = d.pop("app_key")

        automatic_payment_methods_enabled = d.pop("automatic_payment_methods_enabled", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        id = d.pop("id", UNSET)

        _links = d.pop("links", UNSET)
        links: Links | Unset
        if isinstance(_links, Unset):
            links = UNSET
        else:
            links = Links.from_dict(_links)

        manual_capture = d.pop("manual_capture", UNSET)

        one_time = d.pop("one_time", UNSET)

        verification_token = d.pop("verification_token", UNSET)

        payment_intent = cls(
            field_embedded=field_embedded,
            amount=amount,
            app_key=app_key,
            automatic_payment_methods_enabled=automatic_payment_methods_enabled,
            client_secret=client_secret,
            created_at=created_at,
            id=id,
            links=links,
            manual_capture=manual_capture,
            one_time=one_time,
            verification_token=verification_token,
        )

        payment_intent.additional_properties = d
        return payment_intent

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

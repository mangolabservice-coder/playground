from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payment import Payment
    from ..models.payout import Payout
    from ..models.refund_embedded_issued_by import RefundEmbeddedIssuedBy
    from ..models.refund_embedded_organization import RefundEmbeddedOrganization


T = TypeVar("T", bound="RefundEmbedded")


@_attrs_define
class RefundEmbedded:
    """Embedded resources.

    Attributes:
        issued_by (RefundEmbeddedIssuedBy | Unset): A generic pseudo-resource that represents the person that issued the
            refund (generally a person that's a part of the org owning the payment account). The resource includes a uuid
            and a free-form type field. Clients of the payment service can use this to relate the refund to the entity in
            that system that can issue a refund.
        organization (RefundEmbeddedOrganization | Unset): The related organization resource. See <https://api-
            docs.subsplash.net/orgs/#tag/Organization>
        payment (Payment | Unset): A payment resource is a recorded transfer of money from one party to another via a
            payment instrument to an account. Payments go through several states to track their progress based on
            interactions with the payfac and the instrument's issuing company.
        payout (Payout | Unset): A Payout (previously a transfer) is the transfer of funds from the payfac to a bank
            account. This can apply when funds a transferred for the platform's main subsplash account, or for a client's
            payout from their connected account to their bank account. A payout is “applied” or “related” to a group of
            payments/refunds/adjustments.
    """

    issued_by: RefundEmbeddedIssuedBy | Unset = UNSET
    organization: RefundEmbeddedOrganization | Unset = UNSET
    payment: Payment | Unset = UNSET
    payout: Payout | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        issued_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.issued_by, Unset):
            issued_by = self.issued_by.to_dict()

        organization: dict[str, Any] | Unset = UNSET
        if not isinstance(self.organization, Unset):
            organization = self.organization.to_dict()

        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        payout: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payout, Unset):
            payout = self.payout.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if issued_by is not UNSET:
            field_dict["issued-by"] = issued_by
        if organization is not UNSET:
            field_dict["organization"] = organization
        if payment is not UNSET:
            field_dict["payment"] = payment
        if payout is not UNSET:
            field_dict["payout"] = payout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment import Payment
        from ..models.payout import Payout
        from ..models.refund_embedded_issued_by import RefundEmbeddedIssuedBy
        from ..models.refund_embedded_organization import RefundEmbeddedOrganization

        d = dict(src_dict)
        _issued_by = d.pop("issued-by", UNSET)
        issued_by: RefundEmbeddedIssuedBy | Unset
        if isinstance(_issued_by, Unset):
            issued_by = UNSET
        else:
            issued_by = RefundEmbeddedIssuedBy.from_dict(_issued_by)

        _organization = d.pop("organization", UNSET)
        organization: RefundEmbeddedOrganization | Unset
        if isinstance(_organization, Unset):
            organization = UNSET
        else:
            organization = RefundEmbeddedOrganization.from_dict(_organization)

        _payment = d.pop("payment", UNSET)
        payment: Payment | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = Payment.from_dict(_payment)

        _payout = d.pop("payout", UNSET)
        payout: Payout | Unset
        if isinstance(_payout, Unset):
            payout = UNSET
        else:
            payout = Payout.from_dict(_payout)

        refund_embedded = cls(
            issued_by=issued_by,
            organization=organization,
            payment=payment,
            payout=payout,
        )

        refund_embedded.additional_properties = d
        return refund_embedded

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

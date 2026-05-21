from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payment import Payment
    from ..models.payment_form import PaymentForm
    from ..models.submission_embedded_fund import SubmissionEmbeddedFund
    from ..models.submission_embedded_instrument import SubmissionEmbeddedInstrument
    from ..models.submission_embedded_responses_item import SubmissionEmbeddedResponsesItem


T = TypeVar("T", bound="SubmissionEmbedded")


@_attrs_define
class SubmissionEmbedded:
    """Embedded resources.

    Attributes:
        fund (SubmissionEmbeddedFund | Unset): The linked fund resource from the form.

            Note that this can be changed during the lifetime of the form which is why it's recorded separately here. The
            Submission is responsible for recording the Fund at the time of creation rather than the API consumer. See
            <https://api-docs.subsplash.net/#tag/Fund>
        instrument (SubmissionEmbeddedInstrument | Unset): The instrument used in the payment. See <https://api-
            docs.subsplash.net/payments/#tag/Instrument>
        payment (Payment | Unset): A payment resource is a recorded transfer of money from one party to another via a
            payment instrument to an account. Payments go through several states to track their progress based on
            interactions with the payfac and the instrument's issuing company.
        payment_form (PaymentForm | Unset): A Payment Form represents the configuration options that allow for clients
            to process non-charitable payments. A Payment Form primarily controls the options presented to end users when
            using the form to submit a non-charitable payment.
        responses (list[SubmissionEmbeddedResponsesItem] | Unset): The related responses for the form's submission. See
            <https://api-docs.subsplash.net/#tag/Response>
    """

    fund: SubmissionEmbeddedFund | Unset = UNSET
    instrument: SubmissionEmbeddedInstrument | Unset = UNSET
    payment: Payment | Unset = UNSET
    payment_form: PaymentForm | Unset = UNSET
    responses: list[SubmissionEmbeddedResponsesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fund: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fund, Unset):
            fund = self.fund.to_dict()

        instrument: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instrument, Unset):
            instrument = self.instrument.to_dict()

        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        payment_form: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_form, Unset):
            payment_form = self.payment_form.to_dict()

        responses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.responses, Unset):
            responses = []
            for responses_item_data in self.responses:
                responses_item = responses_item_data.to_dict()
                responses.append(responses_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fund is not UNSET:
            field_dict["fund"] = fund
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if payment is not UNSET:
            field_dict["payment"] = payment
        if payment_form is not UNSET:
            field_dict["payment-form"] = payment_form
        if responses is not UNSET:
            field_dict["responses"] = responses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment import Payment
        from ..models.payment_form import PaymentForm
        from ..models.submission_embedded_fund import SubmissionEmbeddedFund
        from ..models.submission_embedded_instrument import SubmissionEmbeddedInstrument
        from ..models.submission_embedded_responses_item import SubmissionEmbeddedResponsesItem

        d = dict(src_dict)
        _fund = d.pop("fund", UNSET)
        fund: SubmissionEmbeddedFund | Unset
        if isinstance(_fund, Unset):
            fund = UNSET
        else:
            fund = SubmissionEmbeddedFund.from_dict(_fund)

        _instrument = d.pop("instrument", UNSET)
        instrument: SubmissionEmbeddedInstrument | Unset
        if isinstance(_instrument, Unset):
            instrument = UNSET
        else:
            instrument = SubmissionEmbeddedInstrument.from_dict(_instrument)

        _payment = d.pop("payment", UNSET)
        payment: Payment | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = Payment.from_dict(_payment)

        _payment_form = d.pop("payment-form", UNSET)
        payment_form: PaymentForm | Unset
        if isinstance(_payment_form, Unset):
            payment_form = UNSET
        else:
            payment_form = PaymentForm.from_dict(_payment_form)

        _responses = d.pop("responses", UNSET)
        responses: list[SubmissionEmbeddedResponsesItem] | Unset = UNSET
        if _responses is not UNSET:
            responses = []
            for responses_item_data in _responses:
                responses_item = SubmissionEmbeddedResponsesItem.from_dict(responses_item_data)

                responses.append(responses_item)

        submission_embedded = cls(
            fund=fund,
            instrument=instrument,
            payment=payment,
            payment_form=payment_form,
            responses=responses,
        )

        submission_embedded.additional_properties = d
        return submission_embedded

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

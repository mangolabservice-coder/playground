from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.form_response import FormResponse
    from ..models.payment_embedded_checkout import PaymentEmbeddedCheckout
    from ..models.payment_embedded_donation import PaymentEmbeddedDonation
    from ..models.payment_embedded_end_user import PaymentEmbeddedEndUser
    from ..models.payment_embedded_instrument import PaymentEmbeddedInstrument
    from ..models.payment_embedded_payment_intent import PaymentEmbeddedPaymentIntent
    from ..models.payment_embedded_profile import PaymentEmbeddedProfile
    from ..models.payment_embedded_terminal import PaymentEmbeddedTerminal
    from ..models.payout import Payout
    from ..models.refund import Refund
    from ..models.remote_deposit_item import RemoteDepositItem
    from ..models.submission import Submission


T = TypeVar("T", bound="PaymentEmbedded")


@_attrs_define
class PaymentEmbedded:
    """Embedded resources.

    Attributes:
        checkout (PaymentEmbeddedCheckout | Unset): The checkout that created this payment.
        donation (PaymentEmbeddedDonation | Unset): The donation that created this payment.
        end_user (PaymentEmbeddedEndUser | Unset): The user that made the payment. See <https://api-
            docs.subsplash.net/end-user-auth/#tag/EndUser>
        form_response (FormResponse | Unset): The response resource contains the information collected by end users when
            submitting a form.
        instrument (PaymentEmbeddedInstrument | Unset): The instrument used to make the payment. See <https://api-
            docs.subsplash.net/payments/#tag/Instrument>
        payment_intent (PaymentEmbeddedPaymentIntent | Unset): The payment intent that created this payment.
        payout (Payout | Unset): A Payout (previously a transfer) is the transfer of funds from the payfac to a bank
            account. This can apply when funds a transferred for the platform's main subsplash account, or for a client's
            payout from their connected account to their bank account. A payout is “applied” or “related” to a group of
            payments/refunds/adjustments.
        profile (PaymentEmbeddedProfile | Unset): The profile of the end user that made the payment. See <https://api-
            docs.subsplash.net/people/#tag/Profile>
        refunds (list[Refund] | Unset): A list of all refunds related to this payment.
        remote_deposit_item (RemoteDepositItem | Unset): A RemoteDepositItem is a scanned check processed through a
            payment facilitator's system for linking to users and funds.
        submission (Submission | Unset): The submission resource represents the successful filling out of a payment
            form's required information and processing of a payment, and record of the associated information entered by the
            end user.
        terminal (PaymentEmbeddedTerminal | Unset): The terminal through which a payment was made. See <https://api-
            docs.subsplash.net/payments/#tag/Terminal>
    """

    checkout: PaymentEmbeddedCheckout | Unset = UNSET
    donation: PaymentEmbeddedDonation | Unset = UNSET
    end_user: PaymentEmbeddedEndUser | Unset = UNSET
    form_response: FormResponse | Unset = UNSET
    instrument: PaymentEmbeddedInstrument | Unset = UNSET
    payment_intent: PaymentEmbeddedPaymentIntent | Unset = UNSET
    payout: Payout | Unset = UNSET
    profile: PaymentEmbeddedProfile | Unset = UNSET
    refunds: list[Refund] | Unset = UNSET
    remote_deposit_item: RemoteDepositItem | Unset = UNSET
    submission: Submission | Unset = UNSET
    terminal: PaymentEmbeddedTerminal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checkout: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checkout, Unset):
            checkout = self.checkout.to_dict()

        donation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.donation, Unset):
            donation = self.donation.to_dict()

        end_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_user, Unset):
            end_user = self.end_user.to_dict()

        form_response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.form_response, Unset):
            form_response = self.form_response.to_dict()

        instrument: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instrument, Unset):
            instrument = self.instrument.to_dict()

        payment_intent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_intent, Unset):
            payment_intent = self.payment_intent.to_dict()

        payout: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payout, Unset):
            payout = self.payout.to_dict()

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        refunds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.refunds, Unset):
            refunds = []
            for refunds_item_data in self.refunds:
                refunds_item = refunds_item_data.to_dict()
                refunds.append(refunds_item)

        remote_deposit_item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remote_deposit_item, Unset):
            remote_deposit_item = self.remote_deposit_item.to_dict()

        submission: dict[str, Any] | Unset = UNSET
        if not isinstance(self.submission, Unset):
            submission = self.submission.to_dict()

        terminal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terminal, Unset):
            terminal = self.terminal.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if checkout is not UNSET:
            field_dict["checkout"] = checkout
        if donation is not UNSET:
            field_dict["donation"] = donation
        if end_user is not UNSET:
            field_dict["end-user"] = end_user
        if form_response is not UNSET:
            field_dict["form-response"] = form_response
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if payment_intent is not UNSET:
            field_dict["payment-intent"] = payment_intent
        if payout is not UNSET:
            field_dict["payout"] = payout
        if profile is not UNSET:
            field_dict["profile"] = profile
        if refunds is not UNSET:
            field_dict["refunds"] = refunds
        if remote_deposit_item is not UNSET:
            field_dict["remote-deposit-item"] = remote_deposit_item
        if submission is not UNSET:
            field_dict["submission"] = submission
        if terminal is not UNSET:
            field_dict["terminal"] = terminal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_response import FormResponse
        from ..models.payment_embedded_checkout import PaymentEmbeddedCheckout
        from ..models.payment_embedded_donation import PaymentEmbeddedDonation
        from ..models.payment_embedded_end_user import PaymentEmbeddedEndUser
        from ..models.payment_embedded_instrument import PaymentEmbeddedInstrument
        from ..models.payment_embedded_payment_intent import PaymentEmbeddedPaymentIntent
        from ..models.payment_embedded_profile import PaymentEmbeddedProfile
        from ..models.payment_embedded_terminal import PaymentEmbeddedTerminal
        from ..models.payout import Payout
        from ..models.refund import Refund
        from ..models.remote_deposit_item import RemoteDepositItem
        from ..models.submission import Submission

        d = dict(src_dict)
        _checkout = d.pop("checkout", UNSET)
        checkout: PaymentEmbeddedCheckout | Unset
        if isinstance(_checkout, Unset):
            checkout = UNSET
        else:
            checkout = PaymentEmbeddedCheckout.from_dict(_checkout)

        _donation = d.pop("donation", UNSET)
        donation: PaymentEmbeddedDonation | Unset
        if isinstance(_donation, Unset):
            donation = UNSET
        else:
            donation = PaymentEmbeddedDonation.from_dict(_donation)

        _end_user = d.pop("end-user", UNSET)
        end_user: PaymentEmbeddedEndUser | Unset
        if isinstance(_end_user, Unset):
            end_user = UNSET
        else:
            end_user = PaymentEmbeddedEndUser.from_dict(_end_user)

        _form_response = d.pop("form-response", UNSET)
        form_response: FormResponse | Unset
        if isinstance(_form_response, Unset):
            form_response = UNSET
        else:
            form_response = FormResponse.from_dict(_form_response)

        _instrument = d.pop("instrument", UNSET)
        instrument: PaymentEmbeddedInstrument | Unset
        if isinstance(_instrument, Unset):
            instrument = UNSET
        else:
            instrument = PaymentEmbeddedInstrument.from_dict(_instrument)

        _payment_intent = d.pop("payment-intent", UNSET)
        payment_intent: PaymentEmbeddedPaymentIntent | Unset
        if isinstance(_payment_intent, Unset):
            payment_intent = UNSET
        else:
            payment_intent = PaymentEmbeddedPaymentIntent.from_dict(_payment_intent)

        _payout = d.pop("payout", UNSET)
        payout: Payout | Unset
        if isinstance(_payout, Unset):
            payout = UNSET
        else:
            payout = Payout.from_dict(_payout)

        _profile = d.pop("profile", UNSET)
        profile: PaymentEmbeddedProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = PaymentEmbeddedProfile.from_dict(_profile)

        _refunds = d.pop("refunds", UNSET)
        refunds: list[Refund] | Unset = UNSET
        if _refunds is not UNSET:
            refunds = []
            for refunds_item_data in _refunds:
                refunds_item = Refund.from_dict(refunds_item_data)

                refunds.append(refunds_item)

        _remote_deposit_item = d.pop("remote-deposit-item", UNSET)
        remote_deposit_item: RemoteDepositItem | Unset
        if isinstance(_remote_deposit_item, Unset):
            remote_deposit_item = UNSET
        else:
            remote_deposit_item = RemoteDepositItem.from_dict(_remote_deposit_item)

        _submission = d.pop("submission", UNSET)
        submission: Submission | Unset
        if isinstance(_submission, Unset):
            submission = UNSET
        else:
            submission = Submission.from_dict(_submission)

        _terminal = d.pop("terminal", UNSET)
        terminal: PaymentEmbeddedTerminal | Unset
        if isinstance(_terminal, Unset):
            terminal = UNSET
        else:
            terminal = PaymentEmbeddedTerminal.from_dict(_terminal)

        payment_embedded = cls(
            checkout=checkout,
            donation=donation,
            end_user=end_user,
            form_response=form_response,
            instrument=instrument,
            payment_intent=payment_intent,
            payout=payout,
            profile=profile,
            refunds=refunds,
            remote_deposit_item=remote_deposit_item,
            submission=submission,
            terminal=terminal,
        )

        payment_embedded.additional_properties = d
        return payment_embedded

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

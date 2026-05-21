from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.form_response import FormResponse
    from ..models.payment_intent_embedded_account import PaymentIntentEmbeddedAccount
    from ..models.payment_intent_embedded_profile import PaymentIntentEmbeddedProfile


T = TypeVar("T", bound="PaymentIntentEmbedded")


@_attrs_define
class PaymentIntentEmbedded:
    """
    Attributes:
        profile (PaymentIntentEmbeddedProfile): The profile associated with this Payment Intent.  Either an existing
            profile ID or a combination of first, last, and email are required.
        account (PaymentIntentEmbeddedAccount | Unset): The payment account that's associated with this Setup Intent
        form_response (FormResponse | Unset): The response resource contains the information collected by end users when
            submitting a form.
    """

    profile: PaymentIntentEmbeddedProfile
    account: PaymentIntentEmbeddedAccount | Unset = UNSET
    form_response: FormResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile = self.profile.to_dict()

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        form_response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.form_response, Unset):
            form_response = self.form_response.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "profile": profile,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account
        if form_response is not UNSET:
            field_dict["form-response"] = form_response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_response import FormResponse
        from ..models.payment_intent_embedded_account import PaymentIntentEmbeddedAccount
        from ..models.payment_intent_embedded_profile import PaymentIntentEmbeddedProfile

        d = dict(src_dict)
        profile = PaymentIntentEmbeddedProfile.from_dict(d.pop("profile"))

        _account = d.pop("account", UNSET)
        account: PaymentIntentEmbeddedAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = PaymentIntentEmbeddedAccount.from_dict(_account)

        _form_response = d.pop("form-response", UNSET)
        form_response: FormResponse | Unset
        if isinstance(_form_response, Unset):
            form_response = UNSET
        else:
            form_response = FormResponse.from_dict(_form_response)

        payment_intent_embedded = cls(
            profile=profile,
            account=account,
            form_response=form_response,
        )

        payment_intent_embedded.additional_properties = d
        return payment_intent_embedded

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

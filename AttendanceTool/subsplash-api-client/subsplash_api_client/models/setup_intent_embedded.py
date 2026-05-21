from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_intent_embedded_account import SetupIntentEmbeddedAccount
    from ..models.setup_intent_embedded_profile import SetupIntentEmbeddedProfile


T = TypeVar("T", bound="SetupIntentEmbedded")


@_attrs_define
class SetupIntentEmbedded:
    """
    Attributes:
        profile (SetupIntentEmbeddedProfile): The profile associated with this Setup Intent. Required for
            guests. See
            https://api-docs.subsplash.net/end-user-auth/#tag/Profile/operation/GetOneProfile
        account (SetupIntentEmbeddedAccount | Unset): The payment account that's associated with this Setup Intent
    """

    profile: SetupIntentEmbeddedProfile
    account: SetupIntentEmbeddedAccount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile = self.profile.to_dict()

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "profile": profile,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_intent_embedded_account import SetupIntentEmbeddedAccount
        from ..models.setup_intent_embedded_profile import SetupIntentEmbeddedProfile

        d = dict(src_dict)
        profile = SetupIntentEmbeddedProfile.from_dict(d.pop("profile"))

        _account = d.pop("account", UNSET)
        account: SetupIntentEmbeddedAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = SetupIntentEmbeddedAccount.from_dict(_account)

        setup_intent_embedded = cls(
            profile=profile,
            account=account,
        )

        setup_intent_embedded.additional_properties = d
        return setup_intent_embedded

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

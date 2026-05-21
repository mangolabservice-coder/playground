from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auth_provider_context_links_auth_url import AuthProviderContextLinksAuthUrl
    from ..models.auth_provider_context_links_token_url import AuthProviderContextLinksTokenUrl
    from ..models.links_self import LinksSelf


T = TypeVar("T", bound="AuthProviderContextLinks")


@_attrs_define
class AuthProviderContextLinks:
    """
    Attributes:
        self_ (LinksSelf | Unset):
        auth_url (AuthProviderContextLinksAuthUrl | Unset):
        token_url (AuthProviderContextLinksTokenUrl | Unset):
    """

    self_: LinksSelf | Unset = UNSET
    auth_url: AuthProviderContextLinksAuthUrl | Unset = UNSET
    token_url: AuthProviderContextLinksTokenUrl | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        self_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_, Unset):
            self_ = self.self_.to_dict()

        auth_url: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auth_url, Unset):
            auth_url = self.auth_url.to_dict()

        token_url: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_url, Unset):
            token_url = self.token_url.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if self_ is not UNSET:
            field_dict["self"] = self_
        if auth_url is not UNSET:
            field_dict["auth_url"] = auth_url
        if token_url is not UNSET:
            field_dict["token_url"] = token_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auth_provider_context_links_auth_url import AuthProviderContextLinksAuthUrl
        from ..models.auth_provider_context_links_token_url import AuthProviderContextLinksTokenUrl
        from ..models.links_self import LinksSelf

        d = dict(src_dict)
        _self_ = d.pop("self", UNSET)
        self_: LinksSelf | Unset
        if isinstance(_self_, Unset):
            self_ = UNSET
        else:
            self_ = LinksSelf.from_dict(_self_)

        _auth_url = d.pop("auth_url", UNSET)
        auth_url: AuthProviderContextLinksAuthUrl | Unset
        if isinstance(_auth_url, Unset):
            auth_url = UNSET
        else:
            auth_url = AuthProviderContextLinksAuthUrl.from_dict(_auth_url)

        _token_url = d.pop("token_url", UNSET)
        token_url: AuthProviderContextLinksTokenUrl | Unset
        if isinstance(_token_url, Unset):
            token_url = UNSET
        else:
            token_url = AuthProviderContextLinksTokenUrl.from_dict(_token_url)

        auth_provider_context_links = cls(
            self_=self_,
            auth_url=auth_url,
            token_url=token_url,
        )

        auth_provider_context_links.additional_properties = d
        return auth_provider_context_links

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

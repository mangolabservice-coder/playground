from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenForm")


@_attrs_define
class TokenForm:
    """
    Attributes:
        client_id (str): The clients personal ID
        client_secret (str): The clients personal secret
        grant_type (str): The grant_type of the token request Default: 'client_credentials'.
        add_claims (str | Unset): A JSON string containing a claims object to be included in the token.
            This set of claims will be merged with the standard claims for the client.
            This may only be specified if the API Client's can_define_scope is true.
            Otherwise, an error will be returned.
        add_headers (str | Unset): A JSON string containing a header object to be included in the
            token. This set of headers will be merged with the standard headers
            for the token. This may only be specified if the API Client's
            can_define_scope is true. Otherwise, an error will be returned.
        claims (str | Unset): A JSON string containing a claims object to be included in the token.
            This may only be specified if the API Client's can_define_scope is true.
            Otherwise, an error will be returned.
    """

    client_id: str
    client_secret: str
    grant_type: str = "client_credentials"
    add_claims: str | Unset = UNSET
    add_headers: str | Unset = UNSET
    claims: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        client_secret = self.client_secret

        grant_type = self.grant_type

        add_claims = self.add_claims

        add_headers = self.add_headers

        claims = self.claims

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_id": client_id,
                "client_secret": client_secret,
                "grant_type": grant_type,
            }
        )
        if add_claims is not UNSET:
            field_dict["add_claims"] = add_claims
        if add_headers is not UNSET:
            field_dict["add_headers"] = add_headers
        if claims is not UNSET:
            field_dict["claims"] = claims

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        client_secret = d.pop("client_secret")

        grant_type = d.pop("grant_type")

        add_claims = d.pop("add_claims", UNSET)

        add_headers = d.pop("add_headers", UNSET)

        claims = d.pop("claims", UNSET)

        token_form = cls(
            client_id=client_id,
            client_secret=client_secret,
            grant_type=grant_type,
            add_claims=add_claims,
            add_headers=add_headers,
            claims=claims,
        )

        token_form.additional_properties = d
        return token_form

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

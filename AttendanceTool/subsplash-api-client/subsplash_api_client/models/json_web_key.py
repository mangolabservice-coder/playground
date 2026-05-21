from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JSONWebKey")


@_attrs_define
class JSONWebKey:
    """A JSON data structure that represents a cryptographic key.

    Attributes:
        alg (str | Unset): Algorithm parameter - identifies the algorithm intended for use with the key.
        e (str | Unset): The exponent value for an RSA public key. It is represented as a Base64urlUInt-encoded value.
        kid (str | Unset): Unique identifier of this JSONWebKey within a JSONWebKeySet
        kty (str | Unset): Key Type parameter - identifies the cryptographic algorithm family used with the key.
        n (str | Unset): The modulus value for an RSA public key. It is represented as a Base64urlUInt-encoded value.
        use (str | Unset): Public Key Use parameter - identifies the intended use of the public key.
    """

    alg: str | Unset = UNSET
    e: str | Unset = UNSET
    kid: str | Unset = UNSET
    kty: str | Unset = UNSET
    n: str | Unset = UNSET
    use: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alg = self.alg

        e = self.e

        kid = self.kid

        kty = self.kty

        n = self.n

        use = self.use

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alg is not UNSET:
            field_dict["alg"] = alg
        if e is not UNSET:
            field_dict["e"] = e
        if kid is not UNSET:
            field_dict["kid"] = kid
        if kty is not UNSET:
            field_dict["kty"] = kty
        if n is not UNSET:
            field_dict["n"] = n
        if use is not UNSET:
            field_dict["use"] = use

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alg = d.pop("alg", UNSET)

        e = d.pop("e", UNSET)

        kid = d.pop("kid", UNSET)

        kty = d.pop("kty", UNSET)

        n = d.pop("n", UNSET)

        use = d.pop("use", UNSET)

        json_web_key = cls(
            alg=alg,
            e=e,
            kid=kid,
            kty=kty,
            n=n,
            use=use,
        )

        json_web_key.additional_properties = d
        return json_web_key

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

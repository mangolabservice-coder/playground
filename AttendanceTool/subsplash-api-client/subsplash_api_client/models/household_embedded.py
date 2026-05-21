from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address import Address
    from ..models.profile_response import ProfileResponse


T = TypeVar("T", bound="HouseholdEmbedded")


@_attrs_define
class HouseholdEmbedded:
    """Embedded resources.

    Attributes:
        address (Address | Unset):
        guest_profiles (list[ProfileResponse] | Unset): The profile resources that are associated to the household as
            guests <https://api-docs.subsplash.net/#tag/Profile>.
            Note that by default, the full profile resources aren't fetched, but only the id of the profiles are included.
        members (list[ProfileResponse] | Unset): The related profile resources. <https://api-
            docs.subsplash.net/#tag/Profile>.
            Note that by default, the full profile resources aren't fetched, but only the
            id of the profiles are included.
    """

    address: Address | Unset = UNSET
    guest_profiles: list[ProfileResponse] | Unset = UNSET
    members: list[ProfileResponse] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        guest_profiles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.guest_profiles, Unset):
            guest_profiles = []
            for guest_profiles_item_data in self.guest_profiles:
                guest_profiles_item = guest_profiles_item_data.to_dict()
                guest_profiles.append(guest_profiles_item)

        members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = []
            for members_item_data in self.members:
                members_item = members_item_data.to_dict()
                members.append(members_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if guest_profiles is not UNSET:
            field_dict["guest-profiles"] = guest_profiles
        if members is not UNSET:
            field_dict["members"] = members

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address import Address
        from ..models.profile_response import ProfileResponse

        d = dict(src_dict)
        _address = d.pop("address", UNSET)
        address: Address | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = Address.from_dict(_address)

        _guest_profiles = d.pop("guest-profiles", UNSET)
        guest_profiles: list[ProfileResponse] | Unset = UNSET
        if _guest_profiles is not UNSET:
            guest_profiles = []
            for guest_profiles_item_data in _guest_profiles:
                guest_profiles_item = ProfileResponse.from_dict(guest_profiles_item_data)

                guest_profiles.append(guest_profiles_item)

        _members = d.pop("members", UNSET)
        members: list[ProfileResponse] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = ProfileResponse.from_dict(members_item_data)

                members.append(members_item)

        household_embedded = cls(
            address=address,
            guest_profiles=guest_profiles,
            members=members,
        )

        household_embedded.additional_properties = d
        return household_embedded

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

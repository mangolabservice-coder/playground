from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.people_list import PeopleList
    from ..models.profile_response import ProfileResponse


T = TypeVar("T", bound="PeopleListMemberEmbeddedType0")


@_attrs_define
class PeopleListMemberEmbeddedType0:
    """
    Attributes:
        people_list (PeopleList | Unset): The PeopleList resource represents a list of people. Static lists are manually
            managed.
        profile (ProfileResponse | Unset): The Profile is a resource that represents an organization's view of an
            EndUser. The data in this resource is completely owned by the client/organization, and edits are allowed by
            admins of the org.
    """

    people_list: PeopleList | Unset = UNSET
    profile: ProfileResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        people_list: dict[str, Any] | Unset = UNSET
        if not isinstance(self.people_list, Unset):
            people_list = self.people_list.to_dict()

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if people_list is not UNSET:
            field_dict["people-list"] = people_list
        if profile is not UNSET:
            field_dict["profile"] = profile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.people_list import PeopleList
        from ..models.profile_response import ProfileResponse

        d = dict(src_dict)
        _people_list = d.pop("people-list", UNSET)
        people_list: PeopleList | Unset
        if isinstance(_people_list, Unset):
            people_list = UNSET
        else:
            people_list = PeopleList.from_dict(_people_list)

        _profile = d.pop("profile", UNSET)
        profile: ProfileResponse | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = ProfileResponse.from_dict(_profile)

        people_list_member_embedded_type_0 = cls(
            people_list=people_list,
            profile=profile,
        )

        people_list_member_embedded_type_0.additional_properties = d
        return people_list_member_embedded_type_0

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

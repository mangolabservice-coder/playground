from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_member import GroupMember


T = TypeVar("T", bound="ListGroupMembersResponse200Embedded")


@_attrs_define
class ListGroupMembersResponse200Embedded:
    """
    Attributes:
        group_members (list[GroupMember] | Unset):
    """

    group_members: list[GroupMember] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_members, Unset):
            group_members = []
            for group_members_item_data in self.group_members:
                group_members_item = group_members_item_data.to_dict()
                group_members.append(group_members_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if group_members is not UNSET:
            field_dict["group-members"] = group_members

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_member import GroupMember

        d = dict(src_dict)
        _group_members = d.pop("group-members", UNSET)
        group_members: list[GroupMember] | Unset = UNSET
        if _group_members is not UNSET:
            group_members = []
            for group_members_item_data in _group_members:
                group_members_item = GroupMember.from_dict(group_members_item_data)

                group_members.append(group_members_item)

        list_group_members_response_200_embedded = cls(
            group_members=group_members,
        )

        list_group_members_response_200_embedded.additional_properties = d
        return list_group_members_response_200_embedded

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

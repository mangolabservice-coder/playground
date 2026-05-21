from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_member_embedded_end_user import GroupMemberEmbeddedEndUser
    from ..models.group_member_embedded_group import GroupMemberEmbeddedGroup


T = TypeVar("T", bound="GroupMemberEmbedded")


@_attrs_define
class GroupMemberEmbedded:
    """
    Attributes:
        end_user (GroupMemberEmbeddedEndUser | Unset): The EndUser associated with this GroupMember
        group (GroupMemberEmbeddedGroup | Unset): The Group to which the GroupMember belongs
    """

    end_user: GroupMemberEmbeddedEndUser | Unset = UNSET
    group: GroupMemberEmbeddedGroup | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_user, Unset):
            end_user = self.end_user.to_dict()

        group: dict[str, Any] | Unset = UNSET
        if not isinstance(self.group, Unset):
            group = self.group.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end_user is not UNSET:
            field_dict["end-user"] = end_user
        if group is not UNSET:
            field_dict["group"] = group

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_member_embedded_end_user import GroupMemberEmbeddedEndUser
        from ..models.group_member_embedded_group import GroupMemberEmbeddedGroup

        d = dict(src_dict)
        _end_user = d.pop("end-user", UNSET)
        end_user: GroupMemberEmbeddedEndUser | Unset
        if isinstance(_end_user, Unset):
            end_user = UNSET
        else:
            end_user = GroupMemberEmbeddedEndUser.from_dict(_end_user)

        _group = d.pop("group", UNSET)
        group: GroupMemberEmbeddedGroup | Unset
        if isinstance(_group, Unset):
            group = UNSET
        else:
            group = GroupMemberEmbeddedGroup.from_dict(_group)

        group_member_embedded = cls(
            end_user=end_user,
            group=group,
        )

        group_member_embedded.additional_properties = d
        return group_member_embedded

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

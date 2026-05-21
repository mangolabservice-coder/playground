from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.group_member_messaging_status import GroupMemberMessagingStatus, check_group_member_messaging_status
from ..models.group_member_role import GroupMemberRole, check_group_member_role
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_member_embedded import GroupMemberEmbedded
    from ..models.links import Links


T = TypeVar("T", bound="GroupMember")


@_attrs_define
class GroupMember:
    """A GroupMember represents an individual member of a Group

    Attributes:
        field_embedded (GroupMemberEmbedded | Unset):
        field_links (Links | Unset):
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        first_name (str | Unset): first_name from the profile associated with the end-user.
        id (UUID | Unset): Unique identifier for the resource.
        last_name (str | Unset): last_name from the profile associated with the end-user.
        messaging_status (GroupMemberMessagingStatus | Unset): the messaging status of a group member, invited by
            default, active once the group member has been successfully added to a group, banned is setup upon a ban action
            by a dashboard administrator, and the error status if something goes wrong adding the member to the chat
            channel.
        role (GroupMemberRole | Unset): the role a particular GroupMember has been assigned.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    field_embedded: GroupMemberEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    first_name: str | Unset = UNSET
    id: UUID | Unset = UNSET
    last_name: str | Unset = UNSET
    messaging_status: GroupMemberMessagingStatus | Unset = UNSET
    role: GroupMemberRole | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        first_name = self.first_name

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_name = self.last_name

        messaging_status: str | Unset = UNSET
        if not isinstance(self.messaging_status, Unset):
            messaging_status = self.messaging_status

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if id is not UNSET:
            field_dict["id"] = id
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if messaging_status is not UNSET:
            field_dict["messaging_status"] = messaging_status
        if role is not UNSET:
            field_dict["role"] = role
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_member_embedded import GroupMemberEmbedded
        from ..models.links import Links

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: GroupMemberEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = GroupMemberEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        first_name = d.pop("first_name", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        last_name = d.pop("last_name", UNSET)

        _messaging_status = d.pop("messaging_status", UNSET)
        messaging_status: GroupMemberMessagingStatus | Unset
        if isinstance(_messaging_status, Unset):
            messaging_status = UNSET
        else:
            messaging_status = check_group_member_messaging_status(_messaging_status)

        _role = d.pop("role", UNSET)
        role: GroupMemberRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_group_member_role(_role)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        group_member = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            created_at=created_at,
            first_name=first_name,
            id=id,
            last_name=last_name,
            messaging_status=messaging_status,
            role=role,
            updated_at=updated_at,
        )

        group_member.additional_properties = d
        return group_member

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_embedded_calendar import GroupEmbeddedCalendar
    from ..models.group_embedded_image import GroupEmbeddedImage
    from ..models.group_embedded_location import GroupEmbeddedLocation
    from ..models.group_embedded_type import GroupEmbeddedType
    from ..models.group_member import GroupMember


T = TypeVar("T", bound="GroupEmbedded")


@_attrs_define
class GroupEmbedded:
    """
    Attributes:
        calendar (GroupEmbeddedCalendar | Unset): The calendar associated with the group.
        group_members (list[GroupMember] | Unset): Group members to add when Group is created. *Only returned on
            CREATE.*
        image (GroupEmbeddedImage | Unset):
        location (GroupEmbeddedLocation | Unset): The location associated with the group.
        type_ (GroupEmbeddedType | Unset): The group-type associated with the group.
    """

    calendar: GroupEmbeddedCalendar | Unset = UNSET
    group_members: list[GroupMember] | Unset = UNSET
    image: GroupEmbeddedImage | Unset = UNSET
    location: GroupEmbeddedLocation | Unset = UNSET
    type_: GroupEmbeddedType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        calendar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calendar, Unset):
            calendar = self.calendar.to_dict()

        group_members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_members, Unset):
            group_members = []
            for group_members_item_data in self.group_members:
                group_members_item = group_members_item_data.to_dict()
                group_members.append(group_members_item)

        image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.image, Unset):
            image = self.image.to_dict()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        type_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if calendar is not UNSET:
            field_dict["calendar"] = calendar
        if group_members is not UNSET:
            field_dict["group-members"] = group_members
        if image is not UNSET:
            field_dict["image"] = image
        if location is not UNSET:
            field_dict["location"] = location
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_embedded_calendar import GroupEmbeddedCalendar
        from ..models.group_embedded_image import GroupEmbeddedImage
        from ..models.group_embedded_location import GroupEmbeddedLocation
        from ..models.group_embedded_type import GroupEmbeddedType
        from ..models.group_member import GroupMember

        d = dict(src_dict)
        _calendar = d.pop("calendar", UNSET)
        calendar: GroupEmbeddedCalendar | Unset
        if isinstance(_calendar, Unset):
            calendar = UNSET
        else:
            calendar = GroupEmbeddedCalendar.from_dict(_calendar)

        _group_members = d.pop("group-members", UNSET)
        group_members: list[GroupMember] | Unset = UNSET
        if _group_members is not UNSET:
            group_members = []
            for group_members_item_data in _group_members:
                group_members_item = GroupMember.from_dict(group_members_item_data)

                group_members.append(group_members_item)

        _image = d.pop("image", UNSET)
        image: GroupEmbeddedImage | Unset
        if isinstance(_image, Unset):
            image = UNSET
        else:
            image = GroupEmbeddedImage.from_dict(_image)

        _location = d.pop("location", UNSET)
        location: GroupEmbeddedLocation | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = GroupEmbeddedLocation.from_dict(_location)

        _type_ = d.pop("type", UNSET)
        type_: GroupEmbeddedType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = GroupEmbeddedType.from_dict(_type_)

        group_embedded = cls(
            calendar=calendar,
            group_members=group_members,
            image=image,
            location=location,
            type_=type_,
        )

        group_embedded.additional_properties = d
        return group_embedded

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

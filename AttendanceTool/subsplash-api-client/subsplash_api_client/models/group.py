from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.group_day_of_week import GroupDayOfWeek, check_group_day_of_week
from ..models.group_enrollment_type import GroupEnrollmentType, check_group_enrollment_type
from ..models.group_frequency import GroupFrequency, check_group_frequency
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_embedded import GroupEmbedded
    from ..models.group_fluro_data import GroupFluroData
    from ..models.links import Links


T = TypeVar("T", bound="Group")


@_attrs_define
class Group:
    """A Group object represent a group of GroupMembers

    Attributes:
        field_embedded (GroupEmbedded | Unset):
        field_links (Links | Unset):
        app_key (str | Unset): Six character app code.
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        day_of_week (GroupDayOfWeek | Unset): the day of the week that the group meets
        description (str | Unset): a description of the group being represented
        enrollment_type (GroupEnrollmentType | Unset): the group enrollment type of new joiners
        fluro_data (GroupFluroData | Unset): a hidden field used for additional fluro data included in this group
        frequency (GroupFrequency | Unset): the frequency that the group meets
        id (UUID | Unset): Unique identifier for the resource.
        member_count (int | Unset): number of member in a group
        member_limit (int | Unset): the maximum number of members allowed in the group
        name (str | Unset): the name of the group
        org_key (str | Unset): Eight character org code.
        public (bool | Unset): indicates if the group should be open to anyone to join (true) or only open to those
            invited (false)
        restricted_invites (bool | Unset): a closed group can be further restricted so that when the
            `restricted_invites` flag is set to true, only group managers can invite new members
        team_id (str | Unset): the fluro team object id
        time_of_day (int | Unset): the time of day that the group meets in 24 hour format (e.g. 0900, 1300, 2200)
        timezone (str | Unset): the timezone in which a group meeting in valid IANA format. Example:
            America/Los_Angeles.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    field_embedded: GroupEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    app_key: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    day_of_week: GroupDayOfWeek | Unset = UNSET
    description: str | Unset = UNSET
    enrollment_type: GroupEnrollmentType | Unset = UNSET
    fluro_data: GroupFluroData | Unset = UNSET
    frequency: GroupFrequency | Unset = UNSET
    id: UUID | Unset = UNSET
    member_count: int | Unset = UNSET
    member_limit: int | Unset = UNSET
    name: str | Unset = UNSET
    org_key: str | Unset = UNSET
    public: bool | Unset = UNSET
    restricted_invites: bool | Unset = UNSET
    team_id: str | Unset = UNSET
    time_of_day: int | Unset = UNSET
    timezone: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        app_key = self.app_key

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        day_of_week: str | Unset = UNSET
        if not isinstance(self.day_of_week, Unset):
            day_of_week = self.day_of_week

        description = self.description

        enrollment_type: str | Unset = UNSET
        if not isinstance(self.enrollment_type, Unset):
            enrollment_type = self.enrollment_type

        fluro_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fluro_data, Unset):
            fluro_data = self.fluro_data.to_dict()

        frequency: str | Unset = UNSET
        if not isinstance(self.frequency, Unset):
            frequency = self.frequency

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        member_count = self.member_count

        member_limit = self.member_limit

        name = self.name

        org_key = self.org_key

        public = self.public

        restricted_invites = self.restricted_invites

        team_id = self.team_id

        time_of_day = self.time_of_day

        timezone = self.timezone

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
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if day_of_week is not UNSET:
            field_dict["day_of_week"] = day_of_week
        if description is not UNSET:
            field_dict["description"] = description
        if enrollment_type is not UNSET:
            field_dict["enrollment_type"] = enrollment_type
        if fluro_data is not UNSET:
            field_dict["fluro_data"] = fluro_data
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if id is not UNSET:
            field_dict["id"] = id
        if member_count is not UNSET:
            field_dict["member_count"] = member_count
        if member_limit is not UNSET:
            field_dict["member_limit"] = member_limit
        if name is not UNSET:
            field_dict["name"] = name
        if org_key is not UNSET:
            field_dict["org_key"] = org_key
        if public is not UNSET:
            field_dict["public"] = public
        if restricted_invites is not UNSET:
            field_dict["restricted_invites"] = restricted_invites
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if time_of_day is not UNSET:
            field_dict["time_of_day"] = time_of_day
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_embedded import GroupEmbedded
        from ..models.group_fluro_data import GroupFluroData
        from ..models.links import Links

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: GroupEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = GroupEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _day_of_week = d.pop("day_of_week", UNSET)
        day_of_week: GroupDayOfWeek | Unset
        if isinstance(_day_of_week, Unset):
            day_of_week = UNSET
        else:
            day_of_week = check_group_day_of_week(_day_of_week)

        description = d.pop("description", UNSET)

        _enrollment_type = d.pop("enrollment_type", UNSET)
        enrollment_type: GroupEnrollmentType | Unset
        if isinstance(_enrollment_type, Unset):
            enrollment_type = UNSET
        else:
            enrollment_type = check_group_enrollment_type(_enrollment_type)

        _fluro_data = d.pop("fluro_data", UNSET)
        fluro_data: GroupFluroData | Unset
        if isinstance(_fluro_data, Unset):
            fluro_data = UNSET
        else:
            fluro_data = GroupFluroData.from_dict(_fluro_data)

        _frequency = d.pop("frequency", UNSET)
        frequency: GroupFrequency | Unset
        if isinstance(_frequency, Unset):
            frequency = UNSET
        else:
            frequency = check_group_frequency(_frequency)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        member_count = d.pop("member_count", UNSET)

        member_limit = d.pop("member_limit", UNSET)

        name = d.pop("name", UNSET)

        org_key = d.pop("org_key", UNSET)

        public = d.pop("public", UNSET)

        restricted_invites = d.pop("restricted_invites", UNSET)

        team_id = d.pop("team_id", UNSET)

        time_of_day = d.pop("time_of_day", UNSET)

        timezone = d.pop("timezone", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        group = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            created_at=created_at,
            day_of_week=day_of_week,
            description=description,
            enrollment_type=enrollment_type,
            fluro_data=fluro_data,
            frequency=frequency,
            id=id,
            member_count=member_count,
            member_limit=member_limit,
            name=name,
            org_key=org_key,
            public=public,
            restricted_invites=restricted_invites,
            team_id=team_id,
            time_of_day=time_of_day,
            timezone=timezone,
            updated_at=updated_at,
        )

        group.additional_properties = d
        return group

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

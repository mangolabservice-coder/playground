from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.calendar_domain import CalendarDomain, check_calendar_domain
from ..models.calendar_status import CalendarStatus, check_calendar_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calendar_embedded import CalendarEmbedded
    from ..models.link import Link


T = TypeVar("T", bound="Calendar")


@_attrs_define
class Calendar:
    """
    Attributes:
        app_key (str):  Example: ABDCDE.
        color (str): Hex color of Calendar
        title (str):  Example: The Lord of the Rings.
        field_embedded (CalendarEmbedded | Unset):
        field_links (Link | Unset): A Link is a library item that represents a link to some external content.
        created_at (datetime.datetime | Unset): Date time when the resource was created
        deleted_at (datetime.datetime | Unset): Date time when the resource was deleted
        domain (CalendarDomain | Unset):  Default: 'general'.
        ical_url (str | Unset):  Example: http://faith-outreach.ccbchurch.com/w_calendar_sub.ics.
        id (UUID | Unset):  Example: d290f1ee-6c54-4b01-90e6-d701748f0851.
        published (bool | Unset): a flag indicating if the calendar has been published or not Default: False.
        published_at (datetime.datetime | Unset): Date time when the resource was published
        short_code (str | Unset):  Example: 82jvt2y.
        status (CalendarStatus | Unset): Publishing status of item. Default: 'draft'.
        subtitle (str | Unset):  Example: Fellowship of the Ring.
        updated_at (datetime.datetime | Unset): Date time when the resource was last updated
        used_directly_by_tab (bool | None | Unset): Whether the calendar is being used as the top-level content source
            of a Mobile Tab. Will be true regardless of the tab being active or
            inactive. It does not account for calendars that are used within Lists.

            Only included if `fields[calendar]` query param includes `used_directly_by_tab`.
    """

    app_key: str
    color: str
    title: str
    field_embedded: CalendarEmbedded | Unset = UNSET
    field_links: Link | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    domain: CalendarDomain | Unset = "general"
    ical_url: str | Unset = UNSET
    id: UUID | Unset = UNSET
    published: bool | Unset = False
    published_at: datetime.datetime | Unset = UNSET
    short_code: str | Unset = UNSET
    status: CalendarStatus | Unset = "draft"
    subtitle: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    used_directly_by_tab: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_key = self.app_key

        color = self.color

        title = self.title

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        domain: str | Unset = UNSET
        if not isinstance(self.domain, Unset):
            domain = self.domain

        ical_url = self.ical_url

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        published = self.published

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        short_code = self.short_code

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        used_directly_by_tab: bool | None | Unset
        if isinstance(self.used_directly_by_tab, Unset):
            used_directly_by_tab = UNSET
        else:
            used_directly_by_tab = self.used_directly_by_tab

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_key": app_key,
                "color": color,
                "title": title,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if domain is not UNSET:
            field_dict["domain"] = domain
        if ical_url is not UNSET:
            field_dict["ical_url"] = ical_url
        if id is not UNSET:
            field_dict["id"] = id
        if published is not UNSET:
            field_dict["published"] = published
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if used_directly_by_tab is not UNSET:
            field_dict["used_directly_by_tab"] = used_directly_by_tab

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar_embedded import CalendarEmbedded
        from ..models.link import Link

        d = dict(src_dict)
        app_key = d.pop("app_key")

        color = d.pop("color")

        title = d.pop("title")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: CalendarEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = CalendarEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Link | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Link.from_dict(_field_links)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _deleted_at = d.pop("deleted_at", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = isoparse(_deleted_at)

        _domain = d.pop("domain", UNSET)
        domain: CalendarDomain | Unset
        if isinstance(_domain, Unset):
            domain = UNSET
        else:
            domain = check_calendar_domain(_domain)

        ical_url = d.pop("ical_url", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        published = d.pop("published", UNSET)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        short_code = d.pop("short_code", UNSET)

        _status = d.pop("status", UNSET)
        status: CalendarStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_calendar_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        def _parse_used_directly_by_tab(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        used_directly_by_tab = _parse_used_directly_by_tab(d.pop("used_directly_by_tab", UNSET))

        calendar = cls(
            app_key=app_key,
            color=color,
            title=title,
            field_embedded=field_embedded,
            field_links=field_links,
            created_at=created_at,
            deleted_at=deleted_at,
            domain=domain,
            ical_url=ical_url,
            id=id,
            published=published,
            published_at=published_at,
            short_code=short_code,
            status=status,
            subtitle=subtitle,
            updated_at=updated_at,
            used_directly_by_tab=used_directly_by_tab,
        )

        calendar.additional_properties = d
        return calendar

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

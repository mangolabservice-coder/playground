from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.event_domain import EventDomain, check_event_domain
from ..models.event_source import EventSource, check_event_source
from ..models.event_status import EventStatus, check_event_status
from ..models.event_visibility import EventVisibility, check_event_visibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_embedded import EventEmbedded
    from ..models.event_fluro_data import EventFluroData
    from ..models.link import Link


T = TypeVar("T", bound="Event")


@_attrs_define
class Event:
    """
    Attributes:
        app_key (str):  Example: ABDCDE.
        id (UUID):  Example: d290f1ee-6c54-4b01-90e6-d701748f0851.
        timezone (str): Valid IANA time zone string. Example: America/Los_Angeles.
        title (str):  Example: The Lord of the Rings.
        field_embedded (EventEmbedded | Unset):
        field_links (Link | Unset): A Link is a library item that represents a link to some external content.
        additional_label (str | Unset):
        all_day (bool | Unset):  Default: False.
        check_in_enabled (bool | Unset): Indicates whether or not check-in is toggled on for this event.
            Client is responsible for checking that there are valid sessions.
             Default: False.
        created_at (datetime.datetime | Unset): Date time when the resource was created
        deleted_at (datetime.datetime | None | Unset): Date time when the resource was deleted, may be updated with
            proper roles
        description (str | Unset): HTML or text description of the event.
        description_text (str | Unset): Plain text description of the event.
        domain (EventDomain | Unset): Domain of the event inherited from the calendar. Default: 'general'.
        email (str | Unset): Email for the event.
        end_at (datetime.datetime | Unset): Datetime when the event ends
        fluro_data (EventFluroData | Unset): Fluro-specific event data
        fluro_event_id (str | Unset): The Fluro Event Object ID.
        has_check_ins (bool | Unset): Indicates whether or not this event has any check-ins. This field
            is updated via pubsub when a check-in is created. Not available via sdk.
             Default: False.
        ical_uid (str | Unset): If the event corresponds to an iCal event, this field is the UID of
            the event as it was in the iCal feed.
        manually_edited (bool | Unset): A flag indicating if this event has been manually edited by a user.
        original_occurrence_date (datetime.datetime | Unset): Datetime of occurrence as set by repetition rule
        phone (str | Unset): Phone number for the event.
        published (bool | Unset): a flag indicating if the calendar has been published or not Default: False.
        published_at (datetime.datetime | Unset): Date time when the resource was published
        recurring (bool | Unset): Indicates if an iCal event is recurring.
        send_attendance_reminder (bool | Unset):  Default: False.
        short_code (str | Unset): the 7 character/digit short code Example: 82jvt2y.
        source (EventSource | Unset): Indicates the source of the event.
        start_at (datetime.datetime | Unset): Datetime when the event starts
        status (EventStatus | Unset): Publishing status of event. Default: 'draft'.
        subtitle (str | Unset):  Example: Return of the King.
        updated_at (datetime.datetime | Unset): Date time when the resource was last updated
        url (str | Unset): Website URL for the event.
        url_title (str | Unset): Website URL button display title.
        visibility (EventVisibility | Unset): Visibility status of the event
    """

    app_key: str
    id: UUID
    timezone: str
    title: str
    field_embedded: EventEmbedded | Unset = UNSET
    field_links: Link | Unset = UNSET
    additional_label: str | Unset = UNSET
    all_day: bool | Unset = False
    check_in_enabled: bool | Unset = False
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | None | Unset = UNSET
    description: str | Unset = UNSET
    description_text: str | Unset = UNSET
    domain: EventDomain | Unset = "general"
    email: str | Unset = UNSET
    end_at: datetime.datetime | Unset = UNSET
    fluro_data: EventFluroData | Unset = UNSET
    fluro_event_id: str | Unset = UNSET
    has_check_ins: bool | Unset = False
    ical_uid: str | Unset = UNSET
    manually_edited: bool | Unset = UNSET
    original_occurrence_date: datetime.datetime | Unset = UNSET
    phone: str | Unset = UNSET
    published: bool | Unset = False
    published_at: datetime.datetime | Unset = UNSET
    recurring: bool | Unset = UNSET
    send_attendance_reminder: bool | Unset = False
    short_code: str | Unset = UNSET
    source: EventSource | Unset = UNSET
    start_at: datetime.datetime | Unset = UNSET
    status: EventStatus | Unset = "draft"
    subtitle: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    url: str | Unset = UNSET
    url_title: str | Unset = UNSET
    visibility: EventVisibility | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_key = self.app_key

        id = str(self.id)

        timezone = self.timezone

        title = self.title

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        additional_label = self.additional_label

        all_day = self.all_day

        check_in_enabled = self.check_in_enabled

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: None | str | Unset
        if isinstance(self.deleted_at, Unset):
            deleted_at = UNSET
        elif isinstance(self.deleted_at, datetime.datetime):
            deleted_at = self.deleted_at.isoformat()
        else:
            deleted_at = self.deleted_at

        description = self.description

        description_text = self.description_text

        domain: str | Unset = UNSET
        if not isinstance(self.domain, Unset):
            domain = self.domain

        email = self.email

        end_at: str | Unset = UNSET
        if not isinstance(self.end_at, Unset):
            end_at = self.end_at.isoformat()

        fluro_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fluro_data, Unset):
            fluro_data = self.fluro_data.to_dict()

        fluro_event_id = self.fluro_event_id

        has_check_ins = self.has_check_ins

        ical_uid = self.ical_uid

        manually_edited = self.manually_edited

        original_occurrence_date: str | Unset = UNSET
        if not isinstance(self.original_occurrence_date, Unset):
            original_occurrence_date = self.original_occurrence_date.isoformat()

        phone = self.phone

        published = self.published

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        recurring = self.recurring

        send_attendance_reminder = self.send_attendance_reminder

        short_code = self.short_code

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        start_at: str | Unset = UNSET
        if not isinstance(self.start_at, Unset):
            start_at = self.start_at.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        url = self.url

        url_title = self.url_title

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_key": app_key,
                "id": id,
                "timezone": timezone,
                "title": title,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if additional_label is not UNSET:
            field_dict["additional_label"] = additional_label
        if all_day is not UNSET:
            field_dict["all_day"] = all_day
        if check_in_enabled is not UNSET:
            field_dict["check_in_enabled"] = check_in_enabled
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if description is not UNSET:
            field_dict["description"] = description
        if description_text is not UNSET:
            field_dict["description_text"] = description_text
        if domain is not UNSET:
            field_dict["domain"] = domain
        if email is not UNSET:
            field_dict["email"] = email
        if end_at is not UNSET:
            field_dict["end_at"] = end_at
        if fluro_data is not UNSET:
            field_dict["fluro_data"] = fluro_data
        if fluro_event_id is not UNSET:
            field_dict["fluro_event_id"] = fluro_event_id
        if has_check_ins is not UNSET:
            field_dict["has_check_ins"] = has_check_ins
        if ical_uid is not UNSET:
            field_dict["ical_uid"] = ical_uid
        if manually_edited is not UNSET:
            field_dict["manually_edited"] = manually_edited
        if original_occurrence_date is not UNSET:
            field_dict["original_occurrence_date"] = original_occurrence_date
        if phone is not UNSET:
            field_dict["phone"] = phone
        if published is not UNSET:
            field_dict["published"] = published
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if recurring is not UNSET:
            field_dict["recurring"] = recurring
        if send_attendance_reminder is not UNSET:
            field_dict["send_attendance_reminder"] = send_attendance_reminder
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if source is not UNSET:
            field_dict["source"] = source
        if start_at is not UNSET:
            field_dict["start_at"] = start_at
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if url is not UNSET:
            field_dict["url"] = url
        if url_title is not UNSET:
            field_dict["url_title"] = url_title
        if visibility is not UNSET:
            field_dict["visibility"] = visibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_embedded import EventEmbedded
        from ..models.event_fluro_data import EventFluroData
        from ..models.link import Link

        d = dict(src_dict)
        app_key = d.pop("app_key")

        id = UUID(d.pop("id"))

        timezone = d.pop("timezone")

        title = d.pop("title")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: EventEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = EventEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Link | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Link.from_dict(_field_links)

        additional_label = d.pop("additional_label", UNSET)

        all_day = d.pop("all_day", UNSET)

        check_in_enabled = d.pop("check_in_enabled", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        def _parse_deleted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_at_type_0 = isoparse(data)

                return deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deleted_at = _parse_deleted_at(d.pop("deleted_at", UNSET))

        description = d.pop("description", UNSET)

        description_text = d.pop("description_text", UNSET)

        _domain = d.pop("domain", UNSET)
        domain: EventDomain | Unset
        if isinstance(_domain, Unset):
            domain = UNSET
        else:
            domain = check_event_domain(_domain)

        email = d.pop("email", UNSET)

        _end_at = d.pop("end_at", UNSET)
        end_at: datetime.datetime | Unset
        if isinstance(_end_at, Unset):
            end_at = UNSET
        else:
            end_at = isoparse(_end_at)

        _fluro_data = d.pop("fluro_data", UNSET)
        fluro_data: EventFluroData | Unset
        if isinstance(_fluro_data, Unset):
            fluro_data = UNSET
        else:
            fluro_data = EventFluroData.from_dict(_fluro_data)

        fluro_event_id = d.pop("fluro_event_id", UNSET)

        has_check_ins = d.pop("has_check_ins", UNSET)

        ical_uid = d.pop("ical_uid", UNSET)

        manually_edited = d.pop("manually_edited", UNSET)

        _original_occurrence_date = d.pop("original_occurrence_date", UNSET)
        original_occurrence_date: datetime.datetime | Unset
        if isinstance(_original_occurrence_date, Unset):
            original_occurrence_date = UNSET
        else:
            original_occurrence_date = isoparse(_original_occurrence_date)

        phone = d.pop("phone", UNSET)

        published = d.pop("published", UNSET)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        recurring = d.pop("recurring", UNSET)

        send_attendance_reminder = d.pop("send_attendance_reminder", UNSET)

        short_code = d.pop("short_code", UNSET)

        _source = d.pop("source", UNSET)
        source: EventSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_event_source(_source)

        _start_at = d.pop("start_at", UNSET)
        start_at: datetime.datetime | Unset
        if isinstance(_start_at, Unset):
            start_at = UNSET
        else:
            start_at = isoparse(_start_at)

        _status = d.pop("status", UNSET)
        status: EventStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_event_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        url = d.pop("url", UNSET)

        url_title = d.pop("url_title", UNSET)

        _visibility = d.pop("visibility", UNSET)
        visibility: EventVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = check_event_visibility(_visibility)

        event = cls(
            app_key=app_key,
            id=id,
            timezone=timezone,
            title=title,
            field_embedded=field_embedded,
            field_links=field_links,
            additional_label=additional_label,
            all_day=all_day,
            check_in_enabled=check_in_enabled,
            created_at=created_at,
            deleted_at=deleted_at,
            description=description,
            description_text=description_text,
            domain=domain,
            email=email,
            end_at=end_at,
            fluro_data=fluro_data,
            fluro_event_id=fluro_event_id,
            has_check_ins=has_check_ins,
            ical_uid=ical_uid,
            manually_edited=manually_edited,
            original_occurrence_date=original_occurrence_date,
            phone=phone,
            published=published,
            published_at=published_at,
            recurring=recurring,
            send_attendance_reminder=send_attendance_reminder,
            short_code=short_code,
            source=source,
            start_at=start_at,
            status=status,
            subtitle=subtitle,
            updated_at=updated_at,
            url=url,
            url_title=url_title,
            visibility=visibility,
        )

        event.additional_properties = d
        return event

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

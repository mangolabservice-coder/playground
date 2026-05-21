from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calendar import Calendar
    from ..models.event_embedded_form import EventEmbeddedForm
    from ..models.event_embedded_images_item import EventEmbeddedImagesItem
    from ..models.event_embedded_location import EventEmbeddedLocation
    from ..models.repeating_event import RepeatingEvent
    from ..models.session import Session


T = TypeVar("T", bound="EventEmbedded")


@_attrs_define
class EventEmbedded:
    """
    Attributes:
        calendar (Calendar | Unset):
        calendars (list[Calendar] | Unset):
        form (EventEmbeddedForm | Unset):
        images (list[EventEmbeddedImagesItem] | Unset):
        location (EventEmbeddedLocation | Unset):
        repeating_event (RepeatingEvent | Unset): Stores rules and definitions for the generation of repeated Event
            resources.
        sessions (list[Session] | Unset):
    """

    calendar: Calendar | Unset = UNSET
    calendars: list[Calendar] | Unset = UNSET
    form: EventEmbeddedForm | Unset = UNSET
    images: list[EventEmbeddedImagesItem] | Unset = UNSET
    location: EventEmbeddedLocation | Unset = UNSET
    repeating_event: RepeatingEvent | Unset = UNSET
    sessions: list[Session] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        calendar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calendar, Unset):
            calendar = self.calendar.to_dict()

        calendars: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.calendars, Unset):
            calendars = []
            for calendars_item_data in self.calendars:
                calendars_item = calendars_item_data.to_dict()
                calendars.append(calendars_item)

        form: dict[str, Any] | Unset = UNSET
        if not isinstance(self.form, Unset):
            form = self.form.to_dict()

        images: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = []
            for images_item_data in self.images:
                images_item = images_item_data.to_dict()
                images.append(images_item)

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        repeating_event: dict[str, Any] | Unset = UNSET
        if not isinstance(self.repeating_event, Unset):
            repeating_event = self.repeating_event.to_dict()

        sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sessions, Unset):
            sessions = []
            for sessions_item_data in self.sessions:
                sessions_item = sessions_item_data.to_dict()
                sessions.append(sessions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if calendar is not UNSET:
            field_dict["calendar"] = calendar
        if calendars is not UNSET:
            field_dict["calendars"] = calendars
        if form is not UNSET:
            field_dict["form"] = form
        if images is not UNSET:
            field_dict["images"] = images
        if location is not UNSET:
            field_dict["location"] = location
        if repeating_event is not UNSET:
            field_dict["repeating-event"] = repeating_event
        if sessions is not UNSET:
            field_dict["sessions"] = sessions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar import Calendar
        from ..models.event_embedded_form import EventEmbeddedForm
        from ..models.event_embedded_images_item import EventEmbeddedImagesItem
        from ..models.event_embedded_location import EventEmbeddedLocation
        from ..models.repeating_event import RepeatingEvent
        from ..models.session import Session

        d = dict(src_dict)
        _calendar = d.pop("calendar", UNSET)
        calendar: Calendar | Unset
        if isinstance(_calendar, Unset):
            calendar = UNSET
        else:
            calendar = Calendar.from_dict(_calendar)

        _calendars = d.pop("calendars", UNSET)
        calendars: list[Calendar] | Unset = UNSET
        if _calendars is not UNSET:
            calendars = []
            for calendars_item_data in _calendars:
                calendars_item = Calendar.from_dict(calendars_item_data)

                calendars.append(calendars_item)

        _form = d.pop("form", UNSET)
        form: EventEmbeddedForm | Unset
        if isinstance(_form, Unset):
            form = UNSET
        else:
            form = EventEmbeddedForm.from_dict(_form)

        _images = d.pop("images", UNSET)
        images: list[EventEmbeddedImagesItem] | Unset = UNSET
        if _images is not UNSET:
            images = []
            for images_item_data in _images:
                images_item = EventEmbeddedImagesItem.from_dict(images_item_data)

                images.append(images_item)

        _location = d.pop("location", UNSET)
        location: EventEmbeddedLocation | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = EventEmbeddedLocation.from_dict(_location)

        _repeating_event = d.pop("repeating-event", UNSET)
        repeating_event: RepeatingEvent | Unset
        if isinstance(_repeating_event, Unset):
            repeating_event = UNSET
        else:
            repeating_event = RepeatingEvent.from_dict(_repeating_event)

        _sessions = d.pop("sessions", UNSET)
        sessions: list[Session] | Unset = UNSET
        if _sessions is not UNSET:
            sessions = []
            for sessions_item_data in _sessions:
                sessions_item = Session.from_dict(sessions_item_data)

                sessions.append(sessions_item)

        event_embedded = cls(
            calendar=calendar,
            calendars=calendars,
            form=form,
            images=images,
            location=location,
            repeating_event=repeating_event,
            sessions=sessions,
        )

        event_embedded.additional_properties = d
        return event_embedded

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

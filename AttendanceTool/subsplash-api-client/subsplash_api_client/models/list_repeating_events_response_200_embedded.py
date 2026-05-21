from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repeating_event import RepeatingEvent


T = TypeVar("T", bound="ListRepeatingEventsResponse200Embedded")


@_attrs_define
class ListRepeatingEventsResponse200Embedded:
    """
    Attributes:
        repeating_events (list[RepeatingEvent] | Unset):
    """

    repeating_events: list[RepeatingEvent] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repeating_events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.repeating_events, Unset):
            repeating_events = []
            for repeating_events_item_data in self.repeating_events:
                repeating_events_item = repeating_events_item_data.to_dict()
                repeating_events.append(repeating_events_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if repeating_events is not UNSET:
            field_dict["repeating-events"] = repeating_events

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repeating_event import RepeatingEvent

        d = dict(src_dict)
        _repeating_events = d.pop("repeating-events", UNSET)
        repeating_events: list[RepeatingEvent] | Unset = UNSET
        if _repeating_events is not UNSET:
            repeating_events = []
            for repeating_events_item_data in _repeating_events:
                repeating_events_item = RepeatingEvent.from_dict(repeating_events_item_data)

                repeating_events.append(repeating_events_item)

        list_repeating_events_response_200_embedded = cls(
            repeating_events=repeating_events,
        )

        list_repeating_events_response_200_embedded.additional_properties = d
        return list_repeating_events_response_200_embedded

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

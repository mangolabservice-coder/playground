from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.link import Link
    from ..models.list_repeating_events_response_200_embedded import ListRepeatingEventsResponse200Embedded


T = TypeVar("T", bound="ListRepeatingEventsResponse200")


@_attrs_define
class ListRepeatingEventsResponse200:
    """
    Attributes:
        field_embedded (ListRepeatingEventsResponse200Embedded | Unset):
        field_links (Link | Unset): A Link is a library item that represents a link to some external content.
        count (int | Unset): Number of resources on current page.
        total (int | Unset): Total number of resources across all pages.
    """

    field_embedded: ListRepeatingEventsResponse200Embedded | Unset = UNSET
    field_links: Link | Unset = UNSET
    count: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        count = self.count

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if count is not UNSET:
            field_dict["count"] = count
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link import Link
        from ..models.list_repeating_events_response_200_embedded import ListRepeatingEventsResponse200Embedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: ListRepeatingEventsResponse200Embedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = ListRepeatingEventsResponse200Embedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Link | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Link.from_dict(_field_links)

        count = d.pop("count", UNSET)

        total = d.pop("total", UNSET)

        list_repeating_events_response_200 = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            count=count,
            total=total,
        )

        list_repeating_events_response_200.additional_properties = d
        return list_repeating_events_response_200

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

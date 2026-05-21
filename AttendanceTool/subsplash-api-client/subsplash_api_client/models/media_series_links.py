from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_series_links_media_items import MediaSeriesLinksMediaItems
    from ..models.media_series_links_self import MediaSeriesLinksSelf


T = TypeVar("T", bound="MediaSeriesLinks")


@_attrs_define
class MediaSeriesLinks:
    """
    Attributes:
        media_items (MediaSeriesLinksMediaItems | Unset):
        self_ (MediaSeriesLinksSelf | Unset):
    """

    media_items: MediaSeriesLinksMediaItems | Unset = UNSET
    self_: MediaSeriesLinksSelf | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_items: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media_items, Unset):
            media_items = self.media_items.to_dict()

        self_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_, Unset):
            self_ = self.self_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if media_items is not UNSET:
            field_dict["media-items"] = media_items
        if self_ is not UNSET:
            field_dict["self"] = self_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_series_links_media_items import MediaSeriesLinksMediaItems
        from ..models.media_series_links_self import MediaSeriesLinksSelf

        d = dict(src_dict)
        _media_items = d.pop("media-items", UNSET)
        media_items: MediaSeriesLinksMediaItems | Unset
        if isinstance(_media_items, Unset):
            media_items = UNSET
        else:
            media_items = MediaSeriesLinksMediaItems.from_dict(_media_items)

        _self_ = d.pop("self", UNSET)
        self_: MediaSeriesLinksSelf | Unset
        if isinstance(_self_, Unset):
            self_ = UNSET
        else:
            self_ = MediaSeriesLinksSelf.from_dict(_self_)

        media_series_links = cls(
            media_items=media_items,
            self_=self_,
        )

        media_series_links.additional_properties = d
        return media_series_links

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

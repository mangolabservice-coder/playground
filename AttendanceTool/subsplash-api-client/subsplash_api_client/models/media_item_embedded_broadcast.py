from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaItemEmbeddedBroadcast")


@_attrs_define
class MediaItemEmbeddedBroadcast:
    """The linked Broadcast resource. When creating a new MediaItem, you can include the Broadcast resource to be created
    as well. When updating a MediaItem, you can include the Broadcast resource to be updated, but cannot create a new
    Broadcast or delete a Broadcast.

        Attributes:
            end_at (datetime.datetime | Unset): The time when the broadcast is specified to end at in UTC.
            start_at (datetime.datetime | Unset): The time when the broadcast is specified to start at in UTC.
            vod_m3u8_url (str | Unset): The url of the HLS asset's m3u8 manifest if created (this is about 3 minutes after
                the broadcast has stopped). Otherwise this field is omitted.
    """

    end_at: datetime.datetime | Unset = UNSET
    start_at: datetime.datetime | Unset = UNSET
    vod_m3u8_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_at: str | Unset = UNSET
        if not isinstance(self.end_at, Unset):
            end_at = self.end_at.isoformat()

        start_at: str | Unset = UNSET
        if not isinstance(self.start_at, Unset):
            start_at = self.start_at.isoformat()

        vod_m3u8_url = self.vod_m3u8_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end_at is not UNSET:
            field_dict["end_at"] = end_at
        if start_at is not UNSET:
            field_dict["start_at"] = start_at
        if vod_m3u8_url is not UNSET:
            field_dict["vod_m3u8_url"] = vod_m3u8_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _end_at = d.pop("end_at", UNSET)
        end_at: datetime.datetime | Unset
        if isinstance(_end_at, Unset):
            end_at = UNSET
        else:
            end_at = isoparse(_end_at)

        _start_at = d.pop("start_at", UNSET)
        start_at: datetime.datetime | Unset
        if isinstance(_start_at, Unset):
            start_at = UNSET
        else:
            start_at = isoparse(_start_at)

        vod_m3u8_url = d.pop("vod_m3u8_url", UNSET)

        media_item_embedded_broadcast = cls(
            end_at=end_at,
            start_at=start_at,
            vod_m3u8_url=vod_m3u8_url,
        )

        media_item_embedded_broadcast.additional_properties = d
        return media_item_embedded_broadcast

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_media_item_body_embedded_live_template import UpdateMediaItemBodyEmbeddedLiveTemplate


T = TypeVar("T", bound="UpdateMediaItemBodyEmbedded")


@_attrs_define
class UpdateMediaItemBodyEmbedded:
    """
    Attributes:
        live_template (UpdateMediaItemBodyEmbeddedLiveTemplate | Unset): The linked LiveTemplate resource. When creating
            a media item, it's possible to pass a LiveTemplate ID to reference the LiveTemplate
            that was used to create this media item.
            See <https://api.docs.subsplash.net/live/#tag/LiveTemplate>
    """

    live_template: UpdateMediaItemBodyEmbeddedLiveTemplate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        live_template: dict[str, Any] | Unset = UNSET
        if not isinstance(self.live_template, Unset):
            live_template = self.live_template.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if live_template is not UNSET:
            field_dict["live-template"] = live_template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_media_item_body_embedded_live_template import UpdateMediaItemBodyEmbeddedLiveTemplate

        d = dict(src_dict)
        _live_template = d.pop("live-template", UNSET)
        live_template: UpdateMediaItemBodyEmbeddedLiveTemplate | Unset
        if isinstance(_live_template, Unset):
            live_template = UNSET
        else:
            live_template = UpdateMediaItemBodyEmbeddedLiveTemplate.from_dict(_live_template)

        update_media_item_body_embedded = cls(
            live_template=live_template,
        )

        update_media_item_body_embedded.additional_properties = d
        return update_media_item_body_embedded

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

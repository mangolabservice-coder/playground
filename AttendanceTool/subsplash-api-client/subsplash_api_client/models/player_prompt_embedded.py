from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.player_prompt_embedded_media_item import PlayerPromptEmbeddedMediaItem


T = TypeVar("T", bound="PlayerPromptEmbedded")


@_attrs_define
class PlayerPromptEmbedded:
    """
    Attributes:
        media_item (PlayerPromptEmbeddedMediaItem): The related media item. Cannot be set for default resources.
    """

    media_item: PlayerPromptEmbeddedMediaItem
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_item = self.media_item.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media-item": media_item,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.player_prompt_embedded_media_item import PlayerPromptEmbeddedMediaItem

        d = dict(src_dict)
        media_item = PlayerPromptEmbeddedMediaItem.from_dict(d.pop("media-item"))

        player_prompt_embedded = cls(
            media_item=media_item,
        )

        player_prompt_embedded.additional_properties = d
        return player_prompt_embedded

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

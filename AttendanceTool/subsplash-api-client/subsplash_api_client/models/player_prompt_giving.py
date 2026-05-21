from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlayerPromptGiving")


@_attrs_define
class PlayerPromptGiving:
    """The settings for a prompt with type set to 'give'. Not present for other types.

    Attributes:
        default_amounts (bool | Unset): Denotes that the prompt will display the default amounts of $10, $50, $100,
            Custom. Setting this to false displays no amounts and provides an alternate experience with a tap/click that
            takes the user to the giving form with no pre-filled options. Default: True.
    """

    default_amounts: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_amounts = self.default_amounts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_amounts is not UNSET:
            field_dict["default_amounts"] = default_amounts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_amounts = d.pop("default_amounts", UNSET)

        player_prompt_giving = cls(
            default_amounts=default_amounts,
        )

        player_prompt_giving.additional_properties = d
        return player_prompt_giving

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

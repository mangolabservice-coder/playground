from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_field_value_choice_choice import CustomFieldValueChoiceChoice


T = TypeVar("T", bound="CustomFieldValueChoice")


@_attrs_define
class CustomFieldValueChoice:
    """A chosen value for a custom profile field.

    Attributes:
        choice (CustomFieldValueChoiceChoice | Unset):
    """

    choice: CustomFieldValueChoiceChoice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        choice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.choice, Unset):
            choice = self.choice.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if choice is not UNSET:
            field_dict["choice"] = choice

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_value_choice_choice import CustomFieldValueChoiceChoice

        d = dict(src_dict)
        _choice = d.pop("choice", UNSET)
        choice: CustomFieldValueChoiceChoice | Unset
        if isinstance(_choice, Unset):
            choice = UNSET
        else:
            choice = CustomFieldValueChoiceChoice.from_dict(_choice)

        custom_field_value_choice = cls(
            choice=choice,
        )

        custom_field_value_choice.additional_properties = d
        return custom_field_value_choice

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

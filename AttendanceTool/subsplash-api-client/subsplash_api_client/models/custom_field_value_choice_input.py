from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_field_value_choice_input_choice import CustomFieldValueChoiceInputChoice


T = TypeVar("T", bound="CustomFieldValueChoiceInput")


@_attrs_define
class CustomFieldValueChoiceInput:
    """A value for a custom profile field that can be used when creating or updating a profile.

    Attributes:
        choice (CustomFieldValueChoiceInputChoice):
    """

    choice: CustomFieldValueChoiceInputChoice
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        choice = self.choice.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "choice": choice,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_value_choice_input_choice import CustomFieldValueChoiceInputChoice

        d = dict(src_dict)
        choice = CustomFieldValueChoiceInputChoice.from_dict(d.pop("choice"))

        custom_field_value_choice_input = cls(
            choice=choice,
        )

        custom_field_value_choice_input.additional_properties = d
        return custom_field_value_choice_input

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

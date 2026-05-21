from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_field_value_choice_input import CustomFieldValueChoiceInput
    from ..models.custom_field_value_date import CustomFieldValueDate
    from ..models.custom_field_value_input_custom_field_definition import CustomFieldValueInputCustomFieldDefinition
    from ..models.custom_field_value_text import CustomFieldValueText


T = TypeVar("T", bound="CustomFieldValueInput")


@_attrs_define
class CustomFieldValueInput:
    """A value for a custom profile field that can be used when creating or updating a profile.

    Attributes:
        custom_field_definition (CustomFieldValueInputCustomFieldDefinition): The related custom field definition. See
            <#tag/CustomFieldDefinition>
        value (CustomFieldValueChoiceInput | CustomFieldValueDate | CustomFieldValueText |
            list[CustomFieldValueChoiceInput]): The value of the custom field.
    """

    custom_field_definition: CustomFieldValueInputCustomFieldDefinition
    value: CustomFieldValueChoiceInput | CustomFieldValueDate | CustomFieldValueText | list[CustomFieldValueChoiceInput]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_field_value_choice_input import CustomFieldValueChoiceInput
        from ..models.custom_field_value_text import CustomFieldValueText

        custom_field_definition = self.custom_field_definition.to_dict()

        value: dict[str, Any] | list[dict[str, Any]]
        if isinstance(self.value, CustomFieldValueText):
            value = self.value.to_dict()
        elif isinstance(self.value, CustomFieldValueChoiceInput):
            value = self.value.to_dict()
        elif isinstance(self.value, list):
            value = []
            for componentsschemas_custom_field_value_choices_input_item_data in self.value:
                componentsschemas_custom_field_value_choices_input_item = (
                    componentsschemas_custom_field_value_choices_input_item_data.to_dict()
                )
                value.append(componentsschemas_custom_field_value_choices_input_item)

        else:
            value = self.value.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "custom_field_definition": custom_field_definition,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_value_choice_input import CustomFieldValueChoiceInput
        from ..models.custom_field_value_date import CustomFieldValueDate
        from ..models.custom_field_value_input_custom_field_definition import CustomFieldValueInputCustomFieldDefinition
        from ..models.custom_field_value_text import CustomFieldValueText

        d = dict(src_dict)
        custom_field_definition = CustomFieldValueInputCustomFieldDefinition.from_dict(d.pop("custom_field_definition"))

        def _parse_value(
            data: object,
        ) -> (
            CustomFieldValueChoiceInput
            | CustomFieldValueDate
            | CustomFieldValueText
            | list[CustomFieldValueChoiceInput]
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = CustomFieldValueText.from_dict(data)

                return value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_1 = CustomFieldValueChoiceInput.from_dict(data)

                return value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                value_type_2 = []
                _value_type_2 = data
                for componentsschemas_custom_field_value_choices_input_item_data in _value_type_2:
                    componentsschemas_custom_field_value_choices_input_item = CustomFieldValueChoiceInput.from_dict(
                        componentsschemas_custom_field_value_choices_input_item_data
                    )

                    value_type_2.append(componentsschemas_custom_field_value_choices_input_item)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            value_type_3 = CustomFieldValueDate.from_dict(data)

            return value_type_3

        value = _parse_value(d.pop("value"))

        custom_field_value_input = cls(
            custom_field_definition=custom_field_definition,
            value=value,
        )

        custom_field_value_input.additional_properties = d
        return custom_field_value_input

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

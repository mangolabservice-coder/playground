from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_field_value_choice import CustomFieldValueChoice
    from ..models.custom_field_value_custom_field_definition import CustomFieldValueCustomFieldDefinition
    from ..models.custom_field_value_date import CustomFieldValueDate
    from ..models.custom_field_value_text import CustomFieldValueText


T = TypeVar("T", bound="CustomFieldValue")


@_attrs_define
class CustomFieldValue:
    """A value for a custom profile field, where the field is defined by a
    [CustomFieldDefinition](#tag/CustomFieldDefinition).

        Attributes:
            custom_field_definition (CustomFieldValueCustomFieldDefinition): The related custom field definition. See
                <#tag/CustomFieldDefinition>
            value (CustomFieldValueChoice | CustomFieldValueDate | CustomFieldValueText | list[CustomFieldValueChoice]): The
                value of the custom field.
    """

    custom_field_definition: CustomFieldValueCustomFieldDefinition
    value: CustomFieldValueChoice | CustomFieldValueDate | CustomFieldValueText | list[CustomFieldValueChoice]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_field_value_choice import CustomFieldValueChoice
        from ..models.custom_field_value_text import CustomFieldValueText

        custom_field_definition = self.custom_field_definition.to_dict()

        value: dict[str, Any] | list[dict[str, Any]]
        if isinstance(self.value, CustomFieldValueText):
            value = self.value.to_dict()
        elif isinstance(self.value, CustomFieldValueChoice):
            value = self.value.to_dict()
        elif isinstance(self.value, list):
            value = []
            for componentsschemas_custom_field_value_choices_item_data in self.value:
                componentsschemas_custom_field_value_choices_item = (
                    componentsschemas_custom_field_value_choices_item_data.to_dict()
                )
                value.append(componentsschemas_custom_field_value_choices_item)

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
        from ..models.custom_field_value_choice import CustomFieldValueChoice
        from ..models.custom_field_value_custom_field_definition import CustomFieldValueCustomFieldDefinition
        from ..models.custom_field_value_date import CustomFieldValueDate
        from ..models.custom_field_value_text import CustomFieldValueText

        d = dict(src_dict)
        custom_field_definition = CustomFieldValueCustomFieldDefinition.from_dict(d.pop("custom_field_definition"))

        def _parse_value(
            data: object,
        ) -> CustomFieldValueChoice | CustomFieldValueDate | CustomFieldValueText | list[CustomFieldValueChoice]:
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
                value_type_1 = CustomFieldValueChoice.from_dict(data)

                return value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                value_type_2 = []
                _value_type_2 = data
                for componentsschemas_custom_field_value_choices_item_data in _value_type_2:
                    componentsschemas_custom_field_value_choices_item = CustomFieldValueChoice.from_dict(
                        componentsschemas_custom_field_value_choices_item_data
                    )

                    value_type_2.append(componentsschemas_custom_field_value_choices_item)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            value_type_3 = CustomFieldValueDate.from_dict(data)

            return value_type_3

        value = _parse_value(d.pop("value"))

        custom_field_value = cls(
            custom_field_definition=custom_field_definition,
            value=value,
        )

        custom_field_value.additional_properties = d
        return custom_field_value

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

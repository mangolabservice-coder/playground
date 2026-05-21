from typing import Literal, cast

CustomFieldDefinitionType = Literal["checkbox", "date", "dropdown", "long_text", "short_text"]

CUSTOM_FIELD_DEFINITION_TYPE_VALUES: set[CustomFieldDefinitionType] = {
    "checkbox",
    "date",
    "dropdown",
    "long_text",
    "short_text",
}


def check_custom_field_definition_type(value: str) -> CustomFieldDefinitionType:
    if value in CUSTOM_FIELD_DEFINITION_TYPE_VALUES:
        return cast(CustomFieldDefinitionType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CUSTOM_FIELD_DEFINITION_TYPE_VALUES!r}")

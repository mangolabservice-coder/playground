from typing import Literal, cast

CustomFieldDefinitionStatus = Literal["active", "archived"]

CUSTOM_FIELD_DEFINITION_STATUS_VALUES: set[CustomFieldDefinitionStatus] = {
    "active",
    "archived",
}


def check_custom_field_definition_status(value: str) -> CustomFieldDefinitionStatus:
    if value in CUSTOM_FIELD_DEFINITION_STATUS_VALUES:
        return cast(CustomFieldDefinitionStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CUSTOM_FIELD_DEFINITION_STATUS_VALUES!r}")

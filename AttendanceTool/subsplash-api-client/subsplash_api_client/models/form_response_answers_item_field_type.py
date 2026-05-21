from typing import Literal, cast

FormResponseAnswersItemFieldType = Literal[
    "date",
    "dropdown",
    "email",
    "file_upload",
    "group",
    "legal",
    "long_text",
    "multiple_choice",
    "number",
    "opinion_scale",
    "payment",
    "phone_number",
    "picture_choice",
    "rating",
    "short_text",
    "statement",
    "website",
    "yes_no",
]

FORM_RESPONSE_ANSWERS_ITEM_FIELD_TYPE_VALUES: set[FormResponseAnswersItemFieldType] = {
    "date",
    "dropdown",
    "email",
    "file_upload",
    "group",
    "legal",
    "long_text",
    "multiple_choice",
    "number",
    "opinion_scale",
    "payment",
    "phone_number",
    "picture_choice",
    "rating",
    "short_text",
    "statement",
    "website",
    "yes_no",
}


def check_form_response_answers_item_field_type(value: str) -> FormResponseAnswersItemFieldType:
    if value in FORM_RESPONSE_ANSWERS_ITEM_FIELD_TYPE_VALUES:
        return cast(FormResponseAnswersItemFieldType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FORM_RESPONSE_ANSWERS_ITEM_FIELD_TYPE_VALUES!r}")

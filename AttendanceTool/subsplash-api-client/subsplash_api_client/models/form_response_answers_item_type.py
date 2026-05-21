from typing import Literal, cast

FormResponseAnswersItemType = Literal[
    "boolean", "choice", "choices", "date", "email", "file_url", "number", "text", "url"
]

FORM_RESPONSE_ANSWERS_ITEM_TYPE_VALUES: set[FormResponseAnswersItemType] = {
    "boolean",
    "choice",
    "choices",
    "date",
    "email",
    "file_url",
    "number",
    "text",
    "url",
}


def check_form_response_answers_item_type(value: str) -> FormResponseAnswersItemType:
    if value in FORM_RESPONSE_ANSWERS_ITEM_TYPE_VALUES:
        return cast(FormResponseAnswersItemType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FORM_RESPONSE_ANSWERS_ITEM_TYPE_VALUES!r}")

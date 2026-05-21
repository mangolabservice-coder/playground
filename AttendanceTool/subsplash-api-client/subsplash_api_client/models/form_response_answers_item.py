from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.form_response_answers_item_field_type import (
    FormResponseAnswersItemFieldType,
    check_form_response_answers_item_field_type,
)
from ..models.form_response_answers_item_type import FormResponseAnswersItemType, check_form_response_answers_item_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="FormResponseAnswersItem")


@_attrs_define
class FormResponseAnswersItem:
    """
    Attributes:
        field_id (str | Unset): The unique id of the form field the answer refers to.
        field_type (FormResponseAnswersItemFieldType | Unset): The field's type from the form.
        type_ (FormResponseAnswersItemType | Unset): The answer field's data type.
        value (str | Unset): The string representation of the answer.
    """

    field_id: str | Unset = UNSET
    field_type: FormResponseAnswersItemFieldType | Unset = UNSET
    type_: FormResponseAnswersItemType | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        field_type: str | Unset = UNSET
        if not isinstance(self.field_type, Unset):
            field_type = self.field_type

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_id is not UNSET:
            field_dict["field_id"] = field_id
        if field_type is not UNSET:
            field_dict["field_type"] = field_type
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_id = d.pop("field_id", UNSET)

        _field_type = d.pop("field_type", UNSET)
        field_type: FormResponseAnswersItemFieldType | Unset
        if isinstance(_field_type, Unset):
            field_type = UNSET
        else:
            field_type = check_form_response_answers_item_field_type(_field_type)

        _type_ = d.pop("type", UNSET)
        type_: FormResponseAnswersItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_form_response_answers_item_type(_type_)

        value = d.pop("value", UNSET)

        form_response_answers_item = cls(
            field_id=field_id,
            field_type=field_type,
            type_=type_,
            value=value,
        )

        form_response_answers_item.additional_properties = d
        return form_response_answers_item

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

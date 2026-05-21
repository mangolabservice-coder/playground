from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.form_response_answers_item import FormResponseAnswersItem


T = TypeVar("T", bound="FormResponse")


@_attrs_define
class FormResponse:
    """The response resource contains the information collected by end users when submitting a form.

    Attributes:
        answers (list[FormResponseAnswersItem]): An object containing the data collected for each field.
        loaded_at (datetime.datetime): Time when the form was initially loaded by the end user.
    """

    answers: list[FormResponseAnswersItem]
    loaded_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        loaded_at = self.loaded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "answers": answers,
                "loaded_at": loaded_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_response_answers_item import FormResponseAnswersItem

        d = dict(src_dict)
        answers = []
        _answers = d.pop("answers")
        for answers_item_data in _answers:
            answers_item = FormResponseAnswersItem.from_dict(answers_item_data)

            answers.append(answers_item)

        loaded_at = isoparse(d.pop("loaded_at"))

        form_response = cls(
            answers=answers,
            loaded_at=loaded_at,
        )

        form_response.additional_properties = d
        return form_response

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

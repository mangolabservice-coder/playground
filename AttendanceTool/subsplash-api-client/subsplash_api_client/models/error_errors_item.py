from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.error_errors_item_source import ErrorErrorsItemSource


T = TypeVar("T", bound="ErrorErrorsItem")


@_attrs_define
class ErrorErrorsItem:
    """
    Attributes:
        code (str | Unset): An application-specific error code, expressed as a string value.
        detail (str | Unset): A human-readable explanation specific to this occurrence of the problem.
        id (str | Unset): A unique identifier for this particular occurrence of the problem.
        source (ErrorErrorsItemSource | Unset):
    """

    code: str | Unset = UNSET
    detail: str | Unset = UNSET
    id: str | Unset = UNSET
    source: ErrorErrorsItemSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        detail = self.detail

        id = self.id

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if detail is not UNSET:
            field_dict["detail"] = detail
        if id is not UNSET:
            field_dict["id"] = id
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_errors_item_source import ErrorErrorsItemSource

        d = dict(src_dict)
        code = d.pop("code", UNSET)

        detail = d.pop("detail", UNSET)

        id = d.pop("id", UNSET)

        _source = d.pop("source", UNSET)
        source: ErrorErrorsItemSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = ErrorErrorsItemSource.from_dict(_source)

        error_errors_item = cls(
            code=code,
            detail=detail,
            id=id,
            source=source,
        )

        error_errors_item.additional_properties = d
        return error_errors_item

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

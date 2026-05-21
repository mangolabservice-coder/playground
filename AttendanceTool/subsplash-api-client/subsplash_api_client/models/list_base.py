from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.list_base_sort_type import ListBaseSortType, check_list_base_sort_type
from ..models.list_base_status import ListBaseStatus, check_list_base_status
from ..models.list_base_type import ListBaseType, check_list_base_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListBase")


@_attrs_define
class ListBase:
    """A resource to represent a list of non-homogeneous library items.

    Attributes:
        app_key (str): Six character app code.
        id (UUID):
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        generated (bool | Unset): Indicates that the list was created by the system. This is done in certain situations,
            like when the content source of a [Web App](web_app.md) is based on filter and sort settings. Generated lists
            don't appear as library items; they are only used behind the scenes. Only used for dynamic lists. Defaults to
            `false`.
        include_seriesless_media_items (bool | Unset): Indicates if the list will include seriesless media items in it's
            contents.
        list_rows_count (int | Unset): The number of list rows in the list, both published and unpublished. Only set for
            standard lists.
        max_item_count (int | Unset): Maximum number of items to pull into a list.
        published_at (datetime.datetime | Unset): Moment when the resource was or will be published.
        short_code (str | Unset): Random string that uniquely identifies the resource.
        sort_type (ListBaseSortType | Unset): Item sort method. Always `null` for standard lists. Allowed values:
              * `newest`: Most-recent to least-recent `created_at` values [default]
              * `oldest`: Least-recent to most-recent `created_at` values
              * `alphabetical`
              * `reverse_alphabetical`
              * `newest_date`: Most-recent to least-recent `date` values.
              * `oldest_date`: Least-recent to most-recent `date` values
              * `position` [**DEPRECATED**, not available for new lists or when updating list]
            `newest_date` and `oldest_date` are only relevant for dynamic lists of Media Items. For lists of other types
            they behave the same as `newest` and `oldest`, respectively.
        status (ListBaseStatus | Unset): Publishing status of item. Draft is the default.
        subtitle (str | Unset): Subtitle of the resource. Maximum length is 100 characters.
        title (str | Unset): Title of the resource. Maximum length is 100 characters.
        type_ (ListBaseType | Unset): Type states how items are added to the list.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    app_key: str
    id: UUID
    created_at: datetime.datetime | Unset = UNSET
    generated: bool | Unset = UNSET
    include_seriesless_media_items: bool | Unset = UNSET
    list_rows_count: int | Unset = UNSET
    max_item_count: int | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    short_code: str | Unset = UNSET
    sort_type: ListBaseSortType | Unset = UNSET
    status: ListBaseStatus | Unset = UNSET
    subtitle: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: ListBaseType | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_key = self.app_key

        id = str(self.id)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        generated = self.generated

        include_seriesless_media_items = self.include_seriesless_media_items

        list_rows_count = self.list_rows_count

        max_item_count = self.max_item_count

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        short_code = self.short_code

        sort_type: str | Unset = UNSET
        if not isinstance(self.sort_type, Unset):
            sort_type = self.sort_type

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        title = self.title

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_key": app_key,
                "id": id,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if generated is not UNSET:
            field_dict["generated"] = generated
        if include_seriesless_media_items is not UNSET:
            field_dict["include_seriesless_media_items"] = include_seriesless_media_items
        if list_rows_count is not UNSET:
            field_dict["list_rows_count"] = list_rows_count
        if max_item_count is not UNSET:
            field_dict["max_item_count"] = max_item_count
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if sort_type is not UNSET:
            field_dict["sort_type"] = sort_type
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if title is not UNSET:
            field_dict["title"] = title
        if type_ is not UNSET:
            field_dict["type"] = type_
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_key = d.pop("app_key")

        id = UUID(d.pop("id"))

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        generated = d.pop("generated", UNSET)

        include_seriesless_media_items = d.pop("include_seriesless_media_items", UNSET)

        list_rows_count = d.pop("list_rows_count", UNSET)

        max_item_count = d.pop("max_item_count", UNSET)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        short_code = d.pop("short_code", UNSET)

        _sort_type = d.pop("sort_type", UNSET)
        sort_type: ListBaseSortType | Unset
        if isinstance(_sort_type, Unset):
            sort_type = UNSET
        else:
            sort_type = check_list_base_sort_type(_sort_type)

        _status = d.pop("status", UNSET)
        status: ListBaseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_list_base_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        title = d.pop("title", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: ListBaseType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_list_base_type(_type_)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        list_base = cls(
            app_key=app_key,
            id=id,
            created_at=created_at,
            generated=generated,
            include_seriesless_media_items=include_seriesless_media_items,
            list_rows_count=list_rows_count,
            max_item_count=max_item_count,
            published_at=published_at,
            short_code=short_code,
            sort_type=sort_type,
            status=status,
            subtitle=subtitle,
            title=title,
            type_=type_,
            updated_at=updated_at,
        )

        list_base.additional_properties = d
        return list_base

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

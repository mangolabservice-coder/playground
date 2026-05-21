from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.media_series_display_type import MediaSeriesDisplayType, check_media_series_display_type
from ..models.media_series_status import MediaSeriesStatus, check_media_series_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_series_embedded import MediaSeriesEmbedded
    from ..models.media_series_links import MediaSeriesLinks


T = TypeVar("T", bound="MediaSeries")


@_attrs_define
class MediaSeries:
    """The Media Series type is used to contain a collection of Media Items.

    Attributes:
        field_embedded (MediaSeriesEmbedded | Unset):
        field_links (MediaSeriesLinks | Unset):
        app_key (str | Unset): Six character app code.
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        deleted_at (datetime.datetime | Unset): Moment when the resource was deleted.
        display_type (MediaSeriesDisplayType | Unset): Method for displaying Media Items in series list. Default:
            'thumbnails'.
        id (UUID | Unset): Unique identifier for the resource.
        is_default (bool | Unset): Always `false`. Default: False.
        legacy_series_list_id (int | Unset): Supports legacy method of grouping series.
        media_items_count (int | Unset): Number of media items in the media series.
        position (int | Unset): Position where media series should appear in a manually-reordered
            Smart List. If we manage to get rid of manually-oredered smart lists,
            this can be deprecated.
        published_at (datetime.datetime | Unset): Moment when the resource was or will be published.
        published_media_items_count (int | Unset): Number of published media items in the media series.
        short_code (str | Unset): Short unique identifier.
        slug (str | Unset): Slug of the media series for use in URLs
        status (MediaSeriesStatus | Unset): Publishing status of series. Default: 'draft'.
        subtitle (str | Unset):
        summary (str | Unset): Long-form text description of the media item. May include hyperlinks, paragraphs, and
            line breaks formatted as HTML.
        summary_text (str | Unset): Text description of the media item, based on summary, with HTML removed.
        title (str | Unset):
        updated_at (datetime.datetime | Unset): Moment when the resource was last changed.
    """

    field_embedded: MediaSeriesEmbedded | Unset = UNSET
    field_links: MediaSeriesLinks | Unset = UNSET
    app_key: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    display_type: MediaSeriesDisplayType | Unset = "thumbnails"
    id: UUID | Unset = UNSET
    is_default: bool | Unset = False
    legacy_series_list_id: int | Unset = UNSET
    media_items_count: int | Unset = UNSET
    position: int | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    published_media_items_count: int | Unset = UNSET
    short_code: str | Unset = UNSET
    slug: str | Unset = UNSET
    status: MediaSeriesStatus | Unset = "draft"
    subtitle: str | Unset = UNSET
    summary: str | Unset = UNSET
    summary_text: str | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        app_key = self.app_key

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        display_type: str | Unset = UNSET
        if not isinstance(self.display_type, Unset):
            display_type = self.display_type

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        is_default = self.is_default

        legacy_series_list_id = self.legacy_series_list_id

        media_items_count = self.media_items_count

        position = self.position

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        published_media_items_count = self.published_media_items_count

        short_code = self.short_code

        slug = self.slug

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        summary = self.summary

        summary_text = self.summary_text

        title = self.title

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if display_type is not UNSET:
            field_dict["display_type"] = display_type
        if id is not UNSET:
            field_dict["id"] = id
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if legacy_series_list_id is not UNSET:
            field_dict["legacy_series_list_id"] = legacy_series_list_id
        if media_items_count is not UNSET:
            field_dict["media_items_count"] = media_items_count
        if position is not UNSET:
            field_dict["position"] = position
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if published_media_items_count is not UNSET:
            field_dict["published_media_items_count"] = published_media_items_count
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if slug is not UNSET:
            field_dict["slug"] = slug
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if summary is not UNSET:
            field_dict["summary"] = summary
        if summary_text is not UNSET:
            field_dict["summary_text"] = summary_text
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_series_embedded import MediaSeriesEmbedded
        from ..models.media_series_links import MediaSeriesLinks

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: MediaSeriesEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = MediaSeriesEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: MediaSeriesLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = MediaSeriesLinks.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _deleted_at = d.pop("deleted_at", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = isoparse(_deleted_at)

        _display_type = d.pop("display_type", UNSET)
        display_type: MediaSeriesDisplayType | Unset
        if isinstance(_display_type, Unset):
            display_type = UNSET
        else:
            display_type = check_media_series_display_type(_display_type)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        is_default = d.pop("is_default", UNSET)

        legacy_series_list_id = d.pop("legacy_series_list_id", UNSET)

        media_items_count = d.pop("media_items_count", UNSET)

        position = d.pop("position", UNSET)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        published_media_items_count = d.pop("published_media_items_count", UNSET)

        short_code = d.pop("short_code", UNSET)

        slug = d.pop("slug", UNSET)

        _status = d.pop("status", UNSET)
        status: MediaSeriesStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_media_series_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        summary = d.pop("summary", UNSET)

        summary_text = d.pop("summary_text", UNSET)

        title = d.pop("title", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        media_series = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            created_at=created_at,
            deleted_at=deleted_at,
            display_type=display_type,
            id=id,
            is_default=is_default,
            legacy_series_list_id=legacy_series_list_id,
            media_items_count=media_items_count,
            position=position,
            published_at=published_at,
            published_media_items_count=published_media_items_count,
            short_code=short_code,
            slug=slug,
            status=status,
            subtitle=subtitle,
            summary=summary,
            summary_text=summary_text,
            title=title,
            updated_at=updated_at,
        )

        media_series.additional_properties = d
        return media_series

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

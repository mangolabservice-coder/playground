from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.media_item_status import MediaItemStatus, check_media_item_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_item_embedded import MediaItemEmbedded
    from ..models.media_item_links import MediaItemLinks


T = TypeVar("T", bound="MediaItem")


@_attrs_define
class MediaItem:
    """A Media Item is the basic resource used to combine video, audio, a document,
    and metadata into one unit. Each one usually corresponds to a client's
    sermon. Each media item may be associated with a Media Series.

        Attributes:
            field_embedded (MediaItemEmbedded | Unset):
            field_links (MediaItemLinks | Unset):
            additional_label (str | Unset): Another text field.
            app_key (str | Unset): Six character app code.
            auto_publish (bool | Unset): Indicates to automatically publish the media item when the transcoding
                jobs for its audio and/or video are complete.
            created_at (datetime.datetime | Unset): Moment when the resource was created.
            date (datetime.datetime | Unset): Arbitrary date to associate with the media item.
            deleted_at (datetime.datetime | Unset): Moment when the resource was deleted.
            external_audio_url (str | Unset): URL to an audio file.
            external_id (str | Unset): Unique identifier from a third-party source. Not populated in most media-items, but
                may have custom uses in certain apps.
            external_m3u8_url (str | Unset): URL to a m3u8 playlist file.
            external_video_url (str | Unset): URL to a video file.
            id (UUID | Unset): Unique identifier for the resource.
            legacy_id (int | Unset): Legacy identifier for the resource. Required by Podcasts.
            outline_button_title (str | Unset): Title of the first button.
            outline_button_url (str | Unset): Destination URL for the first button.
            podcast_guid (str | Unset): A unique identifier for a media item used in a podcast feed.
            position (int | None | Unset): Location in Media Series item list, or `null` if draft.
            published_at (datetime.datetime | Unset): Moment when the item was or will be published.
            scriptures (list[str] | Unset): Array of scripture references Example: ['John.3.14-John.3.16', 'Matthew.1.1'].
            short_code (str | Unset): Short unique identifier. Can only be provided on media item creation. If omitted, it
                will be auto-generated.
            slug (str | Unset): Slug of the media item for use in URLs
            speaker (str | Unset): Another text field.
            status (MediaItemStatus | Unset): Publishing status of item. Default: 'draft'.
            subtitle (str | Unset): Media item subtitle.
            summary (str | Unset): Long-form text description of the media item. May include hyperlinks, paragraphs, and
                line breaks formatted as HTML.
            summary_text (str | Unset): Text description of the media item, based on summary, with HTML removed.
            tags (list[str] | Unset): Array of tags of the form `{type}:{title}`. See the Tag.type
                documentation for supported types.
                 Example: ['topic:Faith and Works', 'speaker:John Smith'].
            title (str | Unset): Title of the media item.
            updated_at (datetime.datetime | Unset): Moment when the resource was last changed.
            uses_live_vod (bool | Unset): Indicates if the livestream's VOD has been removed. Default: True.
            web_video_button_title (str | Unset): Title of the second button.
            web_video_button_url (str | Unset): Destination URL for the second button.
            website_button_title (str | Unset): Title of the third button.
            website_button_url (str | Unset): Destination URL for the third button.
    """

    field_embedded: MediaItemEmbedded | Unset = UNSET
    field_links: MediaItemLinks | Unset = UNSET
    additional_label: str | Unset = UNSET
    app_key: str | Unset = UNSET
    auto_publish: bool | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    date: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    external_audio_url: str | Unset = UNSET
    external_id: str | Unset = UNSET
    external_m3u8_url: str | Unset = UNSET
    external_video_url: str | Unset = UNSET
    id: UUID | Unset = UNSET
    legacy_id: int | Unset = UNSET
    outline_button_title: str | Unset = UNSET
    outline_button_url: str | Unset = UNSET
    podcast_guid: str | Unset = UNSET
    position: int | None | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    scriptures: list[str] | Unset = UNSET
    short_code: str | Unset = UNSET
    slug: str | Unset = UNSET
    speaker: str | Unset = UNSET
    status: MediaItemStatus | Unset = "draft"
    subtitle: str | Unset = UNSET
    summary: str | Unset = UNSET
    summary_text: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    uses_live_vod: bool | Unset = True
    web_video_button_title: str | Unset = UNSET
    web_video_button_url: str | Unset = UNSET
    website_button_title: str | Unset = UNSET
    website_button_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        additional_label = self.additional_label

        app_key = self.app_key

        auto_publish = self.auto_publish

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        external_audio_url = self.external_audio_url

        external_id = self.external_id

        external_m3u8_url = self.external_m3u8_url

        external_video_url = self.external_video_url

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legacy_id = self.legacy_id

        outline_button_title = self.outline_button_title

        outline_button_url = self.outline_button_url

        podcast_guid = self.podcast_guid

        position: int | None | Unset
        if isinstance(self.position, Unset):
            position = UNSET
        else:
            position = self.position

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        scriptures: list[str] | Unset = UNSET
        if not isinstance(self.scriptures, Unset):
            scriptures = self.scriptures

        short_code = self.short_code

        slug = self.slug

        speaker = self.speaker

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        subtitle = self.subtitle

        summary = self.summary

        summary_text = self.summary_text

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        title = self.title

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        uses_live_vod = self.uses_live_vod

        web_video_button_title = self.web_video_button_title

        web_video_button_url = self.web_video_button_url

        website_button_title = self.website_button_title

        website_button_url = self.website_button_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if additional_label is not UNSET:
            field_dict["additional_label"] = additional_label
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if auto_publish is not UNSET:
            field_dict["auto_publish"] = auto_publish
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if date is not UNSET:
            field_dict["date"] = date
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if external_audio_url is not UNSET:
            field_dict["external_audio_url"] = external_audio_url
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if external_m3u8_url is not UNSET:
            field_dict["external_m3u8_url"] = external_m3u8_url
        if external_video_url is not UNSET:
            field_dict["external_video_url"] = external_video_url
        if id is not UNSET:
            field_dict["id"] = id
        if legacy_id is not UNSET:
            field_dict["legacy_id"] = legacy_id
        if outline_button_title is not UNSET:
            field_dict["outline_button_title"] = outline_button_title
        if outline_button_url is not UNSET:
            field_dict["outline_button_url"] = outline_button_url
        if podcast_guid is not UNSET:
            field_dict["podcast_guid"] = podcast_guid
        if position is not UNSET:
            field_dict["position"] = position
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if scriptures is not UNSET:
            field_dict["scriptures"] = scriptures
        if short_code is not UNSET:
            field_dict["short_code"] = short_code
        if slug is not UNSET:
            field_dict["slug"] = slug
        if speaker is not UNSET:
            field_dict["speaker"] = speaker
        if status is not UNSET:
            field_dict["status"] = status
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if summary is not UNSET:
            field_dict["summary"] = summary
        if summary_text is not UNSET:
            field_dict["summary_text"] = summary_text
        if tags is not UNSET:
            field_dict["tags"] = tags
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if uses_live_vod is not UNSET:
            field_dict["uses_live_vod"] = uses_live_vod
        if web_video_button_title is not UNSET:
            field_dict["web_video_button_title"] = web_video_button_title
        if web_video_button_url is not UNSET:
            field_dict["web_video_button_url"] = web_video_button_url
        if website_button_title is not UNSET:
            field_dict["website_button_title"] = website_button_title
        if website_button_url is not UNSET:
            field_dict["website_button_url"] = website_button_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_item_embedded import MediaItemEmbedded
        from ..models.media_item_links import MediaItemLinks

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: MediaItemEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = MediaItemEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: MediaItemLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = MediaItemLinks.from_dict(_field_links)

        additional_label = d.pop("additional_label", UNSET)

        app_key = d.pop("app_key", UNSET)

        auto_publish = d.pop("auto_publish", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _date = d.pop("date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date, Unset):
            date = UNSET
        else:
            date = isoparse(_date)

        _deleted_at = d.pop("deleted_at", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = isoparse(_deleted_at)

        external_audio_url = d.pop("external_audio_url", UNSET)

        external_id = d.pop("external_id", UNSET)

        external_m3u8_url = d.pop("external_m3u8_url", UNSET)

        external_video_url = d.pop("external_video_url", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        legacy_id = d.pop("legacy_id", UNSET)

        outline_button_title = d.pop("outline_button_title", UNSET)

        outline_button_url = d.pop("outline_button_url", UNSET)

        podcast_guid = d.pop("podcast_guid", UNSET)

        def _parse_position(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        position = _parse_position(d.pop("position", UNSET))

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        scriptures = cast(list[str], d.pop("scriptures", UNSET))

        short_code = d.pop("short_code", UNSET)

        slug = d.pop("slug", UNSET)

        speaker = d.pop("speaker", UNSET)

        _status = d.pop("status", UNSET)
        status: MediaItemStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_media_item_status(_status)

        subtitle = d.pop("subtitle", UNSET)

        summary = d.pop("summary", UNSET)

        summary_text = d.pop("summary_text", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        title = d.pop("title", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        uses_live_vod = d.pop("uses_live_vod", UNSET)

        web_video_button_title = d.pop("web_video_button_title", UNSET)

        web_video_button_url = d.pop("web_video_button_url", UNSET)

        website_button_title = d.pop("website_button_title", UNSET)

        website_button_url = d.pop("website_button_url", UNSET)

        media_item = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            additional_label=additional_label,
            app_key=app_key,
            auto_publish=auto_publish,
            created_at=created_at,
            date=date,
            deleted_at=deleted_at,
            external_audio_url=external_audio_url,
            external_id=external_id,
            external_m3u8_url=external_m3u8_url,
            external_video_url=external_video_url,
            id=id,
            legacy_id=legacy_id,
            outline_button_title=outline_button_title,
            outline_button_url=outline_button_url,
            podcast_guid=podcast_guid,
            position=position,
            published_at=published_at,
            scriptures=scriptures,
            short_code=short_code,
            slug=slug,
            speaker=speaker,
            status=status,
            subtitle=subtitle,
            summary=summary,
            summary_text=summary_text,
            tags=tags,
            title=title,
            updated_at=updated_at,
            uses_live_vod=uses_live_vod,
            web_video_button_title=web_video_button_title,
            web_video_button_url=web_video_button_url,
            website_button_title=website_button_title,
            website_button_url=website_button_url,
        )

        media_item.additional_properties = d
        return media_item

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

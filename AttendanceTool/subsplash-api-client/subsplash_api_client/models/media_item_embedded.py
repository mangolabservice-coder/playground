from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_item_embedded_audio import MediaItemEmbeddedAudio
    from ..models.media_item_embedded_auto_publish_user import MediaItemEmbeddedAutoPublishUser
    from ..models.media_item_embedded_broadcast import MediaItemEmbeddedBroadcast
    from ..models.media_item_embedded_created_by_user import MediaItemEmbeddedCreatedByUser
    from ..models.media_item_embedded_document import MediaItemEmbeddedDocument
    from ..models.media_item_embedded_images_item import MediaItemEmbeddedImagesItem
    from ..models.media_item_embedded_live_template import MediaItemEmbeddedLiveTemplate
    from ..models.media_item_embedded_notification import MediaItemEmbeddedNotification
    from ..models.media_item_embedded_restriction import MediaItemEmbeddedRestriction
    from ..models.media_item_embedded_video import MediaItemEmbeddedVideo
    from ..models.media_series import MediaSeries
    from ..models.player_prompt import PlayerPrompt


T = TypeVar("T", bound="MediaItemEmbedded")


@_attrs_define
class MediaItemEmbedded:
    """
    Attributes:
        audio (MediaItemEmbeddedAudio | Unset):
        auto_publish_user (MediaItemEmbeddedAutoPublishUser | Unset):
        broadcast (MediaItemEmbeddedBroadcast | Unset): The linked Broadcast resource. When creating a new MediaItem,
            you can include the Broadcast resource to be created as well. When updating a MediaItem, you can include the
            Broadcast resource to be updated, but cannot create a new Broadcast or delete a Broadcast.
        created_by_user (MediaItemEmbeddedCreatedByUser | Unset): The user who created the resource.
        document (MediaItemEmbeddedDocument | Unset):
        images (list[MediaItemEmbeddedImagesItem] | Unset):
        live_template (MediaItemEmbeddedLiveTemplate | Unset): The linked LiveTemplate resource. When creating a media
            item, it's possible to pass a LiveTemplate ID to reference the LiveTemplate
            that was used to create this media item.
            See <https://api.docs.subsplash.net/live/#tag/LiveTemplate>
        media_series (MediaSeries | Unset): The Media Series type is used to contain a collection of Media Items.
        notification (MediaItemEmbeddedNotification | Unset): Integrated push notification for live stream.
        player_prompts (list[PlayerPrompt] | Unset):
        restriction (MediaItemEmbeddedRestriction | Unset):
        video (MediaItemEmbeddedVideo | Unset):
    """

    audio: MediaItemEmbeddedAudio | Unset = UNSET
    auto_publish_user: MediaItemEmbeddedAutoPublishUser | Unset = UNSET
    broadcast: MediaItemEmbeddedBroadcast | Unset = UNSET
    created_by_user: MediaItemEmbeddedCreatedByUser | Unset = UNSET
    document: MediaItemEmbeddedDocument | Unset = UNSET
    images: list[MediaItemEmbeddedImagesItem] | Unset = UNSET
    live_template: MediaItemEmbeddedLiveTemplate | Unset = UNSET
    media_series: MediaSeries | Unset = UNSET
    notification: MediaItemEmbeddedNotification | Unset = UNSET
    player_prompts: list[PlayerPrompt] | Unset = UNSET
    restriction: MediaItemEmbeddedRestriction | Unset = UNSET
    video: MediaItemEmbeddedVideo | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.to_dict()

        auto_publish_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_publish_user, Unset):
            auto_publish_user = self.auto_publish_user.to_dict()

        broadcast: dict[str, Any] | Unset = UNSET
        if not isinstance(self.broadcast, Unset):
            broadcast = self.broadcast.to_dict()

        created_by_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by_user, Unset):
            created_by_user = self.created_by_user.to_dict()

        document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        images: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = []
            for images_item_data in self.images:
                images_item = images_item_data.to_dict()
                images.append(images_item)

        live_template: dict[str, Any] | Unset = UNSET
        if not isinstance(self.live_template, Unset):
            live_template = self.live_template.to_dict()

        media_series: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media_series, Unset):
            media_series = self.media_series.to_dict()

        notification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notification, Unset):
            notification = self.notification.to_dict()

        player_prompts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.player_prompts, Unset):
            player_prompts = []
            for player_prompts_item_data in self.player_prompts:
                player_prompts_item = player_prompts_item_data.to_dict()
                player_prompts.append(player_prompts_item)

        restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restriction, Unset):
            restriction = self.restriction.to_dict()

        video: dict[str, Any] | Unset = UNSET
        if not isinstance(self.video, Unset):
            video = self.video.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio is not UNSET:
            field_dict["audio"] = audio
        if auto_publish_user is not UNSET:
            field_dict["auto-publish-user"] = auto_publish_user
        if broadcast is not UNSET:
            field_dict["broadcast"] = broadcast
        if created_by_user is not UNSET:
            field_dict["created-by-user"] = created_by_user
        if document is not UNSET:
            field_dict["document"] = document
        if images is not UNSET:
            field_dict["images"] = images
        if live_template is not UNSET:
            field_dict["live-template"] = live_template
        if media_series is not UNSET:
            field_dict["media-series"] = media_series
        if notification is not UNSET:
            field_dict["notification"] = notification
        if player_prompts is not UNSET:
            field_dict["player-prompts"] = player_prompts
        if restriction is not UNSET:
            field_dict["restriction"] = restriction
        if video is not UNSET:
            field_dict["video"] = video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_item_embedded_audio import MediaItemEmbeddedAudio
        from ..models.media_item_embedded_auto_publish_user import MediaItemEmbeddedAutoPublishUser
        from ..models.media_item_embedded_broadcast import MediaItemEmbeddedBroadcast
        from ..models.media_item_embedded_created_by_user import MediaItemEmbeddedCreatedByUser
        from ..models.media_item_embedded_document import MediaItemEmbeddedDocument
        from ..models.media_item_embedded_images_item import MediaItemEmbeddedImagesItem
        from ..models.media_item_embedded_live_template import MediaItemEmbeddedLiveTemplate
        from ..models.media_item_embedded_notification import MediaItemEmbeddedNotification
        from ..models.media_item_embedded_restriction import MediaItemEmbeddedRestriction
        from ..models.media_item_embedded_video import MediaItemEmbeddedVideo
        from ..models.media_series import MediaSeries
        from ..models.player_prompt import PlayerPrompt

        d = dict(src_dict)
        _audio = d.pop("audio", UNSET)
        audio: MediaItemEmbeddedAudio | Unset
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = MediaItemEmbeddedAudio.from_dict(_audio)

        _auto_publish_user = d.pop("auto-publish-user", UNSET)
        auto_publish_user: MediaItemEmbeddedAutoPublishUser | Unset
        if isinstance(_auto_publish_user, Unset):
            auto_publish_user = UNSET
        else:
            auto_publish_user = MediaItemEmbeddedAutoPublishUser.from_dict(_auto_publish_user)

        _broadcast = d.pop("broadcast", UNSET)
        broadcast: MediaItemEmbeddedBroadcast | Unset
        if isinstance(_broadcast, Unset):
            broadcast = UNSET
        else:
            broadcast = MediaItemEmbeddedBroadcast.from_dict(_broadcast)

        _created_by_user = d.pop("created-by-user", UNSET)
        created_by_user: MediaItemEmbeddedCreatedByUser | Unset
        if isinstance(_created_by_user, Unset):
            created_by_user = UNSET
        else:
            created_by_user = MediaItemEmbeddedCreatedByUser.from_dict(_created_by_user)

        _document = d.pop("document", UNSET)
        document: MediaItemEmbeddedDocument | Unset
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = MediaItemEmbeddedDocument.from_dict(_document)

        _images = d.pop("images", UNSET)
        images: list[MediaItemEmbeddedImagesItem] | Unset = UNSET
        if _images is not UNSET:
            images = []
            for images_item_data in _images:
                images_item = MediaItemEmbeddedImagesItem.from_dict(images_item_data)

                images.append(images_item)

        _live_template = d.pop("live-template", UNSET)
        live_template: MediaItemEmbeddedLiveTemplate | Unset
        if isinstance(_live_template, Unset):
            live_template = UNSET
        else:
            live_template = MediaItemEmbeddedLiveTemplate.from_dict(_live_template)

        _media_series = d.pop("media-series", UNSET)
        media_series: MediaSeries | Unset
        if isinstance(_media_series, Unset):
            media_series = UNSET
        else:
            media_series = MediaSeries.from_dict(_media_series)

        _notification = d.pop("notification", UNSET)
        notification: MediaItemEmbeddedNotification | Unset
        if isinstance(_notification, Unset):
            notification = UNSET
        else:
            notification = MediaItemEmbeddedNotification.from_dict(_notification)

        _player_prompts = d.pop("player-prompts", UNSET)
        player_prompts: list[PlayerPrompt] | Unset = UNSET
        if _player_prompts is not UNSET:
            player_prompts = []
            for player_prompts_item_data in _player_prompts:
                player_prompts_item = PlayerPrompt.from_dict(player_prompts_item_data)

                player_prompts.append(player_prompts_item)

        _restriction = d.pop("restriction", UNSET)
        restriction: MediaItemEmbeddedRestriction | Unset
        if isinstance(_restriction, Unset):
            restriction = UNSET
        else:
            restriction = MediaItemEmbeddedRestriction.from_dict(_restriction)

        _video = d.pop("video", UNSET)
        video: MediaItemEmbeddedVideo | Unset
        if isinstance(_video, Unset):
            video = UNSET
        else:
            video = MediaItemEmbeddedVideo.from_dict(_video)

        media_item_embedded = cls(
            audio=audio,
            auto_publish_user=auto_publish_user,
            broadcast=broadcast,
            created_by_user=created_by_user,
            document=document,
            images=images,
            live_template=live_template,
            media_series=media_series,
            notification=notification,
            player_prompts=player_prompts,
            restriction=restriction,
            video=video,
        )

        media_item_embedded.additional_properties = d
        return media_item_embedded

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

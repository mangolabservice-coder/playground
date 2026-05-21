from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_series_embedded_images_item import MediaSeriesEmbeddedImagesItem
    from ..models.media_series_end_user_access_role import MediaSeriesEndUserAccessRole


T = TypeVar("T", bound="MediaSeriesEmbedded")


@_attrs_define
class MediaSeriesEmbedded:
    """
    Attributes:
        images (list[MediaSeriesEmbeddedImagesItem] | Unset):
        media_series_end_user_access_roles (list[MediaSeriesEndUserAccessRole] | Unset):
    """

    images: list[MediaSeriesEmbeddedImagesItem] | Unset = UNSET
    media_series_end_user_access_roles: list[MediaSeriesEndUserAccessRole] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        images: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = []
            for images_item_data in self.images:
                images_item = images_item_data.to_dict()
                images.append(images_item)

        media_series_end_user_access_roles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.media_series_end_user_access_roles, Unset):
            media_series_end_user_access_roles = []
            for media_series_end_user_access_roles_item_data in self.media_series_end_user_access_roles:
                media_series_end_user_access_roles_item = media_series_end_user_access_roles_item_data.to_dict()
                media_series_end_user_access_roles.append(media_series_end_user_access_roles_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if images is not UNSET:
            field_dict["images"] = images
        if media_series_end_user_access_roles is not UNSET:
            field_dict["media-series-end-user-access-roles"] = media_series_end_user_access_roles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_series_embedded_images_item import MediaSeriesEmbeddedImagesItem
        from ..models.media_series_end_user_access_role import MediaSeriesEndUserAccessRole

        d = dict(src_dict)
        _images = d.pop("images", UNSET)
        images: list[MediaSeriesEmbeddedImagesItem] | Unset = UNSET
        if _images is not UNSET:
            images = []
            for images_item_data in _images:
                images_item = MediaSeriesEmbeddedImagesItem.from_dict(images_item_data)

                images.append(images_item)

        _media_series_end_user_access_roles = d.pop("media-series-end-user-access-roles", UNSET)
        media_series_end_user_access_roles: list[MediaSeriesEndUserAccessRole] | Unset = UNSET
        if _media_series_end_user_access_roles is not UNSET:
            media_series_end_user_access_roles = []
            for media_series_end_user_access_roles_item_data in _media_series_end_user_access_roles:
                media_series_end_user_access_roles_item = MediaSeriesEndUserAccessRole.from_dict(
                    media_series_end_user_access_roles_item_data
                )

                media_series_end_user_access_roles.append(media_series_end_user_access_roles_item)

        media_series_embedded = cls(
            images=images,
            media_series_end_user_access_roles=media_series_end_user_access_roles,
        )

        media_series_embedded.additional_properties = d
        return media_series_embedded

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

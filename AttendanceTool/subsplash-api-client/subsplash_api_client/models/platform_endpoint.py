from __future__ import annotations

import datetime
from collections.abc import Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.platform_endpoint_platform import PlatformEndpointPlatform, check_platform_endpoint_platform
from ..types import UNSET, File, FileTypes, Unset

if TYPE_CHECKING:
    from ..models.platform_endpoint_embedded import PlatformEndpointEmbedded
    from ..models.self_link_public import SelfLinkPublic


T = TypeVar("T", bound="PlatformEndpoint")


@_attrs_define
class PlatformEndpoint:
    """A Platform Endpoint represents the device end of a communication channel used for push notifications.

    Attributes:
        field_embedded (PlatformEndpointEmbedded | Unset): Embedded properties of Platform Endpoint.
        field_links (SelfLinkPublic | Unset):
        app_install_id (File | Unset): Unique ID of an app install. Required if `legacy_app_install_id` is not provided
        app_key (str | Unset):
        aws_sns_endpoint_arn (str | Unset): Platform Endpoint Amazon Resource Name.
        created_at (datetime.datetime | Unset): Moment when the platform endpoint was created.
        deleted_at (datetime.datetime | Unset): Moment when the platform endpoint was deleted.
        id (UUID | Unset): The unique identifier of the platform endpoint
        legacy_app_install_id (int | Unset): Unique ID of an app install (legacy). Required if `app_install_id` is not
            provided
        platform (PlatformEndpointPlatform | Unset):
        token (str | Unset): Unique token assigned to the device after it registers with its corresponding push
            notification service (APNS, GCM, or FCM).
        updated_at (datetime.datetime | Unset): Moment when the platform endpoint was last changed.
    """

    field_embedded: PlatformEndpointEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    app_install_id: File | Unset = UNSET
    app_key: str | Unset = UNSET
    aws_sns_endpoint_arn: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    legacy_app_install_id: int | Unset = UNSET
    platform: PlatformEndpointPlatform | Unset = UNSET
    token: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        app_install_id: FileTypes | Unset = UNSET
        if not isinstance(self.app_install_id, Unset):
            app_install_id = self.app_install_id.to_tuple()

        app_key = self.app_key

        aws_sns_endpoint_arn = self.aws_sns_endpoint_arn

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legacy_app_install_id = self.legacy_app_install_id

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform

        token = self.token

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
        if app_install_id is not UNSET:
            field_dict["app_install_id"] = app_install_id
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if aws_sns_endpoint_arn is not UNSET:
            field_dict["aws_sns_endpoint_arn"] = aws_sns_endpoint_arn
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if id is not UNSET:
            field_dict["id"] = id
        if legacy_app_install_id is not UNSET:
            field_dict["legacy_app_install_id"] = legacy_app_install_id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if token is not UNSET:
            field_dict["token"] = token
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.platform_endpoint_embedded import PlatformEndpointEmbedded
        from ..models.self_link_public import SelfLinkPublic

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: PlatformEndpointEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = PlatformEndpointEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        _app_install_id = d.pop("app_install_id", UNSET)
        app_install_id: File | Unset
        if isinstance(_app_install_id, Unset):
            app_install_id = UNSET
        else:
            app_install_id = File(payload=BytesIO(_app_install_id))

        app_key = d.pop("app_key", UNSET)

        aws_sns_endpoint_arn = d.pop("aws_sns_endpoint_arn", UNSET)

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

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        legacy_app_install_id = d.pop("legacy_app_install_id", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: PlatformEndpointPlatform | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = check_platform_endpoint_platform(_platform)

        token = d.pop("token", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        platform_endpoint = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_install_id=app_install_id,
            app_key=app_key,
            aws_sns_endpoint_arn=aws_sns_endpoint_arn,
            created_at=created_at,
            deleted_at=deleted_at,
            id=id,
            legacy_app_install_id=legacy_app_install_id,
            platform=platform,
            token=token,
            updated_at=updated_at,
        )

        platform_endpoint.additional_properties = d
        return platform_endpoint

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

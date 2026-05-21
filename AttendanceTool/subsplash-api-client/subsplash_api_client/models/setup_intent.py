from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.setup_intent_embedded import SetupIntentEmbedded


T = TypeVar("T", bound="SetupIntent")


@_attrs_define
class SetupIntent:
    """This is the response body when creating a Setup Intent

    Attributes:
        field_embedded (SetupIntentEmbedded):
        app_key (str):  Example: CHURCH.
        client_secret (str | Unset):  Example: seti_1M1hkgCyNv84EeVk75UONG4n_secret_MlE1DP1lqWwBKNxrIFdYlgBH9tNKQOc.
        created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
        id (str | Unset):  Example: seti_1M1hkgCyNv84EeVk75UONG4n.
        links (Links | Unset):
        verification_token (str | Unset): The captcha verification token for the Setup Intent. Required for guest users;
            omit for authenticated users.
    """

    field_embedded: SetupIntentEmbedded
    app_key: str
    client_secret: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    id: str | Unset = UNSET
    links: Links | Unset = UNSET
    verification_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded = self.field_embedded.to_dict()

        app_key = self.app_key

        client_secret = self.client_secret

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        id = self.id

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()

        verification_token = self.verification_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_embedded": field_embedded,
                "app_key": app_key,
            }
        )
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if links is not UNSET:
            field_dict["links"] = links
        if verification_token is not UNSET:
            field_dict["verification_token"] = verification_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.setup_intent_embedded import SetupIntentEmbedded

        d = dict(src_dict)
        field_embedded = SetupIntentEmbedded.from_dict(d.pop("_embedded"))

        app_key = d.pop("app_key")

        client_secret = d.pop("client_secret", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        id = d.pop("id", UNSET)

        _links = d.pop("links", UNSET)
        links: Links | Unset
        if isinstance(_links, Unset):
            links = UNSET
        else:
            links = Links.from_dict(_links)

        verification_token = d.pop("verification_token", UNSET)

        setup_intent = cls(
            field_embedded=field_embedded,
            app_key=app_key,
            client_secret=client_secret,
            created_at=created_at,
            id=id,
            links=links,
            verification_token=verification_token,
        )

        setup_intent.additional_properties = d
        return setup_intent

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

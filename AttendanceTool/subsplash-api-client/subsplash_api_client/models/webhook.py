from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links


T = TypeVar("T", bound="Webhook")


@_attrs_define
class Webhook:
    """A Webhook represents an endpoint that receives messages corresponding to
    one or more Events.

        Attributes:
            endpoint_url (str): The https endpoint to subscribe.
            events (list[str]): The events for which the endpoint should be sent messages. Each value
                must correspond to the `name` of an [Event](#tag/Event).
                 Example: ['profile.create', 'profile.update'].
            org_key (str): ID of the organization to which the resource belongs.
            field_links (Links | Unset):
            created_at (datetime.datetime | Unset): Moment when the resource was created.
            enabled (bool | Unset): Whether messages should be sent to the endpoint. To set this to `true`,
                a valid `endpoint_url` and at least one event must be set.
                 Default: False.
            id (UUID | Unset): Unique identifier for the resource.
            secret (str | Unset): Secret used to sign webhook.
                TODO: link to docs for verifying messages.
            updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    endpoint_url: str
    events: list[str]
    org_key: str
    field_links: Links | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    enabled: bool | Unset = False
    id: UUID | Unset = UNSET
    secret: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        endpoint_url = self.endpoint_url

        events = self.events

        org_key = self.org_key

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        enabled = self.enabled

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        secret = self.secret

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "endpoint_url": endpoint_url,
                "events": events,
                "org_key": org_key,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if id is not UNSET:
            field_dict["id"] = id
        if secret is not UNSET:
            field_dict["secret"] = secret
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links

        d = dict(src_dict)
        endpoint_url = d.pop("endpoint_url")

        events = cast(list[str], d.pop("events"))

        org_key = d.pop("org_key")

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        enabled = d.pop("enabled", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        secret = d.pop("secret", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        webhook = cls(
            endpoint_url=endpoint_url,
            events=events,
            org_key=org_key,
            field_links=field_links,
            created_at=created_at,
            enabled=enabled,
            id=id,
            secret=secret,
            updated_at=updated_at,
        )

        webhook.additional_properties = d
        return webhook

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

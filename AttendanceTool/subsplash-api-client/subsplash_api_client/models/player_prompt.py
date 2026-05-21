from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.player_prompt_type import PlayerPromptType, check_player_prompt_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.player_prompt_embedded import PlayerPromptEmbedded
    from ..models.player_prompt_giving import PlayerPromptGiving


T = TypeVar("T", bound="PlayerPrompt")


@_attrs_define
class PlayerPrompt:
    """
    Attributes:
        type_ (PlayerPromptType): The type of prompt. Only 'give' is supported at the moment.
        field_embedded (PlayerPromptEmbedded | Unset):
        field_links (Links | Unset):
        app_key (str | Unset): Six character app code.
        body (str | Unset): Body of message.
        created_at (datetime.datetime | Unset): Moment when the resource was created.
        default (bool | Unset): Whether or not this is a default or template resource. Only one default resource allowed
            per type and app_key. Default resources alow for clients to save defaults for a given resource, that can be
            recalled later to auto-fill fields for new resources.
        display_duration_secs (int | Unset): The number of seconds a prompt should be shown for, before being hidden.
             Default: 30.
        giving (PlayerPromptGiving | Unset): The settings for a prompt with type set to 'give'. Not present for other
            types.
        id (UUID | Unset): Unique identifier for the resource.
        title (str | Unset): Title of message.
        trigger_time (int | Unset): The number of seconds into media at which the prompt should be shown.
        updated_at (datetime.datetime | Unset): Moment when the resource was updated.
    """

    type_: PlayerPromptType
    field_embedded: PlayerPromptEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    app_key: str | Unset = UNSET
    body: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    default: bool | Unset = UNSET
    display_duration_secs: int | Unset = 30
    giving: PlayerPromptGiving | Unset = UNSET
    id: UUID | Unset = UNSET
    title: str | Unset = UNSET
    trigger_time: int | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        app_key = self.app_key

        body = self.body

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        default = self.default

        display_duration_secs = self.display_duration_secs

        giving: dict[str, Any] | Unset = UNSET
        if not isinstance(self.giving, Unset):
            giving = self.giving.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title = self.title

        trigger_time = self.trigger_time

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if app_key is not UNSET:
            field_dict["app_key"] = app_key
        if body is not UNSET:
            field_dict["body"] = body
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if default is not UNSET:
            field_dict["default"] = default
        if display_duration_secs is not UNSET:
            field_dict["display_duration_secs"] = display_duration_secs
        if giving is not UNSET:
            field_dict["giving"] = giving
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if trigger_time is not UNSET:
            field_dict["trigger_time"] = trigger_time
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.player_prompt_embedded import PlayerPromptEmbedded
        from ..models.player_prompt_giving import PlayerPromptGiving

        d = dict(src_dict)
        type_ = check_player_prompt_type(d.pop("type"))

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: PlayerPromptEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = PlayerPromptEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        body = d.pop("body", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        default = d.pop("default", UNSET)

        display_duration_secs = d.pop("display_duration_secs", UNSET)

        _giving = d.pop("giving", UNSET)
        giving: PlayerPromptGiving | Unset
        if isinstance(_giving, Unset):
            giving = UNSET
        else:
            giving = PlayerPromptGiving.from_dict(_giving)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        title = d.pop("title", UNSET)

        trigger_time = d.pop("trigger_time", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        player_prompt = cls(
            type_=type_,
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            body=body,
            created_at=created_at,
            default=default,
            display_duration_secs=display_duration_secs,
            giving=giving,
            id=id,
            title=title,
            trigger_time=trigger_time,
            updated_at=updated_at,
        )

        player_prompt.additional_properties = d
        return player_prompt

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

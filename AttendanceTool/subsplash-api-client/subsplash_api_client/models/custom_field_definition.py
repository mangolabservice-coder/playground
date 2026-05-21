from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.custom_field_definition_status import CustomFieldDefinitionStatus, check_custom_field_definition_status
from ..models.custom_field_definition_type import CustomFieldDefinitionType, check_custom_field_definition_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_field_definition_choices_item import CustomFieldDefinitionChoicesItem
    from ..models.links import Links
    from ..models.updated_by_user import UpdatedByUser


T = TypeVar("T", bound="CustomFieldDefinition")


@_attrs_define
class CustomFieldDefinition:
    """A CustomFieldDefinition is a resource that represents a custom field that can be attached to a Profile. The data in
    this resource is completely owned by the client/organization, and edits are allowed by admins of the org.

        Attributes:
            name (str): The name of the custom field.
            org_key (str): The identifier for the owning organization.
            type_ (CustomFieldDefinitionType): The type of the custom field. New types may be added without being considered
                a breaking change.
            field_links (Links | Unset):
            archived_at (datetime.datetime | Unset): Moment when the resource was archived.
            choices (list[CustomFieldDefinitionChoicesItem] | Unset): The choices available for the custom field. Only
                compatible with
                types `dropdown` and `checkbox`. The order of the choices in the
                array will be preserved when fetched, and each `name` must be
                unique.
            created_at (datetime.datetime | Unset): Moment when the resource was created.
            id (UUID | Unset): Unique identifier for the resource.
            position (int | Unset): The position of the custom field in relation to others for the org.
            revision_id (str | Unset): An opaque revision identifier that's server generated to track
                revisions to the field schema. This value will automatically change
                every time an update to the field schema is made. This value must be
                passed by clients when creating/updating a Field resource.
            status (CustomFieldDefinitionStatus | Unset): The status of the custom field.
            updated_at (datetime.datetime | Unset): Moment when the resource was updated most recently.
            updated_by_user (UpdatedByUser | Unset): Information about the type and UUID of the entity performing the
                update. Note that only a service can set this data directly on a request.
                Otherwise, this data is derived from token claims.
    """

    name: str
    org_key: str
    type_: CustomFieldDefinitionType
    field_links: Links | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    choices: list[CustomFieldDefinitionChoicesItem] | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    position: int | Unset = UNSET
    revision_id: str | Unset = UNSET
    status: CustomFieldDefinitionStatus | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    updated_by_user: UpdatedByUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        org_key = self.org_key

        type_: str = self.type_

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        archived_at: str | Unset = UNSET
        if not isinstance(self.archived_at, Unset):
            archived_at = self.archived_at.isoformat()

        choices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.choices, Unset):
            choices = []
            for choices_item_data in self.choices:
                choices_item = choices_item_data.to_dict()
                choices.append(choices_item)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        position = self.position

        revision_id = self.revision_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        updated_by_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.updated_by_user, Unset):
            updated_by_user = self.updated_by_user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "org_key": org_key,
                "type": type_,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if choices is not UNSET:
            field_dict["choices"] = choices
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if position is not UNSET:
            field_dict["position"] = position
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_definition_choices_item import CustomFieldDefinitionChoicesItem
        from ..models.links import Links
        from ..models.updated_by_user import UpdatedByUser

        d = dict(src_dict)
        name = d.pop("name")

        org_key = d.pop("org_key")

        type_ = check_custom_field_definition_type(d.pop("type"))

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _archived_at = d.pop("archived_at", UNSET)
        archived_at: datetime.datetime | Unset
        if isinstance(_archived_at, Unset):
            archived_at = UNSET
        else:
            archived_at = isoparse(_archived_at)

        _choices = d.pop("choices", UNSET)
        choices: list[CustomFieldDefinitionChoicesItem] | Unset = UNSET
        if _choices is not UNSET:
            choices = []
            for choices_item_data in _choices:
                choices_item = CustomFieldDefinitionChoicesItem.from_dict(choices_item_data)

                choices.append(choices_item)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        position = d.pop("position", UNSET)

        revision_id = d.pop("revision_id", UNSET)

        _status = d.pop("status", UNSET)
        status: CustomFieldDefinitionStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_custom_field_definition_status(_status)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _updated_by_user = d.pop("updated_by_user", UNSET)
        updated_by_user: UpdatedByUser | Unset
        if isinstance(_updated_by_user, Unset):
            updated_by_user = UNSET
        else:
            updated_by_user = UpdatedByUser.from_dict(_updated_by_user)

        custom_field_definition = cls(
            name=name,
            org_key=org_key,
            type_=type_,
            field_links=field_links,
            archived_at=archived_at,
            choices=choices,
            created_at=created_at,
            id=id,
            position=position,
            revision_id=revision_id,
            status=status,
            updated_at=updated_at,
            updated_by_user=updated_by_user,
        )

        custom_field_definition.additional_properties = d
        return custom_field_definition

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

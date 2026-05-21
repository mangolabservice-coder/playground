from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.household_status import HouseholdStatus, check_household_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.household_embedded import HouseholdEmbedded
    from ..models.household_fluro_data import HouseholdFluroData
    from ..models.links import Links


T = TypeVar("T", bound="Household")


@_attrs_define
class Household:
    """The Household is a resource that represents an organization's view of a set of Profiles that represent a family. The
    data in this resource is completely owned by the client/organization, and edits are allowed by admins of the org.

        Attributes:
            name (str): The first name of the household.
            org_key (str): The identifier for the owning organization.
            field_embedded (HouseholdEmbedded | Unset): Embedded resources.
            field_links (Links | Unset):
            created_at (datetime.datetime | Unset): Moment when the resource was created.
            deleted (bool | Unset):  Default: False.
            external_id (str | Unset): A free form string field that allows for clients to reference a household in any
                arbitrary external system by that system's unique identifier. This field cannot be edited by the client and is
                unique among non-deleted households within an Org.
            family_id (str | Unset): The fluro family object id.
            fluro_data (HouseholdFluroData | Unset): a hidden field used for additional fluro data included in this group
            id (UUID | Unset): Unique identifier for the resource.
            primary_email (str | Unset): The primary email address of the household.
            primary_phone (str | Unset): An unformatted phone number. Follows the
                [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits for a complete
                international phone number. Example: 2538081983.
            status (HouseholdStatus | Unset): The household's current status.
                - active = Household is actively being used.
                - archived = Household is not yet deleted so it is still accessible by users when specifically requested.
                - draft = Household is hidden
            updated_at (datetime.datetime | Unset): Moment when the resource was updated most recently.
    """

    name: str
    org_key: str
    field_embedded: HouseholdEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted: bool | Unset = False
    external_id: str | Unset = UNSET
    family_id: str | Unset = UNSET
    fluro_data: HouseholdFluroData | Unset = UNSET
    id: UUID | Unset = UNSET
    primary_email: str | Unset = UNSET
    primary_phone: str | Unset = UNSET
    status: HouseholdStatus | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        org_key = self.org_key

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted = self.deleted

        external_id = self.external_id

        family_id = self.family_id

        fluro_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fluro_data, Unset):
            fluro_data = self.fluro_data.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        primary_email = self.primary_email

        primary_phone = self.primary_phone

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "org_key": org_key,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if family_id is not UNSET:
            field_dict["family_id"] = family_id
        if fluro_data is not UNSET:
            field_dict["fluro_data"] = fluro_data
        if id is not UNSET:
            field_dict["id"] = id
        if primary_email is not UNSET:
            field_dict["primary_email"] = primary_email
        if primary_phone is not UNSET:
            field_dict["primary_phone"] = primary_phone
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.household_embedded import HouseholdEmbedded
        from ..models.household_fluro_data import HouseholdFluroData
        from ..models.links import Links

        d = dict(src_dict)
        name = d.pop("name")

        org_key = d.pop("org_key")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: HouseholdEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = HouseholdEmbedded.from_dict(_field_embedded)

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

        deleted = d.pop("deleted", UNSET)

        external_id = d.pop("external_id", UNSET)

        family_id = d.pop("family_id", UNSET)

        _fluro_data = d.pop("fluro_data", UNSET)
        fluro_data: HouseholdFluroData | Unset
        if isinstance(_fluro_data, Unset):
            fluro_data = UNSET
        else:
            fluro_data = HouseholdFluroData.from_dict(_fluro_data)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        primary_email = d.pop("primary_email", UNSET)

        primary_phone = d.pop("primary_phone", UNSET)

        _status = d.pop("status", UNSET)
        status: HouseholdStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_household_status(_status)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        household = cls(
            name=name,
            org_key=org_key,
            field_embedded=field_embedded,
            field_links=field_links,
            created_at=created_at,
            deleted=deleted,
            external_id=external_id,
            family_id=family_id,
            fluro_data=fluro_data,
            id=id,
            primary_email=primary_email,
            primary_phone=primary_phone,
            status=status,
            updated_at=updated_at,
        )

        household.additional_properties = d
        return household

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_embedded import AddressEmbedded
    from ..models.self_link_public import SelfLinkPublic


T = TypeVar("T", bound="Address")


@_attrs_define
class Address:
    """
    Attributes:
        field_embedded (AddressEmbedded | Unset): Embeded properties of the address
        field_links (SelfLinkPublic | Unset):
        app_key (str | Unset): Six character app code
        city (str | Unset): The city in which the address is located
        country (str | Unset): The country in which the address is located
        created_at (datetime.datetime | Unset): Moment when the address was created
        deleted_at (datetime.datetime | Unset): Moment when the address was deleted
        id (UUID | Unset): Unique identifier of address object
        latitude (float | Unset): The latitude of the address
        longitude (float | Unset): The longitude of the address
        postal_code (str | Unset): The postal code in which the address is located
        state (str | Unset): The state in which the adress is located
        street (str | Unset): The street name of the address
        updated_at (datetime.datetime | Unset): Moment when the address was updated
    """

    field_embedded: AddressEmbedded | Unset = UNSET
    field_links: SelfLinkPublic | Unset = UNSET
    app_key: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    id: UUID | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    postal_code: str | Unset = UNSET
    state: str | Unset = UNSET
    street: str | Unset = UNSET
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

        city = self.city

        country = self.country

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        latitude = self.latitude

        longitude = self.longitude

        postal_code = self.postal_code

        state = self.state

        street = self.street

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
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if id is not UNSET:
            field_dict["id"] = id
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if state is not UNSET:
            field_dict["state"] = state
        if street is not UNSET:
            field_dict["street"] = street
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_embedded import AddressEmbedded
        from ..models.self_link_public import SelfLinkPublic

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: AddressEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = AddressEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: SelfLinkPublic | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SelfLinkPublic.from_dict(_field_links)

        app_key = d.pop("app_key", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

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

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        state = d.pop("state", UNSET)

        street = d.pop("street", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        address = cls(
            field_embedded=field_embedded,
            field_links=field_links,
            app_key=app_key,
            city=city,
            country=country,
            created_at=created_at,
            deleted_at=deleted_at,
            id=id,
            latitude=latitude,
            longitude=longitude,
            postal_code=postal_code,
            state=state,
            street=street,
            updated_at=updated_at,
        )

        address.additional_properties = d
        return address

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

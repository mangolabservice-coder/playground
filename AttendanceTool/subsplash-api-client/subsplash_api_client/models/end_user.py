from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.created_source import CreatedSource, check_created_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links
    from ..models.updated_by_user import UpdatedByUser


T = TypeVar("T", bound="EndUser")


@_attrs_define
class EndUser:
    """An EndUser is a representation of a person. An EndUser can represent both an online user who has authenticated
    through an Auth Provider OR an offline user that was created by a specific client to represent a person who
    interacts with their organization outside of the Subsplash ecosystem.

        Attributes:
            field_links (Links | Unset):
            created_source (CreatedSource | Unset): Via what source was the resource created. When a source is not specified
                it will have the value `unknown`.<br/>
                <b>Note:</b> This field is not updatable!
            phone (str | Unset): An unformatted phone number. Follows the [E.164](https://www.itu.int/rec/T-REC-E.164/en)
                standard which allows for up to 15 digits for a complete international phone number. Example: 2538081983.
            updated_by_user (UpdatedByUser | Unset): Information about the type and UUID of the entity performing the
                update. Note that only a service can set this data directly on a request.
                Otherwise, this data is derived from token claims.
    """

    field_links: Links | Unset = UNSET
    created_source: CreatedSource | Unset = UNSET
    phone: str | Unset = UNSET
    updated_by_user: UpdatedByUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        created_source: str | Unset = UNSET
        if not isinstance(self.created_source, Unset):
            created_source = self.created_source

        phone = self.phone

        updated_by_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.updated_by_user, Unset):
            updated_by_user = self.updated_by_user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if created_source is not UNSET:
            field_dict["created_source"] = created_source
        if phone is not UNSET:
            field_dict["phone"] = phone
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links
        from ..models.updated_by_user import UpdatedByUser

        d = dict(src_dict)
        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _created_source = d.pop("created_source", UNSET)
        created_source: CreatedSource | Unset
        if isinstance(_created_source, Unset):
            created_source = UNSET
        else:
            created_source = check_created_source(_created_source)

        phone = d.pop("phone", UNSET)

        _updated_by_user = d.pop("updated_by_user", UNSET)
        updated_by_user: UpdatedByUser | Unset
        if isinstance(_updated_by_user, Unset):
            updated_by_user = UNSET
        else:
            updated_by_user = UpdatedByUser.from_dict(_updated_by_user)

        end_user = cls(
            field_links=field_links,
            created_source=created_source,
            phone=phone,
            updated_by_user=updated_by_user,
        )

        end_user.additional_properties = d
        return end_user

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

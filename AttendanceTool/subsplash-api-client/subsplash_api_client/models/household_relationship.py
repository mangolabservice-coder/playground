from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.links import Links


T = TypeVar("T", bound="HouseholdRelationship")


@_attrs_define
class HouseholdRelationship:
    """A Household Relationship is a resource that represents a relationship between a Profile and a Household. A profile
    cannot be both a member of a household and have a Household Relationship to the same household.

    A Household Relationship can be any of the following types:
    - __Guest__: a Profile that is not a member of the household, but can be checked in to an event by a member of the
    household.
    - __Trusted Person__: a Profile that is not a member of the household, but is allowed to check in any member of the
    household to an event. Trusted people have permissions to read the household resource data, including members data.
    Trusted people cannot modify household data nor can they modify profile data of members within households they are
    associated with.

        Attributes:
            field_links (Links | Unset):
    """

    field_links: Links | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.links import Links

        d = dict(src_dict)
        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        household_relationship = cls(
            field_links=field_links,
        )

        household_relationship.additional_properties = d
        return household_relationship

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

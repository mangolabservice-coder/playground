from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.campus_state import CampusState, check_campus_state
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campus_embedded import CampusEmbedded


T = TypeVar("T", bound="Campus")


@_attrs_define
class Campus:
    """The location of a building and/or an entity to which funds are made available. Funds associated with campuses are
    listed in order as set by the giving dashboard user.

        Attributes:
            field_embedded (CampusEmbedded | Unset): The embedded resources on a campus.
            id (UUID | Unset): The unique identifier for this campus.
            name (str | Unset): The name of the campus.
            state (CampusState | Unset): The state of this campus. Can be published or unpublished.
    """

    field_embedded: CampusEmbedded | Unset = UNSET
    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    state: CampusState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campus_embedded import CampusEmbedded

        d = dict(src_dict)
        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: CampusEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = CampusEmbedded.from_dict(_field_embedded)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _state = d.pop("state", UNSET)
        state: CampusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_campus_state(_state)

        campus = cls(
            field_embedded=field_embedded,
            id=id,
            name=name,
            state=state,
        )

        campus.additional_properties = d
        return campus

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

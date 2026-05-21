from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.link_public import LinkPublic


T = TypeVar("T", bound="LinksPublic")


@_attrs_define
class LinksPublic:
    """
    Attributes:
        first (LinkPublic | Unset):
        last (LinkPublic | Unset):
        next_ (LinkPublic | Unset):
        prev (LinkPublic | Unset):
        related (LinkPublic | Unset):
        self_ (LinkPublic | Unset):
    """

    first: LinkPublic | Unset = UNSET
    last: LinkPublic | Unset = UNSET
    next_: LinkPublic | Unset = UNSET
    prev: LinkPublic | Unset = UNSET
    related: LinkPublic | Unset = UNSET
    self_: LinkPublic | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first: dict[str, Any] | Unset = UNSET
        if not isinstance(self.first, Unset):
            first = self.first.to_dict()

        last: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last, Unset):
            last = self.last.to_dict()

        next_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_, Unset):
            next_ = self.next_.to_dict()

        prev: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prev, Unset):
            prev = self.prev.to_dict()

        related: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related, Unset):
            related = self.related.to_dict()

        self_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_, Unset):
            self_ = self.self_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if first is not UNSET:
            field_dict["first"] = first
        if last is not UNSET:
            field_dict["last"] = last
        if next_ is not UNSET:
            field_dict["next"] = next_
        if prev is not UNSET:
            field_dict["prev"] = prev
        if related is not UNSET:
            field_dict["related"] = related
        if self_ is not UNSET:
            field_dict["self"] = self_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_public import LinkPublic

        d = dict(src_dict)
        _first = d.pop("first", UNSET)
        first: LinkPublic | Unset
        if isinstance(_first, Unset):
            first = UNSET
        else:
            first = LinkPublic.from_dict(_first)

        _last = d.pop("last", UNSET)
        last: LinkPublic | Unset
        if isinstance(_last, Unset):
            last = UNSET
        else:
            last = LinkPublic.from_dict(_last)

        _next_ = d.pop("next", UNSET)
        next_: LinkPublic | Unset
        if isinstance(_next_, Unset):
            next_ = UNSET
        else:
            next_ = LinkPublic.from_dict(_next_)

        _prev = d.pop("prev", UNSET)
        prev: LinkPublic | Unset
        if isinstance(_prev, Unset):
            prev = UNSET
        else:
            prev = LinkPublic.from_dict(_prev)

        _related = d.pop("related", UNSET)
        related: LinkPublic | Unset
        if isinstance(_related, Unset):
            related = UNSET
        else:
            related = LinkPublic.from_dict(_related)

        _self_ = d.pop("self", UNSET)
        self_: LinkPublic | Unset
        if isinstance(_self_, Unset):
            self_ = UNSET
        else:
            self_ = LinkPublic.from_dict(_self_)

        links_public = cls(
            first=first,
            last=last,
            next_=next_,
            prev=prev,
            related=related,
            self_=self_,
        )

        links_public.additional_properties = d
        return links_public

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

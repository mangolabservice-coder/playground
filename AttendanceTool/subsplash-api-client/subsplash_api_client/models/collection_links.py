from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.collection_links_first import CollectionLinksFirst
    from ..models.collection_links_last import CollectionLinksLast
    from ..models.collection_links_next import CollectionLinksNext
    from ..models.collection_links_prev import CollectionLinksPrev
    from ..models.collection_links_self import CollectionLinksSelf


T = TypeVar("T", bound="CollectionLinks")


@_attrs_define
class CollectionLinks:
    """
    Attributes:
        first (CollectionLinksFirst | Unset):
        last (CollectionLinksLast | Unset):
        next_ (CollectionLinksNext | Unset):
        prev (CollectionLinksPrev | Unset):
        self_ (CollectionLinksSelf | Unset):
    """

    first: CollectionLinksFirst | Unset = UNSET
    last: CollectionLinksLast | Unset = UNSET
    next_: CollectionLinksNext | Unset = UNSET
    prev: CollectionLinksPrev | Unset = UNSET
    self_: CollectionLinksSelf | Unset = UNSET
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
        if self_ is not UNSET:
            field_dict["self"] = self_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.collection_links_first import CollectionLinksFirst
        from ..models.collection_links_last import CollectionLinksLast
        from ..models.collection_links_next import CollectionLinksNext
        from ..models.collection_links_prev import CollectionLinksPrev
        from ..models.collection_links_self import CollectionLinksSelf

        d = dict(src_dict)
        _first = d.pop("first", UNSET)
        first: CollectionLinksFirst | Unset
        if isinstance(_first, Unset):
            first = UNSET
        else:
            first = CollectionLinksFirst.from_dict(_first)

        _last = d.pop("last", UNSET)
        last: CollectionLinksLast | Unset
        if isinstance(_last, Unset):
            last = UNSET
        else:
            last = CollectionLinksLast.from_dict(_last)

        _next_ = d.pop("next", UNSET)
        next_: CollectionLinksNext | Unset
        if isinstance(_next_, Unset):
            next_ = UNSET
        else:
            next_ = CollectionLinksNext.from_dict(_next_)

        _prev = d.pop("prev", UNSET)
        prev: CollectionLinksPrev | Unset
        if isinstance(_prev, Unset):
            prev = UNSET
        else:
            prev = CollectionLinksPrev.from_dict(_prev)

        _self_ = d.pop("self", UNSET)
        self_: CollectionLinksSelf | Unset
        if isinstance(_self_, Unset):
            self_ = UNSET
        else:
            self_ = CollectionLinksSelf.from_dict(_self_)

        collection_links = cls(
            first=first,
            last=last,
            next_=next_,
            prev=prev,
            self_=self_,
        )

        collection_links.additional_properties = d
        return collection_links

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

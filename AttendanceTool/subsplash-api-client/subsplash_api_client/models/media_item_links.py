from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_item_links_dashboard import MediaItemLinksDashboard
    from ..models.media_item_links_embed import MediaItemLinksEmbed
    from ..models.media_item_links_self import MediaItemLinksSelf
    from ..models.media_item_links_share import MediaItemLinksShare


T = TypeVar("T", bound="MediaItemLinks")


@_attrs_define
class MediaItemLinks:
    """
    Attributes:
        dashboard (MediaItemLinksDashboard | Unset):
        embed (MediaItemLinksEmbed | Unset):
        self_ (MediaItemLinksSelf | Unset):
        share (MediaItemLinksShare | Unset):
    """

    dashboard: MediaItemLinksDashboard | Unset = UNSET
    embed: MediaItemLinksEmbed | Unset = UNSET
    self_: MediaItemLinksSelf | Unset = UNSET
    share: MediaItemLinksShare | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dashboard: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dashboard, Unset):
            dashboard = self.dashboard.to_dict()

        embed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.embed, Unset):
            embed = self.embed.to_dict()

        self_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_, Unset):
            self_ = self.self_.to_dict()

        share: dict[str, Any] | Unset = UNSET
        if not isinstance(self.share, Unset):
            share = self.share.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dashboard is not UNSET:
            field_dict["dashboard"] = dashboard
        if embed is not UNSET:
            field_dict["embed"] = embed
        if self_ is not UNSET:
            field_dict["self"] = self_
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_item_links_dashboard import MediaItemLinksDashboard
        from ..models.media_item_links_embed import MediaItemLinksEmbed
        from ..models.media_item_links_self import MediaItemLinksSelf
        from ..models.media_item_links_share import MediaItemLinksShare

        d = dict(src_dict)
        _dashboard = d.pop("dashboard", UNSET)
        dashboard: MediaItemLinksDashboard | Unset
        if isinstance(_dashboard, Unset):
            dashboard = UNSET
        else:
            dashboard = MediaItemLinksDashboard.from_dict(_dashboard)

        _embed = d.pop("embed", UNSET)
        embed: MediaItemLinksEmbed | Unset
        if isinstance(_embed, Unset):
            embed = UNSET
        else:
            embed = MediaItemLinksEmbed.from_dict(_embed)

        _self_ = d.pop("self", UNSET)
        self_: MediaItemLinksSelf | Unset
        if isinstance(_self_, Unset):
            self_ = UNSET
        else:
            self_ = MediaItemLinksSelf.from_dict(_self_)

        _share = d.pop("share", UNSET)
        share: MediaItemLinksShare | Unset
        if isinstance(_share, Unset):
            share = UNSET
        else:
            share = MediaItemLinksShare.from_dict(_share)

        media_item_links = cls(
            dashboard=dashboard,
            embed=embed,
            self_=self_,
            share=share,
        )

        media_item_links.additional_properties = d
        return media_item_links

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

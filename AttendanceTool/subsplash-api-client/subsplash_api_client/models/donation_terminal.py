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
    from ..models.donation_terminal_embedded import DonationTerminalEmbedded


T = TypeVar("T", bound="DonationTerminal")


@_attrs_define
class DonationTerminal:
    """A donation terminal defines the configuration settings that should be used for accepting donations.

    Attributes:
        org_key (str): The identifier for the owning organization.
        short_code (str): Six character short code.
        field_embedded (DonationTerminalEmbedded | Unset):
        created_at (datetime.datetime | Unset): Moment when the resource was created in UTC.
        donor_address_required (bool | Unset): Whether the address of the donor is required when creating new donations.
            Default: False.
        donor_choose_fund_enabled (bool | Unset): Flag indicating if the donor has to choose a fund before giving.
            Default: False.
        donor_covered_fees_default_enabled (bool | Unset): Whether the option for a donor to cover processing fees is
            selected by default or not. Default: True.
        donor_covered_fees_enabled (bool | Unset): Whether to allow the donor to cover the cost of the fee for a given
            donation. Default: True.
        donor_memo_enabled (bool | Unset): Whether to allow donor's to attach a memo to a donation. Default: True.
        engiven_crypto_enabled (bool | Unset): Flag indicating if Engiven crypto donations are enabled for this
            terminal. Default: False.
        engiven_crypto_url (str | Unset): The Engiven crypto donation widget URL. Required when engiven_crypto_enabled
            is true. Example: https://platform.engiven.com/give/123/widget/456.
        engiven_stock_enabled (bool | Unset): Flag indicating if Engiven stock donations are enabled for this terminal.
            Default: False.
        engiven_stock_url (str | Unset): The Engiven stock donation widget URL. Required when engiven_stock_enabled is
            true. Example: https://platform.engiven.com/give/123/widget/456.
        guest_giving_enabled (bool | Unset): Flag indicating if the guest giving feature is enabled. Default: False.
        id (UUID | Unset): The unique identifier for this donation terminal.
        in_app_giving_enabled (bool | Unset): Flag indicating if the in-app giving feature is enabled. Default: False.
        updated_at (datetime.datetime | Unset): Moment when the resource was most recently updated in UTC.
    """

    org_key: str
    short_code: str
    field_embedded: DonationTerminalEmbedded | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    donor_address_required: bool | Unset = False
    donor_choose_fund_enabled: bool | Unset = False
    donor_covered_fees_default_enabled: bool | Unset = True
    donor_covered_fees_enabled: bool | Unset = True
    donor_memo_enabled: bool | Unset = True
    engiven_crypto_enabled: bool | Unset = False
    engiven_crypto_url: str | Unset = UNSET
    engiven_stock_enabled: bool | Unset = False
    engiven_stock_url: str | Unset = UNSET
    guest_giving_enabled: bool | Unset = False
    id: UUID | Unset = UNSET
    in_app_giving_enabled: bool | Unset = False
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org_key = self.org_key

        short_code = self.short_code

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        donor_address_required = self.donor_address_required

        donor_choose_fund_enabled = self.donor_choose_fund_enabled

        donor_covered_fees_default_enabled = self.donor_covered_fees_default_enabled

        donor_covered_fees_enabled = self.donor_covered_fees_enabled

        donor_memo_enabled = self.donor_memo_enabled

        engiven_crypto_enabled = self.engiven_crypto_enabled

        engiven_crypto_url = self.engiven_crypto_url

        engiven_stock_enabled = self.engiven_stock_enabled

        engiven_stock_url = self.engiven_stock_url

        guest_giving_enabled = self.guest_giving_enabled

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        in_app_giving_enabled = self.in_app_giving_enabled

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "org_key": org_key,
                "short_code": short_code,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if donor_address_required is not UNSET:
            field_dict["donor_address_required"] = donor_address_required
        if donor_choose_fund_enabled is not UNSET:
            field_dict["donor_choose_fund_enabled"] = donor_choose_fund_enabled
        if donor_covered_fees_default_enabled is not UNSET:
            field_dict["donor_covered_fees_default_enabled"] = donor_covered_fees_default_enabled
        if donor_covered_fees_enabled is not UNSET:
            field_dict["donor_covered_fees_enabled"] = donor_covered_fees_enabled
        if donor_memo_enabled is not UNSET:
            field_dict["donor_memo_enabled"] = donor_memo_enabled
        if engiven_crypto_enabled is not UNSET:
            field_dict["engiven_crypto_enabled"] = engiven_crypto_enabled
        if engiven_crypto_url is not UNSET:
            field_dict["engiven_crypto_url"] = engiven_crypto_url
        if engiven_stock_enabled is not UNSET:
            field_dict["engiven_stock_enabled"] = engiven_stock_enabled
        if engiven_stock_url is not UNSET:
            field_dict["engiven_stock_url"] = engiven_stock_url
        if guest_giving_enabled is not UNSET:
            field_dict["guest_giving_enabled"] = guest_giving_enabled
        if id is not UNSET:
            field_dict["id"] = id
        if in_app_giving_enabled is not UNSET:
            field_dict["in_app_giving_enabled"] = in_app_giving_enabled
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.donation_terminal_embedded import DonationTerminalEmbedded

        d = dict(src_dict)
        org_key = d.pop("org_key")

        short_code = d.pop("short_code")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: DonationTerminalEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = DonationTerminalEmbedded.from_dict(_field_embedded)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        donor_address_required = d.pop("donor_address_required", UNSET)

        donor_choose_fund_enabled = d.pop("donor_choose_fund_enabled", UNSET)

        donor_covered_fees_default_enabled = d.pop("donor_covered_fees_default_enabled", UNSET)

        donor_covered_fees_enabled = d.pop("donor_covered_fees_enabled", UNSET)

        donor_memo_enabled = d.pop("donor_memo_enabled", UNSET)

        engiven_crypto_enabled = d.pop("engiven_crypto_enabled", UNSET)

        engiven_crypto_url = d.pop("engiven_crypto_url", UNSET)

        engiven_stock_enabled = d.pop("engiven_stock_enabled", UNSET)

        engiven_stock_url = d.pop("engiven_stock_url", UNSET)

        guest_giving_enabled = d.pop("guest_giving_enabled", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        in_app_giving_enabled = d.pop("in_app_giving_enabled", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        donation_terminal = cls(
            org_key=org_key,
            short_code=short_code,
            field_embedded=field_embedded,
            created_at=created_at,
            donor_address_required=donor_address_required,
            donor_choose_fund_enabled=donor_choose_fund_enabled,
            donor_covered_fees_default_enabled=donor_covered_fees_default_enabled,
            donor_covered_fees_enabled=donor_covered_fees_enabled,
            donor_memo_enabled=donor_memo_enabled,
            engiven_crypto_enabled=engiven_crypto_enabled,
            engiven_crypto_url=engiven_crypto_url,
            engiven_stock_enabled=engiven_stock_enabled,
            engiven_stock_url=engiven_stock_url,
            guest_giving_enabled=guest_giving_enabled,
            id=id,
            in_app_giving_enabled=in_app_giving_enabled,
            updated_at=updated_at,
        )

        donation_terminal.additional_properties = d
        return donation_terminal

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

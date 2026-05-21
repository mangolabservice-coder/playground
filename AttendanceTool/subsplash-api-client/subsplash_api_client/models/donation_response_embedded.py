from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adjustment import Adjustment
    from ..models.campus import Campus
    from ..models.donation_response_embedded_batch import DonationResponseEmbeddedBatch
    from ..models.donation_response_embedded_funds_item import DonationResponseEmbeddedFundsItem
    from ..models.donation_response_embedded_instrument import DonationResponseEmbeddedInstrument
    from ..models.donation_response_embedded_profile import DonationResponseEmbeddedProfile
    from ..models.donation_response_embedded_recurring import DonationResponseEmbeddedRecurring
    from ..models.donation_response_embedded_transfer import DonationResponseEmbeddedTransfer


T = TypeVar("T", bound="DonationResponseEmbedded")


@_attrs_define
class DonationResponseEmbedded:
    """
    Attributes:
        adjustments (list[Adjustment] | Unset): A log of actions performed on this donation.
        batch (DonationResponseEmbeddedBatch | Unset):
        campuses (list[Campus] | Unset): An array of campuses specified by the `designations` array.
        funds (list[DonationResponseEmbeddedFundsItem] | Unset): An array of Payment Funds specified by the
            `designations` array. Each fund may or may not have embedded its `parent-fund` or `sub-funds`.
        instrument (DonationResponseEmbeddedInstrument | Unset): The payment method for the donation. See
            <https://api.docs.subsplash.net/payments/#tag/Instrument>.
        profile (DonationResponseEmbeddedProfile | Unset): The donor who gave the gift.
        recurring (DonationResponseEmbeddedRecurring | Unset): The time trigger details that were used to make this a
            recurring donation.
        transfer (DonationResponseEmbeddedTransfer | Unset):
    """

    adjustments: list[Adjustment] | Unset = UNSET
    batch: DonationResponseEmbeddedBatch | Unset = UNSET
    campuses: list[Campus] | Unset = UNSET
    funds: list[DonationResponseEmbeddedFundsItem] | Unset = UNSET
    instrument: DonationResponseEmbeddedInstrument | Unset = UNSET
    profile: DonationResponseEmbeddedProfile | Unset = UNSET
    recurring: DonationResponseEmbeddedRecurring | Unset = UNSET
    transfer: DonationResponseEmbeddedTransfer | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        adjustments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adjustments, Unset):
            adjustments = []
            for adjustments_item_data in self.adjustments:
                adjustments_item = adjustments_item_data.to_dict()
                adjustments.append(adjustments_item)

        batch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = self.batch.to_dict()

        campuses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.campuses, Unset):
            campuses = []
            for campuses_item_data in self.campuses:
                campuses_item = campuses_item_data.to_dict()
                campuses.append(campuses_item)

        funds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.funds, Unset):
            funds = []
            for funds_item_data in self.funds:
                funds_item = funds_item_data.to_dict()
                funds.append(funds_item)

        instrument: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instrument, Unset):
            instrument = self.instrument.to_dict()

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        recurring: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recurring, Unset):
            recurring = self.recurring.to_dict()

        transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer, Unset):
            transfer = self.transfer.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if adjustments is not UNSET:
            field_dict["adjustments"] = adjustments
        if batch is not UNSET:
            field_dict["batch"] = batch
        if campuses is not UNSET:
            field_dict["campuses"] = campuses
        if funds is not UNSET:
            field_dict["funds"] = funds
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if profile is not UNSET:
            field_dict["profile"] = profile
        if recurring is not UNSET:
            field_dict["recurring"] = recurring
        if transfer is not UNSET:
            field_dict["transfer"] = transfer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adjustment import Adjustment
        from ..models.campus import Campus
        from ..models.donation_response_embedded_batch import DonationResponseEmbeddedBatch
        from ..models.donation_response_embedded_funds_item import DonationResponseEmbeddedFundsItem
        from ..models.donation_response_embedded_instrument import DonationResponseEmbeddedInstrument
        from ..models.donation_response_embedded_profile import DonationResponseEmbeddedProfile
        from ..models.donation_response_embedded_recurring import DonationResponseEmbeddedRecurring
        from ..models.donation_response_embedded_transfer import DonationResponseEmbeddedTransfer

        d = dict(src_dict)
        _adjustments = d.pop("adjustments", UNSET)
        adjustments: list[Adjustment] | Unset = UNSET
        if _adjustments is not UNSET:
            adjustments = []
            for adjustments_item_data in _adjustments:
                adjustments_item = Adjustment.from_dict(adjustments_item_data)

                adjustments.append(adjustments_item)

        _batch = d.pop("batch", UNSET)
        batch: DonationResponseEmbeddedBatch | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = DonationResponseEmbeddedBatch.from_dict(_batch)

        _campuses = d.pop("campuses", UNSET)
        campuses: list[Campus] | Unset = UNSET
        if _campuses is not UNSET:
            campuses = []
            for campuses_item_data in _campuses:
                campuses_item = Campus.from_dict(campuses_item_data)

                campuses.append(campuses_item)

        _funds = d.pop("funds", UNSET)
        funds: list[DonationResponseEmbeddedFundsItem] | Unset = UNSET
        if _funds is not UNSET:
            funds = []
            for funds_item_data in _funds:
                funds_item = DonationResponseEmbeddedFundsItem.from_dict(funds_item_data)

                funds.append(funds_item)

        _instrument = d.pop("instrument", UNSET)
        instrument: DonationResponseEmbeddedInstrument | Unset
        if isinstance(_instrument, Unset):
            instrument = UNSET
        else:
            instrument = DonationResponseEmbeddedInstrument.from_dict(_instrument)

        _profile = d.pop("profile", UNSET)
        profile: DonationResponseEmbeddedProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = DonationResponseEmbeddedProfile.from_dict(_profile)

        _recurring = d.pop("recurring", UNSET)
        recurring: DonationResponseEmbeddedRecurring | Unset
        if isinstance(_recurring, Unset):
            recurring = UNSET
        else:
            recurring = DonationResponseEmbeddedRecurring.from_dict(_recurring)

        _transfer = d.pop("transfer", UNSET)
        transfer: DonationResponseEmbeddedTransfer | Unset
        if isinstance(_transfer, Unset):
            transfer = UNSET
        else:
            transfer = DonationResponseEmbeddedTransfer.from_dict(_transfer)

        donation_response_embedded = cls(
            adjustments=adjustments,
            batch=batch,
            campuses=campuses,
            funds=funds,
            instrument=instrument,
            profile=profile,
            recurring=recurring,
            transfer=transfer,
        )

        donation_response_embedded.additional_properties = d
        return donation_response_embedded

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

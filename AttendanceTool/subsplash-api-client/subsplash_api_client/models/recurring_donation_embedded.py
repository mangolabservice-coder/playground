from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campus import Campus
    from ..models.fund import Fund
    from ..models.recurring_donation_embedded_campus import RecurringDonationEmbeddedCampus
    from ..models.recurring_donation_embedded_donor import RecurringDonationEmbeddedDonor
    from ..models.recurring_donation_embedded_fund import RecurringDonationEmbeddedFund
    from ..models.recurring_donation_embedded_org import RecurringDonationEmbeddedOrg
    from ..models.recurring_donation_embedded_payment_source import RecurringDonationEmbeddedPaymentSource
    from ..models.recurring_donation_embedded_profile import RecurringDonationEmbeddedProfile
    from ..models.recurring_donation_embedded_terminal import RecurringDonationEmbeddedTerminal


T = TypeVar("T", bound="RecurringDonationEmbedded")


@_attrs_define
class RecurringDonationEmbedded:
    """
    Attributes:
        campus (RecurringDonationEmbeddedCampus | Unset):
        campuses (list[Campus] | Unset):
        donor (RecurringDonationEmbeddedDonor | Unset):
        fund (RecurringDonationEmbeddedFund | Unset):
        funds (list[Fund] | Unset):
        org (RecurringDonationEmbeddedOrg | Unset): Wallet API Client object.
        payment_source (RecurringDonationEmbeddedPaymentSource | Unset):
        profile (RecurringDonationEmbeddedProfile | Unset): The donor who setup the recurring donation. Only returned
            when specified in the include query parameter.
        terminal (RecurringDonationEmbeddedTerminal | Unset):
    """

    campus: RecurringDonationEmbeddedCampus | Unset = UNSET
    campuses: list[Campus] | Unset = UNSET
    donor: RecurringDonationEmbeddedDonor | Unset = UNSET
    fund: RecurringDonationEmbeddedFund | Unset = UNSET
    funds: list[Fund] | Unset = UNSET
    org: RecurringDonationEmbeddedOrg | Unset = UNSET
    payment_source: RecurringDonationEmbeddedPaymentSource | Unset = UNSET
    profile: RecurringDonationEmbeddedProfile | Unset = UNSET
    terminal: RecurringDonationEmbeddedTerminal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campus: dict[str, Any] | Unset = UNSET
        if not isinstance(self.campus, Unset):
            campus = self.campus.to_dict()

        campuses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.campuses, Unset):
            campuses = []
            for campuses_item_data in self.campuses:
                campuses_item = campuses_item_data.to_dict()
                campuses.append(campuses_item)

        donor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.donor, Unset):
            donor = self.donor.to_dict()

        fund: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fund, Unset):
            fund = self.fund.to_dict()

        funds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.funds, Unset):
            funds = []
            for funds_item_data in self.funds:
                funds_item = funds_item_data.to_dict()
                funds.append(funds_item)

        org: dict[str, Any] | Unset = UNSET
        if not isinstance(self.org, Unset):
            org = self.org.to_dict()

        payment_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_source, Unset):
            payment_source = self.payment_source.to_dict()

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        terminal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terminal, Unset):
            terminal = self.terminal.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if campus is not UNSET:
            field_dict["campus"] = campus
        if campuses is not UNSET:
            field_dict["campuses"] = campuses
        if donor is not UNSET:
            field_dict["donor"] = donor
        if fund is not UNSET:
            field_dict["fund"] = fund
        if funds is not UNSET:
            field_dict["funds"] = funds
        if org is not UNSET:
            field_dict["org"] = org
        if payment_source is not UNSET:
            field_dict["payment-source"] = payment_source
        if profile is not UNSET:
            field_dict["profile"] = profile
        if terminal is not UNSET:
            field_dict["terminal"] = terminal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campus import Campus
        from ..models.fund import Fund
        from ..models.recurring_donation_embedded_campus import RecurringDonationEmbeddedCampus
        from ..models.recurring_donation_embedded_donor import RecurringDonationEmbeddedDonor
        from ..models.recurring_donation_embedded_fund import RecurringDonationEmbeddedFund
        from ..models.recurring_donation_embedded_org import RecurringDonationEmbeddedOrg
        from ..models.recurring_donation_embedded_payment_source import RecurringDonationEmbeddedPaymentSource
        from ..models.recurring_donation_embedded_profile import RecurringDonationEmbeddedProfile
        from ..models.recurring_donation_embedded_terminal import RecurringDonationEmbeddedTerminal

        d = dict(src_dict)
        _campus = d.pop("campus", UNSET)
        campus: RecurringDonationEmbeddedCampus | Unset
        if isinstance(_campus, Unset):
            campus = UNSET
        else:
            campus = RecurringDonationEmbeddedCampus.from_dict(_campus)

        _campuses = d.pop("campuses", UNSET)
        campuses: list[Campus] | Unset = UNSET
        if _campuses is not UNSET:
            campuses = []
            for campuses_item_data in _campuses:
                campuses_item = Campus.from_dict(campuses_item_data)

                campuses.append(campuses_item)

        _donor = d.pop("donor", UNSET)
        donor: RecurringDonationEmbeddedDonor | Unset
        if isinstance(_donor, Unset):
            donor = UNSET
        else:
            donor = RecurringDonationEmbeddedDonor.from_dict(_donor)

        _fund = d.pop("fund", UNSET)
        fund: RecurringDonationEmbeddedFund | Unset
        if isinstance(_fund, Unset):
            fund = UNSET
        else:
            fund = RecurringDonationEmbeddedFund.from_dict(_fund)

        _funds = d.pop("funds", UNSET)
        funds: list[Fund] | Unset = UNSET
        if _funds is not UNSET:
            funds = []
            for funds_item_data in _funds:
                funds_item = Fund.from_dict(funds_item_data)

                funds.append(funds_item)

        _org = d.pop("org", UNSET)
        org: RecurringDonationEmbeddedOrg | Unset
        if isinstance(_org, Unset):
            org = UNSET
        else:
            org = RecurringDonationEmbeddedOrg.from_dict(_org)

        _payment_source = d.pop("payment-source", UNSET)
        payment_source: RecurringDonationEmbeddedPaymentSource | Unset
        if isinstance(_payment_source, Unset):
            payment_source = UNSET
        else:
            payment_source = RecurringDonationEmbeddedPaymentSource.from_dict(_payment_source)

        _profile = d.pop("profile", UNSET)
        profile: RecurringDonationEmbeddedProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = RecurringDonationEmbeddedProfile.from_dict(_profile)

        _terminal = d.pop("terminal", UNSET)
        terminal: RecurringDonationEmbeddedTerminal | Unset
        if isinstance(_terminal, Unset):
            terminal = UNSET
        else:
            terminal = RecurringDonationEmbeddedTerminal.from_dict(_terminal)

        recurring_donation_embedded = cls(
            campus=campus,
            campuses=campuses,
            donor=donor,
            fund=fund,
            funds=funds,
            org=org,
            payment_source=payment_source,
            profile=profile,
            terminal=terminal,
        )

        recurring_donation_embedded.additional_properties = d
        return recurring_donation_embedded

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

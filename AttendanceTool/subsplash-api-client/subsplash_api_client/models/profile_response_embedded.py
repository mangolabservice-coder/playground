from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address import Address
    from ..models.household import Household
    from ..models.latest_membership_status_change import LatestMembershipStatusChange
    from ..models.profile_response_embedded_end_user import ProfileResponseEmbeddedEndUser
    from ..models.profile_response_embedded_photo import ProfileResponseEmbeddedPhoto


T = TypeVar("T", bound="ProfileResponseEmbedded")


@_attrs_define
class ProfileResponseEmbedded:
    """Embedded resources.

    Attributes:
        end_user (ProfileResponseEmbeddedEndUser): The related end user auth resource. <https://api-
            docs.subsplash.net/#tag/EndUser>
        address (Address | Unset):
        household (Household | Unset): The Household is a resource that represents an organization's view of a set of
            Profiles that represent a family. The data in this resource is completely owned by the client/organization, and
            edits are allowed by admins of the org.
        latest_membership_status_change (LatestMembershipStatusChange | Unset): A LatestMembershipStatusChange is a
            resource that represents the most recent Membership Status Change for a given Profile.
        photo (ProfileResponseEmbeddedPhoto | Unset): The photo attached to this profile.
    """

    end_user: ProfileResponseEmbeddedEndUser
    address: Address | Unset = UNSET
    household: Household | Unset = UNSET
    latest_membership_status_change: LatestMembershipStatusChange | Unset = UNSET
    photo: ProfileResponseEmbeddedPhoto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user.to_dict()

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        household: dict[str, Any] | Unset = UNSET
        if not isinstance(self.household, Unset):
            household = self.household.to_dict()

        latest_membership_status_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_membership_status_change, Unset):
            latest_membership_status_change = self.latest_membership_status_change.to_dict()

        photo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.photo, Unset):
            photo = self.photo.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end-user": end_user,
            }
        )
        if address is not UNSET:
            field_dict["address"] = address
        if household is not UNSET:
            field_dict["household"] = household
        if latest_membership_status_change is not UNSET:
            field_dict["latest-membership-status-change"] = latest_membership_status_change
        if photo is not UNSET:
            field_dict["photo"] = photo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address import Address
        from ..models.household import Household
        from ..models.latest_membership_status_change import LatestMembershipStatusChange
        from ..models.profile_response_embedded_end_user import ProfileResponseEmbeddedEndUser
        from ..models.profile_response_embedded_photo import ProfileResponseEmbeddedPhoto

        d = dict(src_dict)
        end_user = ProfileResponseEmbeddedEndUser.from_dict(d.pop("end-user"))

        _address = d.pop("address", UNSET)
        address: Address | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = Address.from_dict(_address)

        _household = d.pop("household", UNSET)
        household: Household | Unset
        if isinstance(_household, Unset):
            household = UNSET
        else:
            household = Household.from_dict(_household)

        _latest_membership_status_change = d.pop("latest-membership-status-change", UNSET)
        latest_membership_status_change: LatestMembershipStatusChange | Unset
        if isinstance(_latest_membership_status_change, Unset):
            latest_membership_status_change = UNSET
        else:
            latest_membership_status_change = LatestMembershipStatusChange.from_dict(_latest_membership_status_change)

        _photo = d.pop("photo", UNSET)
        photo: ProfileResponseEmbeddedPhoto | Unset
        if isinstance(_photo, Unset):
            photo = UNSET
        else:
            photo = ProfileResponseEmbeddedPhoto.from_dict(_photo)

        profile_response_embedded = cls(
            end_user=end_user,
            address=address,
            household=household,
            latest_membership_status_change=latest_membership_status_change,
            photo=photo,
        )

        profile_response_embedded.additional_properties = d
        return profile_response_embedded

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

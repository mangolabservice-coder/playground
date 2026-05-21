from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.created_source import CreatedSource, check_created_source
from ..models.household_role import HouseholdRole, check_household_role
from ..models.profile_marital_status import ProfileMaritalStatus, check_profile_marital_status
from ..models.profile_status import ProfileStatus, check_profile_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.academic_grade import AcademicGrade
    from ..models.custom_field_value_input import CustomFieldValueInput
    from ..models.links import Links
    from ..models.phone_number_with_country_code import PhoneNumberWithCountryCode
    from ..models.profile_request_emails_item import ProfileRequestEmailsItem
    from ..models.profile_request_embedded import ProfileRequestEmbedded
    from ..models.profile_request_fluro_data import ProfileRequestFluroData
    from ..models.profile_request_phones_item import ProfileRequestPhonesItem
    from ..models.updated_by_user import UpdatedByUser


T = TypeVar("T", bound="ProfileRequest")


@_attrs_define
class ProfileRequest:
    """The Profile is a resource that represents an organization's view of an EndUser. The data in this resource is
    completely owned by the client/organization, and edits are allowed by admins of the org.

        Attributes:
            first_name (str): The first name of the user.
            last_name (str): The last name of the user.
            org_key (str): The identifier for the owning organization.
            field_embedded (ProfileRequestEmbedded | Unset): Embedded resources.
            field_links (Links | Unset):
            academic_grade (AcademicGrade | Unset): An object defining the user's academic grade. This field is not stored
                in the database, but is calculated based on the user's graduation_year.
            allergy_notes (str | Unset): Profile notes for allergy information.
            baptism_date (datetime.date | None | Unset): When the user was baptized.
            care_notes (str | Unset): Profile notes for special care information. These notes are indicated to the client as
                "private" in the dashboard.

                Note: this field is only displayed for child profiles.
            contact_id (str | Unset): The fluro contact object id.
            created_at (datetime.datetime | Unset): Moment when the resource was created.
            created_source (CreatedSource | Unset): Via what source was the resource created. When a source is not specified
                it will have the value `unknown`.<br/>
                <b>Note:</b> This field is not updatable!
            custom_fields (list[CustomFieldValueInput] | Unset): A list of custom field values associated with the profile.
                These fields
                must be defined by a [CustomFieldDefinition](#tag/CustomFieldDefinition)
                resource.

                Note if the `custom_fields` array is present in the update request, the
                custom fields data will be treated as all-or-nothing, meaning the data
                present will overwrite what is currently stored on the Profile.
            date_of_birth (datetime.date | None | Unset): When the user was born.
            email (str | Unset): The primary email address of the user.
            emails (list[ProfileRequestEmailsItem] | Unset): The secondary/alternate email addresses of the user. Order is
                not kept.
            external_id (str | Unset): A free form string field that allows for clients to reference a person in any
                arbitrary external system by that system's unique identifier. This field is readable and writable by clients and
                used to reference to some record in another 3P system they are using for importing data. This field is not
                validated, nor does any internal business logic depend on this field.
            fluro_data (ProfileRequestFluroData | Unset): a hidden field used for additional fluro data included in this
                group
            gender (str | Unset): The user's gender. Note that case and single-letter are normalized. Eg, "m" and "Male"
                will be normalized to "male".
            graduation_year (int | Unset): The year the user will graduate, or graduated, high school. Used to calculate
                academic_grade.
            household_role (HouseholdRole | Unset): Indicates what role the profile plays in the household, if any.
                - guardian = The profile is a guardian the household.
                - parent = The profile is a parent in the household.
                - child = The profile is a child in the household.
                - other = The profile is not a parent or child.
                - unknown = The profile's household role is unknown or cannot be mapped to a supported role.
            id (UUID | Unset): Unique identifier for the resource.
            marital_status (ProfileMaritalStatus | Unset): The user's marital status.
                - single
                - married
                - divorced
                - separated
                - widowed
            phone (str | Unset): An unformatted phone number. Follows the [E.164](https://www.itu.int/rec/T-REC-E.164/en)
                standard which allows for up to 15 digits for a complete international phone number. Example: 2538081983.
            phone_number (PhoneNumberWithCountryCode | Unset): A phone number object with country information and
                validation.
            phones (list[ProfileRequestPhonesItem] | Unset): The secondary/alternate phone numbers of the user. Order is not
                kept.
            short_id (int | Unset): The primary_key of a resource.
            status (ProfileStatus | Unset): The user profile's current status.
                - active = Profile is actively being used.
                - archived = Profile is not yet deleted so it is still accessible by users when specifically requested.
                - merged = Profile is no longer in use because it has been merged with another profile. Currently being used by
                Donor Merge Lite.
                - gdpr = Profile is no longer in use because the end user deleted their own account.
                - fraud = Profile is marked as fraud and should not be used in any capacity other than internal reasons.

                If the profile status is updated to `archived`, `fraud` or `gdpr` the profile will be removed from any household
                it is associated with.
            updated_at (datetime.datetime | Unset): Moment when the resource was updated most recently.
            updated_by_user (UpdatedByUser | Unset): Information about the type and UUID of the entity performing the
                update. Note that only a service can set this data directly on a request.
                Otherwise, this data is derived from token claims.
    """

    first_name: str
    last_name: str
    org_key: str
    field_embedded: ProfileRequestEmbedded | Unset = UNSET
    field_links: Links | Unset = UNSET
    academic_grade: AcademicGrade | Unset = UNSET
    allergy_notes: str | Unset = UNSET
    baptism_date: datetime.date | None | Unset = UNSET
    care_notes: str | Unset = UNSET
    contact_id: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    created_source: CreatedSource | Unset = UNSET
    custom_fields: list[CustomFieldValueInput] | Unset = UNSET
    date_of_birth: datetime.date | None | Unset = UNSET
    email: str | Unset = UNSET
    emails: list[ProfileRequestEmailsItem] | Unset = UNSET
    external_id: str | Unset = UNSET
    fluro_data: ProfileRequestFluroData | Unset = UNSET
    gender: str | Unset = UNSET
    graduation_year: int | Unset = UNSET
    household_role: HouseholdRole | Unset = UNSET
    id: UUID | Unset = UNSET
    marital_status: ProfileMaritalStatus | Unset = UNSET
    phone: str | Unset = UNSET
    phone_number: PhoneNumberWithCountryCode | Unset = UNSET
    phones: list[ProfileRequestPhonesItem] | Unset = UNSET
    short_id: int | Unset = UNSET
    status: ProfileStatus | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    updated_by_user: UpdatedByUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        org_key = self.org_key

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        academic_grade: dict[str, Any] | Unset = UNSET
        if not isinstance(self.academic_grade, Unset):
            academic_grade = self.academic_grade.to_dict()

        allergy_notes = self.allergy_notes

        baptism_date: None | str | Unset
        if isinstance(self.baptism_date, Unset):
            baptism_date = UNSET
        elif isinstance(self.baptism_date, datetime.date):
            baptism_date = self.baptism_date.isoformat()
        else:
            baptism_date = self.baptism_date

        care_notes = self.care_notes

        contact_id = self.contact_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_source: str | Unset = UNSET
        if not isinstance(self.created_source, Unset):
            created_source = self.created_source

        custom_fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = []
            for custom_fields_item_data in self.custom_fields:
                custom_fields_item = custom_fields_item_data.to_dict()
                custom_fields.append(custom_fields_item)

        date_of_birth: None | str | Unset
        if isinstance(self.date_of_birth, Unset):
            date_of_birth = UNSET
        elif isinstance(self.date_of_birth, datetime.date):
            date_of_birth = self.date_of_birth.isoformat()
        else:
            date_of_birth = self.date_of_birth

        email = self.email

        emails: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = []
            for emails_item_data in self.emails:
                emails_item = emails_item_data.to_dict()
                emails.append(emails_item)

        external_id = self.external_id

        fluro_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fluro_data, Unset):
            fluro_data = self.fluro_data.to_dict()

        gender = self.gender

        graduation_year = self.graduation_year

        household_role: str | Unset = UNSET
        if not isinstance(self.household_role, Unset):
            household_role = self.household_role

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        marital_status: str | Unset = UNSET
        if not isinstance(self.marital_status, Unset):
            marital_status = self.marital_status

        phone = self.phone

        phone_number: dict[str, Any] | Unset = UNSET
        if not isinstance(self.phone_number, Unset):
            phone_number = self.phone_number.to_dict()

        phones: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.phones, Unset):
            phones = []
            for phones_item_data in self.phones:
                phones_item = phones_item_data.to_dict()
                phones.append(phones_item)

        short_id = self.short_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        updated_by_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.updated_by_user, Unset):
            updated_by_user = self.updated_by_user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "first_name": first_name,
                "last_name": last_name,
                "org_key": org_key,
            }
        )
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded
        if field_links is not UNSET:
            field_dict["_links"] = field_links
        if academic_grade is not UNSET:
            field_dict["academic_grade"] = academic_grade
        if allergy_notes is not UNSET:
            field_dict["allergy_notes"] = allergy_notes
        if baptism_date is not UNSET:
            field_dict["baptism_date"] = baptism_date
        if care_notes is not UNSET:
            field_dict["care_notes"] = care_notes
        if contact_id is not UNSET:
            field_dict["contact_id"] = contact_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_source is not UNSET:
            field_dict["created_source"] = created_source
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if date_of_birth is not UNSET:
            field_dict["date_of_birth"] = date_of_birth
        if email is not UNSET:
            field_dict["email"] = email
        if emails is not UNSET:
            field_dict["emails"] = emails
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if fluro_data is not UNSET:
            field_dict["fluro_data"] = fluro_data
        if gender is not UNSET:
            field_dict["gender"] = gender
        if graduation_year is not UNSET:
            field_dict["graduation_year"] = graduation_year
        if household_role is not UNSET:
            field_dict["household_role"] = household_role
        if id is not UNSET:
            field_dict["id"] = id
        if marital_status is not UNSET:
            field_dict["marital_status"] = marital_status
        if phone is not UNSET:
            field_dict["phone"] = phone
        if phone_number is not UNSET:
            field_dict["phone_number"] = phone_number
        if phones is not UNSET:
            field_dict["phones"] = phones
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.academic_grade import AcademicGrade
        from ..models.custom_field_value_input import CustomFieldValueInput
        from ..models.links import Links
        from ..models.phone_number_with_country_code import PhoneNumberWithCountryCode
        from ..models.profile_request_emails_item import ProfileRequestEmailsItem
        from ..models.profile_request_embedded import ProfileRequestEmbedded
        from ..models.profile_request_fluro_data import ProfileRequestFluroData
        from ..models.profile_request_phones_item import ProfileRequestPhonesItem
        from ..models.updated_by_user import UpdatedByUser

        d = dict(src_dict)
        first_name = d.pop("first_name")

        last_name = d.pop("last_name")

        org_key = d.pop("org_key")

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: ProfileRequestEmbedded | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = ProfileRequestEmbedded.from_dict(_field_embedded)

        _field_links = d.pop("_links", UNSET)
        field_links: Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = Links.from_dict(_field_links)

        _academic_grade = d.pop("academic_grade", UNSET)
        academic_grade: AcademicGrade | Unset
        if isinstance(_academic_grade, Unset):
            academic_grade = UNSET
        else:
            academic_grade = AcademicGrade.from_dict(_academic_grade)

        allergy_notes = d.pop("allergy_notes", UNSET)

        def _parse_baptism_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                baptism_date_type_0 = isoparse(data).date()

                return baptism_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        baptism_date = _parse_baptism_date(d.pop("baptism_date", UNSET))

        care_notes = d.pop("care_notes", UNSET)

        contact_id = d.pop("contact_id", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _created_source = d.pop("created_source", UNSET)
        created_source: CreatedSource | Unset
        if isinstance(_created_source, Unset):
            created_source = UNSET
        else:
            created_source = check_created_source(_created_source)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: list[CustomFieldValueInput] | Unset = UNSET
        if _custom_fields is not UNSET:
            custom_fields = []
            for custom_fields_item_data in _custom_fields:
                custom_fields_item = CustomFieldValueInput.from_dict(custom_fields_item_data)

                custom_fields.append(custom_fields_item)

        def _parse_date_of_birth(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_of_birth_type_0 = isoparse(data).date()

                return date_of_birth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date_of_birth = _parse_date_of_birth(d.pop("date_of_birth", UNSET))

        email = d.pop("email", UNSET)

        _emails = d.pop("emails", UNSET)
        emails: list[ProfileRequestEmailsItem] | Unset = UNSET
        if _emails is not UNSET:
            emails = []
            for emails_item_data in _emails:
                emails_item = ProfileRequestEmailsItem.from_dict(emails_item_data)

                emails.append(emails_item)

        external_id = d.pop("external_id", UNSET)

        _fluro_data = d.pop("fluro_data", UNSET)
        fluro_data: ProfileRequestFluroData | Unset
        if isinstance(_fluro_data, Unset):
            fluro_data = UNSET
        else:
            fluro_data = ProfileRequestFluroData.from_dict(_fluro_data)

        gender = d.pop("gender", UNSET)

        graduation_year = d.pop("graduation_year", UNSET)

        _household_role = d.pop("household_role", UNSET)
        household_role: HouseholdRole | Unset
        if isinstance(_household_role, Unset):
            household_role = UNSET
        else:
            household_role = check_household_role(_household_role)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _marital_status = d.pop("marital_status", UNSET)
        marital_status: ProfileMaritalStatus | Unset
        if isinstance(_marital_status, Unset):
            marital_status = UNSET
        else:
            marital_status = check_profile_marital_status(_marital_status)

        phone = d.pop("phone", UNSET)

        _phone_number = d.pop("phone_number", UNSET)
        phone_number: PhoneNumberWithCountryCode | Unset
        if isinstance(_phone_number, Unset):
            phone_number = UNSET
        else:
            phone_number = PhoneNumberWithCountryCode.from_dict(_phone_number)

        _phones = d.pop("phones", UNSET)
        phones: list[ProfileRequestPhonesItem] | Unset = UNSET
        if _phones is not UNSET:
            phones = []
            for phones_item_data in _phones:
                phones_item = ProfileRequestPhonesItem.from_dict(phones_item_data)

                phones.append(phones_item)

        short_id = d.pop("short_id", UNSET)

        _status = d.pop("status", UNSET)
        status: ProfileStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_profile_status(_status)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _updated_by_user = d.pop("updated_by_user", UNSET)
        updated_by_user: UpdatedByUser | Unset
        if isinstance(_updated_by_user, Unset):
            updated_by_user = UNSET
        else:
            updated_by_user = UpdatedByUser.from_dict(_updated_by_user)

        profile_request = cls(
            first_name=first_name,
            last_name=last_name,
            org_key=org_key,
            field_embedded=field_embedded,
            field_links=field_links,
            academic_grade=academic_grade,
            allergy_notes=allergy_notes,
            baptism_date=baptism_date,
            care_notes=care_notes,
            contact_id=contact_id,
            created_at=created_at,
            created_source=created_source,
            custom_fields=custom_fields,
            date_of_birth=date_of_birth,
            email=email,
            emails=emails,
            external_id=external_id,
            fluro_data=fluro_data,
            gender=gender,
            graduation_year=graduation_year,
            household_role=household_role,
            id=id,
            marital_status=marital_status,
            phone=phone,
            phone_number=phone_number,
            phones=phones,
            short_id=short_id,
            status=status,
            updated_at=updated_at,
            updated_by_user=updated_by_user,
        )

        profile_request.additional_properties = d
        return profile_request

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

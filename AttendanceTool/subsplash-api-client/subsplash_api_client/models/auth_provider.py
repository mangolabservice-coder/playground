from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthProvider")


@_attrs_define
class AuthProvider:
    """An AuthProvider defines the details around a specific remote Identify Provider that will be used for authentication.
    There is a relationship of AuthProvider to a GO Struct that defines the specifics of how this auth provider
    functions.

        Attributes:
            auth_handler (str | Unset): Used by the app to identify the native handler that should be used to initiate the
                auth flow
            basic_auth_creds (str | Unset): Used when the Identify Provider requires basic authentication. This is usually a
                requirement around custom third party Identify Providers in dev/stage
            basic_auth_host (str | Unset): Used when the Identify Provider requires basic authentication. This is usually a
                requirement around custom third party Identify Providers in dev/stage
            color (str | Unset): The color used when displaying the auth provider in the UI
            content_domain (str | Unset): A comma separated list of domains that the Identity Providers Access Token should
                be sent to when the app communicates with an endpoint on the domain.
                when the app communicates with an endpoint on the domain.
            icon (str | Unset): AuthProvider's icon.
            id (UUID | Unset): Unique identifier for the resource.
            is_global (bool | Unset): Dictates whether an AuthProvider is globally scoped. Globally scoped auth providers do
                not require an AuthProviderContext, unlike normal login AuthProviders.
            login_cookie_host (str | Unset): When a user logs out in the app, it will clear all the cookies on the
                login_cookie_host for each auth
                provider associated with the app. We currently only use this for enterprise auth providers like Ligonier
                and Wild at Heart that have web views in the app with protected content, along with giving, for when an
                end-user decides to log out, and we want to clear their cookies in the web view.
            override_change_email_url (str | Unset): A URL the app can use to allow changing of an email at a custom
                Identity Provider.
            override_change_password_url (str | Unset): A URL the app can use to allow changing of a users password at a
                custom Identity Provider.
            platforms (str | Unset): A comma separated list of allowed platforms used to help filter configurations for
                specific platforms and platform versions. The filtering should occur in the feeds project. Currently allowed
                values can include web, ios and android, but more platform types can be added in the future. The order of the
                items in the list doesn't matter. If this value is null or empty (the default), then it's assumed that this
                AuthProvider is allowed for any and all platform types.
            service_key (str | Unset): The key used when communicating with the Identity Provider.
            service_name (str | Unset): The name that identifies this auth provider. This is used to map the auth provider
                to a class in GO.
            service_secret (str | Unset): The secret used when communicating with the Identity Provider.
            title (str | Unset): The title used when displaying the auth provider in the UI
            trusted_login_service (bool | Unset): When a user logs in with this Identity Provider but has previously logged
                in with a different identify provider using the same email address, then, IF the service is considered trusted,
                the accounts will be linked. If the Auth Provider is not considered trusted, we will not link the accounts.
                 Default: False.
            verified_login (bool | Unset): A flag attached to the access token that is used by our giving system to
                determine if the login provider can be trusted
                 Default: False.
    """

    auth_handler: str | Unset = UNSET
    basic_auth_creds: str | Unset = UNSET
    basic_auth_host: str | Unset = UNSET
    color: str | Unset = UNSET
    content_domain: str | Unset = UNSET
    icon: str | Unset = UNSET
    id: UUID | Unset = UNSET
    is_global: bool | Unset = UNSET
    login_cookie_host: str | Unset = UNSET
    override_change_email_url: str | Unset = UNSET
    override_change_password_url: str | Unset = UNSET
    platforms: str | Unset = UNSET
    service_key: str | Unset = UNSET
    service_name: str | Unset = UNSET
    service_secret: str | Unset = UNSET
    title: str | Unset = UNSET
    trusted_login_service: bool | Unset = False
    verified_login: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_handler = self.auth_handler

        basic_auth_creds = self.basic_auth_creds

        basic_auth_host = self.basic_auth_host

        color = self.color

        content_domain = self.content_domain

        icon = self.icon

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        is_global = self.is_global

        login_cookie_host = self.login_cookie_host

        override_change_email_url = self.override_change_email_url

        override_change_password_url = self.override_change_password_url

        platforms = self.platforms

        service_key = self.service_key

        service_name = self.service_name

        service_secret = self.service_secret

        title = self.title

        trusted_login_service = self.trusted_login_service

        verified_login = self.verified_login

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_handler is not UNSET:
            field_dict["auth_handler"] = auth_handler
        if basic_auth_creds is not UNSET:
            field_dict["basic_auth_creds"] = basic_auth_creds
        if basic_auth_host is not UNSET:
            field_dict["basic_auth_host"] = basic_auth_host
        if color is not UNSET:
            field_dict["color"] = color
        if content_domain is not UNSET:
            field_dict["content_domain"] = content_domain
        if icon is not UNSET:
            field_dict["icon"] = icon
        if id is not UNSET:
            field_dict["id"] = id
        if is_global is not UNSET:
            field_dict["is_global"] = is_global
        if login_cookie_host is not UNSET:
            field_dict["login_cookie_host"] = login_cookie_host
        if override_change_email_url is not UNSET:
            field_dict["override_change_email_url"] = override_change_email_url
        if override_change_password_url is not UNSET:
            field_dict["override_change_password_url"] = override_change_password_url
        if platforms is not UNSET:
            field_dict["platforms"] = platforms
        if service_key is not UNSET:
            field_dict["service_key"] = service_key
        if service_name is not UNSET:
            field_dict["service_name"] = service_name
        if service_secret is not UNSET:
            field_dict["service_secret"] = service_secret
        if title is not UNSET:
            field_dict["title"] = title
        if trusted_login_service is not UNSET:
            field_dict["trusted_login_service"] = trusted_login_service
        if verified_login is not UNSET:
            field_dict["verified_login"] = verified_login

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auth_handler = d.pop("auth_handler", UNSET)

        basic_auth_creds = d.pop("basic_auth_creds", UNSET)

        basic_auth_host = d.pop("basic_auth_host", UNSET)

        color = d.pop("color", UNSET)

        content_domain = d.pop("content_domain", UNSET)

        icon = d.pop("icon", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        is_global = d.pop("is_global", UNSET)

        login_cookie_host = d.pop("login_cookie_host", UNSET)

        override_change_email_url = d.pop("override_change_email_url", UNSET)

        override_change_password_url = d.pop("override_change_password_url", UNSET)

        platforms = d.pop("platforms", UNSET)

        service_key = d.pop("service_key", UNSET)

        service_name = d.pop("service_name", UNSET)

        service_secret = d.pop("service_secret", UNSET)

        title = d.pop("title", UNSET)

        trusted_login_service = d.pop("trusted_login_service", UNSET)

        verified_login = d.pop("verified_login", UNSET)

        auth_provider = cls(
            auth_handler=auth_handler,
            basic_auth_creds=basic_auth_creds,
            basic_auth_host=basic_auth_host,
            color=color,
            content_domain=content_domain,
            icon=icon,
            id=id,
            is_global=is_global,
            login_cookie_host=login_cookie_host,
            override_change_email_url=override_change_email_url,
            override_change_password_url=override_change_password_url,
            platforms=platforms,
            service_key=service_key,
            service_name=service_name,
            service_secret=service_secret,
            title=title,
            trusted_login_service=trusted_login_service,
            verified_login=verified_login,
        )

        auth_provider.additional_properties = d
        return auth_provider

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

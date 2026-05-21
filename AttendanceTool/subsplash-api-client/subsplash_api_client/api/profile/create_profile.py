from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.profile_request import ProfileRequest
from ...models.profile_response import ProfileResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProfileRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/people/v1/profiles",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProfileResponse | None:
    if response.status_code == 201:
        response_201 = ProfileResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProfileResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Response[Error | ProfileResponse]:
    """Create a Profile

     Adds a new Profile. Note that duplicate profiles per EndUser and Org are not allowed.

    As noted in the request schema, callers must provide an embedded `end-user`
    object. Providing properties (first_name, last_name, email, etc.) without an ID
    is, however, permitted and will create a new EndUser if one does not already
    exist. An existing EndUser will be found via the following criteria:

    1. Find an EndUser with the provided `end-user.email`.
    2. If none found, find one that matches the phone number, first name, and last
       name.
    3. If none found, create a new one.

    `address` may similarly be provided without an ID to auto-create one.

    Any created EndUser or Address will be returned in the response and in the pubsub
    created event.

    <h3>Adding the Profile as a household member</h3>

    1. If the profile is being added as a household member, the request body must include the
    `household_role` and the `_embedded.household.id` field.
    2. If there are already 20 members in the household, the service will return an error.

    <h3>Adding a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when creating a
    profile.
      However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will
      be accepted. However, if both fields are provided, an error will be returned.

    Args:
        body (ProfileRequest | Unset): The Profile is a resource that represents an organization's
            view of an EndUser. The data in this resource is completely owned by the
            client/organization, and edits are allowed by admins of the org.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProfileResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Error | ProfileResponse | None:
    """Create a Profile

     Adds a new Profile. Note that duplicate profiles per EndUser and Org are not allowed.

    As noted in the request schema, callers must provide an embedded `end-user`
    object. Providing properties (first_name, last_name, email, etc.) without an ID
    is, however, permitted and will create a new EndUser if one does not already
    exist. An existing EndUser will be found via the following criteria:

    1. Find an EndUser with the provided `end-user.email`.
    2. If none found, find one that matches the phone number, first name, and last
       name.
    3. If none found, create a new one.

    `address` may similarly be provided without an ID to auto-create one.

    Any created EndUser or Address will be returned in the response and in the pubsub
    created event.

    <h3>Adding the Profile as a household member</h3>

    1. If the profile is being added as a household member, the request body must include the
    `household_role` and the `_embedded.household.id` field.
    2. If there are already 20 members in the household, the service will return an error.

    <h3>Adding a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when creating a
    profile.
      However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will
      be accepted. However, if both fields are provided, an error will be returned.

    Args:
        body (ProfileRequest | Unset): The Profile is a resource that represents an organization's
            view of an EndUser. The data in this resource is completely owned by the
            client/organization, and edits are allowed by admins of the org.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProfileResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Response[Error | ProfileResponse]:
    """Create a Profile

     Adds a new Profile. Note that duplicate profiles per EndUser and Org are not allowed.

    As noted in the request schema, callers must provide an embedded `end-user`
    object. Providing properties (first_name, last_name, email, etc.) without an ID
    is, however, permitted and will create a new EndUser if one does not already
    exist. An existing EndUser will be found via the following criteria:

    1. Find an EndUser with the provided `end-user.email`.
    2. If none found, find one that matches the phone number, first name, and last
       name.
    3. If none found, create a new one.

    `address` may similarly be provided without an ID to auto-create one.

    Any created EndUser or Address will be returned in the response and in the pubsub
    created event.

    <h3>Adding the Profile as a household member</h3>

    1. If the profile is being added as a household member, the request body must include the
    `household_role` and the `_embedded.household.id` field.
    2. If there are already 20 members in the household, the service will return an error.

    <h3>Adding a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when creating a
    profile.
      However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will
      be accepted. However, if both fields are provided, an error will be returned.

    Args:
        body (ProfileRequest | Unset): The Profile is a resource that represents an organization's
            view of an EndUser. The data in this resource is completely owned by the
            client/organization, and edits are allowed by admins of the org.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProfileResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Error | ProfileResponse | None:
    """Create a Profile

     Adds a new Profile. Note that duplicate profiles per EndUser and Org are not allowed.

    As noted in the request schema, callers must provide an embedded `end-user`
    object. Providing properties (first_name, last_name, email, etc.) without an ID
    is, however, permitted and will create a new EndUser if one does not already
    exist. An existing EndUser will be found via the following criteria:

    1. Find an EndUser with the provided `end-user.email`.
    2. If none found, find one that matches the phone number, first name, and last
       name.
    3. If none found, create a new one.

    `address` may similarly be provided without an ID to auto-create one.

    Any created EndUser or Address will be returned in the response and in the pubsub
    created event.

    <h3>Adding the Profile as a household member</h3>

    1. If the profile is being added as a household member, the request body must include the
    `household_role` and the `_embedded.household.id` field.
    2. If there are already 20 members in the household, the service will return an error.

    <h3>Adding a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when creating a
    profile.
      However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will
      be accepted. However, if both fields are provided, an error will be returned.

    Args:
        body (ProfileRequest | Unset): The Profile is a resource that represents an organization's
            view of an EndUser. The data in this resource is completely owned by the
            client/organization, and edits are allowed by admins of the org.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProfileResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

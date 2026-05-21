from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.profile_request import ProfileRequest
from ...models.profile_response import ProfileResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ProfileRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/people/v1/profiles/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProfileResponse | None:
    if response.status_code == 200:
        response_200 = ProfileResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Response[Error | ProfileResponse]:
    r"""Update a Profile

     Updates a profile resource.

    <h3>Updating Profile's status</h3>

      1. If you would like to update just the profile status (without validating the profile), please
    use the [/profiles/{id}/status](/#operation/UpdateProfileStatus) endpoint.
      2. Updating the status to `merged`, `gdpr` or `fraud` is not allowed through this endpoint nor
    through the [/profiles/{id}/status](/#operation/UpdateProfileStatus)  endpoint. To update a profile
    status to \"gdpr\" or \"fraud\" please use the [/account-deletion-request](https://api-
    docs.subsplash.net/end-user-auth/#tag/AccountDeletionRequest) endpoint so all appropriate actions
    are taken per the agreement with Apple. To update a profile status to `merged` please use [merge
    service](https://api-docs.subsplash.net/merge/#tag/MergeJob/operation/CreateMergeJob).
      3. If the profile status is updated to `archived`, the profile will be removed from any household
    it is associated with.

    <h3>Updating a Profile's address</h3>

    There are a 2 ways to update the address of the Profile.
      1. Send a Address ID. If an `address.id` is provided, the service will attempt to look up and
    attach the requested address to the Profile.<br />
        <b>Note</b>: The service will throw an error if there is an issue linking the address to
    profile.
      2. Send Address fields without an ID. If an addresses fields are populated without an ID, the
    service will create a new address and attach it to the Profile.<br />
        <b>Note</b>: If an ID is provided, the fields will be ignored.

    <h3>Updating a Profile's houshold</h3>

    This endpoint also can be used to add/remove this profile to/from a household with the following
    requests bodies.

    <h4>Removing the profile from a household</h4>

    ```
    {
        \"_embedded\": {
            \"household\": null
        }
    }
    ```

    <h4>Adding the profile to a household</h4>

    ```
    {
        \"household_role\": \"parent\"
        \"_embedded\": {
            \"household\":{
                \"id\": \"11111111-1111-1111-1111-111111111111\"
            }
        }
    }
    ```

    **Note**: When adding a profile to a household, the request body **must** set the `household_role`
    to a valid value according to the request body schema below.

    <h3>Updating a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when updating a
    profile. However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will be accepted. However, if both fields are provided, an error will be returned.

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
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
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Error | ProfileResponse | None:
    r"""Update a Profile

     Updates a profile resource.

    <h3>Updating Profile's status</h3>

      1. If you would like to update just the profile status (without validating the profile), please
    use the [/profiles/{id}/status](/#operation/UpdateProfileStatus) endpoint.
      2. Updating the status to `merged`, `gdpr` or `fraud` is not allowed through this endpoint nor
    through the [/profiles/{id}/status](/#operation/UpdateProfileStatus)  endpoint. To update a profile
    status to \"gdpr\" or \"fraud\" please use the [/account-deletion-request](https://api-
    docs.subsplash.net/end-user-auth/#tag/AccountDeletionRequest) endpoint so all appropriate actions
    are taken per the agreement with Apple. To update a profile status to `merged` please use [merge
    service](https://api-docs.subsplash.net/merge/#tag/MergeJob/operation/CreateMergeJob).
      3. If the profile status is updated to `archived`, the profile will be removed from any household
    it is associated with.

    <h3>Updating a Profile's address</h3>

    There are a 2 ways to update the address of the Profile.
      1. Send a Address ID. If an `address.id` is provided, the service will attempt to look up and
    attach the requested address to the Profile.<br />
        <b>Note</b>: The service will throw an error if there is an issue linking the address to
    profile.
      2. Send Address fields without an ID. If an addresses fields are populated without an ID, the
    service will create a new address and attach it to the Profile.<br />
        <b>Note</b>: If an ID is provided, the fields will be ignored.

    <h3>Updating a Profile's houshold</h3>

    This endpoint also can be used to add/remove this profile to/from a household with the following
    requests bodies.

    <h4>Removing the profile from a household</h4>

    ```
    {
        \"_embedded\": {
            \"household\": null
        }
    }
    ```

    <h4>Adding the profile to a household</h4>

    ```
    {
        \"household_role\": \"parent\"
        \"_embedded\": {
            \"household\":{
                \"id\": \"11111111-1111-1111-1111-111111111111\"
            }
        }
    }
    ```

    **Note**: When adding a profile to a household, the request body **must** set the `household_role`
    to a valid value according to the request body schema below.

    <h3>Updating a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when updating a
    profile. However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will be accepted. However, if both fields are provided, an error will be returned.

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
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
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Response[Error | ProfileResponse]:
    r"""Update a Profile

     Updates a profile resource.

    <h3>Updating Profile's status</h3>

      1. If you would like to update just the profile status (without validating the profile), please
    use the [/profiles/{id}/status](/#operation/UpdateProfileStatus) endpoint.
      2. Updating the status to `merged`, `gdpr` or `fraud` is not allowed through this endpoint nor
    through the [/profiles/{id}/status](/#operation/UpdateProfileStatus)  endpoint. To update a profile
    status to \"gdpr\" or \"fraud\" please use the [/account-deletion-request](https://api-
    docs.subsplash.net/end-user-auth/#tag/AccountDeletionRequest) endpoint so all appropriate actions
    are taken per the agreement with Apple. To update a profile status to `merged` please use [merge
    service](https://api-docs.subsplash.net/merge/#tag/MergeJob/operation/CreateMergeJob).
      3. If the profile status is updated to `archived`, the profile will be removed from any household
    it is associated with.

    <h3>Updating a Profile's address</h3>

    There are a 2 ways to update the address of the Profile.
      1. Send a Address ID. If an `address.id` is provided, the service will attempt to look up and
    attach the requested address to the Profile.<br />
        <b>Note</b>: The service will throw an error if there is an issue linking the address to
    profile.
      2. Send Address fields without an ID. If an addresses fields are populated without an ID, the
    service will create a new address and attach it to the Profile.<br />
        <b>Note</b>: If an ID is provided, the fields will be ignored.

    <h3>Updating a Profile's houshold</h3>

    This endpoint also can be used to add/remove this profile to/from a household with the following
    requests bodies.

    <h4>Removing the profile from a household</h4>

    ```
    {
        \"_embedded\": {
            \"household\": null
        }
    }
    ```

    <h4>Adding the profile to a household</h4>

    ```
    {
        \"household_role\": \"parent\"
        \"_embedded\": {
            \"household\":{
                \"id\": \"11111111-1111-1111-1111-111111111111\"
            }
        }
    }
    ```

    **Note**: When adding a profile to a household, the request body **must** set the `household_role`
    to a valid value according to the request body schema below.

    <h3>Updating a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when updating a
    profile. However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will be accepted. However, if both fields are provided, an error will be returned.

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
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
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ProfileRequest | Unset = UNSET,
) -> Error | ProfileResponse | None:
    r"""Update a Profile

     Updates a profile resource.

    <h3>Updating Profile's status</h3>

      1. If you would like to update just the profile status (without validating the profile), please
    use the [/profiles/{id}/status](/#operation/UpdateProfileStatus) endpoint.
      2. Updating the status to `merged`, `gdpr` or `fraud` is not allowed through this endpoint nor
    through the [/profiles/{id}/status](/#operation/UpdateProfileStatus)  endpoint. To update a profile
    status to \"gdpr\" or \"fraud\" please use the [/account-deletion-request](https://api-
    docs.subsplash.net/end-user-auth/#tag/AccountDeletionRequest) endpoint so all appropriate actions
    are taken per the agreement with Apple. To update a profile status to `merged` please use [merge
    service](https://api-docs.subsplash.net/merge/#tag/MergeJob/operation/CreateMergeJob).
      3. If the profile status is updated to `archived`, the profile will be removed from any household
    it is associated with.

    <h3>Updating a Profile's address</h3>

    There are a 2 ways to update the address of the Profile.
      1. Send a Address ID. If an `address.id` is provided, the service will attempt to look up and
    attach the requested address to the Profile.<br />
        <b>Note</b>: The service will throw an error if there is an issue linking the address to
    profile.
      2. Send Address fields without an ID. If an addresses fields are populated without an ID, the
    service will create a new address and attach it to the Profile.<br />
        <b>Note</b>: If an ID is provided, the fields will be ignored.

    <h3>Updating a Profile's houshold</h3>

    This endpoint also can be used to add/remove this profile to/from a household with the following
    requests bodies.

    <h4>Removing the profile from a household</h4>

    ```
    {
        \"_embedded\": {
            \"household\": null
        }
    }
    ```

    <h4>Adding the profile to a household</h4>

    ```
    {
        \"household_role\": \"parent\"
        \"_embedded\": {
            \"household\":{
                \"id\": \"11111111-1111-1111-1111-111111111111\"
            }
        }
    }
    ```

    **Note**: When adding a profile to a household, the request body **must** set the `household_role`
    to a valid value according to the request body schema below.

    <h3>Updating a Profile's grade/graduation year</h3>

    1. Either of the fields `graduation_year` or `academic_grade` will be accepted when updating a
    profile. However, if both fields are provided, an error will be returned.
    2. If an `academic_grade` object is provided, either `academic_grade.value` or `academic_grade.name`
    will be accepted. However, if both fields are provided, an error will be returned.

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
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
            id=id,
            client=client,
            body=body,
        )
    ).parsed

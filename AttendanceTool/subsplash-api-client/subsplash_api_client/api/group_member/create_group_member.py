from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.group_member import GroupMember
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: GroupMember | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/groups/v1/group-members",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GroupMember | None:
    if response.status_code == 201:
        response_201 = GroupMember.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GroupMember]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GroupMember | Unset = UNSET,
) -> Response[Error | GroupMember]:
    """Create a GroupMember

     Adds a new GroupMember. Note that first_name and last_name are automatically pulled from the profile
    associated with the end_user.

    Args:
        body (GroupMember | Unset): A GroupMember represents an individual member of a Group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GroupMember]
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
    body: GroupMember | Unset = UNSET,
) -> Error | GroupMember | None:
    """Create a GroupMember

     Adds a new GroupMember. Note that first_name and last_name are automatically pulled from the profile
    associated with the end_user.

    Args:
        body (GroupMember | Unset): A GroupMember represents an individual member of a Group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GroupMember
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GroupMember | Unset = UNSET,
) -> Response[Error | GroupMember]:
    """Create a GroupMember

     Adds a new GroupMember. Note that first_name and last_name are automatically pulled from the profile
    associated with the end_user.

    Args:
        body (GroupMember | Unset): A GroupMember represents an individual member of a Group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GroupMember]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: GroupMember | Unset = UNSET,
) -> Error | GroupMember | None:
    """Create a GroupMember

     Adds a new GroupMember. Note that first_name and last_name are automatically pulled from the profile
    associated with the end_user.

    Args:
        body (GroupMember | Unset): A GroupMember represents an individual member of a Group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GroupMember
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

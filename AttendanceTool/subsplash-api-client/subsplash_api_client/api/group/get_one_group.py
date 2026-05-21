from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_one_group_fieldsgroup_type_0 import (
    GetOneGroupFieldsgroupType0,
)
from ...models.get_one_group_include_type_0 import GetOneGroupIncludeType0
from ...models.group import Group
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    include: GetOneGroupIncludeType0 | Unset = UNSET,
    fieldsgroup: GetOneGroupFieldsgroupType0 | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_include: str | Unset
    if isinstance(include, Unset):
        json_include = UNSET
    else:
        json_include = include

    params["include"] = json_include

    json_fieldsgroup: str | Unset
    if isinstance(fieldsgroup, Unset):
        json_fieldsgroup = UNSET
    else:
        json_fieldsgroup = fieldsgroup

    params["fields[group]"] = json_fieldsgroup

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/groups/v1/groups/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Group | None:
    if response.status_code == 200:
        response_200 = Group.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Group]:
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
    include: GetOneGroupIncludeType0 | Unset = UNSET,
    fieldsgroup: GetOneGroupFieldsgroupType0 | Unset = UNSET,
) -> Response[Error | Group]:
    """Get one Group

     This endpoint returns the Groups designated by the provided id.

    Args:
        id (UUID):
        include (GetOneGroupIncludeType0 | Unset):
        fieldsgroup (GetOneGroupFieldsgroupType0 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
    """

    kwargs = _get_kwargs(
        id=id,
        include=include,
        fieldsgroup=fieldsgroup,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: GetOneGroupIncludeType0 | Unset = UNSET,
    fieldsgroup: GetOneGroupFieldsgroupType0 | Unset = UNSET,
) -> Error | Group | None:
    """Get one Group

     This endpoint returns the Groups designated by the provided id.

    Args:
        id (UUID):
        include (GetOneGroupIncludeType0 | Unset):
        fieldsgroup (GetOneGroupFieldsgroupType0 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Group
    """

    return sync_detailed(
        id=id,
        client=client,
        include=include,
        fieldsgroup=fieldsgroup,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: GetOneGroupIncludeType0 | Unset = UNSET,
    fieldsgroup: GetOneGroupFieldsgroupType0 | Unset = UNSET,
) -> Response[Error | Group]:
    """Get one Group

     This endpoint returns the Groups designated by the provided id.

    Args:
        id (UUID):
        include (GetOneGroupIncludeType0 | Unset):
        fieldsgroup (GetOneGroupFieldsgroupType0 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
    """

    kwargs = _get_kwargs(
        id=id,
        include=include,
        fieldsgroup=fieldsgroup,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: GetOneGroupIncludeType0 | Unset = UNSET,
    fieldsgroup: GetOneGroupFieldsgroupType0 | Unset = UNSET,
) -> Error | Group | None:
    """Get one Group

     This endpoint returns the Groups designated by the provided id.

    Args:
        id (UUID):
        include (GetOneGroupIncludeType0 | Unset):
        fieldsgroup (GetOneGroupFieldsgroupType0 | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Group
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            include=include,
            fieldsgroup=fieldsgroup,
        )
    ).parsed

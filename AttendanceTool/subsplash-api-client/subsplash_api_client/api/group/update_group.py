from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.group import Group
from ...models.update_group_fieldsgroup_type_0 import UpdateGroupFieldsgroupType0
from ...models.update_group_include_type_0 import UpdateGroupIncludeType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: Group | Unset = UNSET,
    include: Unset | UpdateGroupIncludeType0 = UNSET,
    fieldsgroup: Unset | UpdateGroupFieldsgroupType0 = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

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
        "method": "patch",
        "url": "/groups/v1/groups/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Group | None:
    if response.status_code == 200:
        response_200 = Group.from_dict(response.json())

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
    body: Group | Unset = UNSET,
    include: Unset | UpdateGroupIncludeType0 = UNSET,
    fieldsgroup: Unset | UpdateGroupFieldsgroupType0 = UNSET,
) -> Response[Error | Group]:
    """Update a Group

     This endpoint updates a group based on the provided request JSON body.

    Args:
        id (UUID):
        include (Unset | UpdateGroupIncludeType0):
        fieldsgroup (Unset | UpdateGroupFieldsgroupType0):
        body (Group | Unset): A Group object represent a group of GroupMembers

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: Group | Unset = UNSET,
    include: Unset | UpdateGroupIncludeType0 = UNSET,
    fieldsgroup: Unset | UpdateGroupFieldsgroupType0 = UNSET,
) -> Error | Group | None:
    """Update a Group

     This endpoint updates a group based on the provided request JSON body.

    Args:
        id (UUID):
        include (Unset | UpdateGroupIncludeType0):
        fieldsgroup (Unset | UpdateGroupFieldsgroupType0):
        body (Group | Unset): A Group object represent a group of GroupMembers

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Group
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        include=include,
        fieldsgroup=fieldsgroup,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Group | Unset = UNSET,
    include: Unset | UpdateGroupIncludeType0 = UNSET,
    fieldsgroup: Unset | UpdateGroupFieldsgroupType0 = UNSET,
) -> Response[Error | Group]:
    """Update a Group

     This endpoint updates a group based on the provided request JSON body.

    Args:
        id (UUID):
        include (Unset | UpdateGroupIncludeType0):
        fieldsgroup (Unset | UpdateGroupFieldsgroupType0):
        body (Group | Unset): A Group object represent a group of GroupMembers

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include=include,
        fieldsgroup=fieldsgroup,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Group | Unset = UNSET,
    include: Unset | UpdateGroupIncludeType0 = UNSET,
    fieldsgroup: Unset | UpdateGroupFieldsgroupType0 = UNSET,
) -> Error | Group | None:
    """Update a Group

     This endpoint updates a group based on the provided request JSON body.

    Args:
        id (UUID):
        include (Unset | UpdateGroupIncludeType0):
        fieldsgroup (Unset | UpdateGroupFieldsgroupType0):
        body (Group | Unset): A Group object represent a group of GroupMembers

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
            body=body,
            include=include,
            fieldsgroup=fieldsgroup,
        )
    ).parsed

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.media_series import MediaSeries
from ...models.update_media_series_include import UpdateMediaSeriesInclude
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: MediaSeries | Unset = UNSET,
    include: UpdateMediaSeriesInclude | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/media/v1/media-series/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MediaSeries | None:
    if response.status_code == 200:
        response_200 = MediaSeries.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MediaSeries]:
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
    body: MediaSeries | Unset = UNSET,
    include: UpdateMediaSeriesInclude | Unset = UNSET,
) -> Response[Any | MediaSeries]:
    """Update a MediaSeries

    Args:
        id (UUID):
        include (UpdateMediaSeriesInclude | Unset):
        body (MediaSeries | Unset): The Media Series type is used to contain a collection of Media
            Items.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MediaSeries]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include=include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MediaSeries | Unset = UNSET,
    include: UpdateMediaSeriesInclude | Unset = UNSET,
) -> Any | MediaSeries | None:
    """Update a MediaSeries

    Args:
        id (UUID):
        include (UpdateMediaSeriesInclude | Unset):
        body (MediaSeries | Unset): The Media Series type is used to contain a collection of Media
            Items.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MediaSeries
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        include=include,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MediaSeries | Unset = UNSET,
    include: UpdateMediaSeriesInclude | Unset = UNSET,
) -> Response[Any | MediaSeries]:
    """Update a MediaSeries

    Args:
        id (UUID):
        include (UpdateMediaSeriesInclude | Unset):
        body (MediaSeries | Unset): The Media Series type is used to contain a collection of Media
            Items.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MediaSeries]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MediaSeries | Unset = UNSET,
    include: UpdateMediaSeriesInclude | Unset = UNSET,
) -> Any | MediaSeries | None:
    """Update a MediaSeries

    Args:
        id (UUID):
        include (UpdateMediaSeriesInclude | Unset):
        body (MediaSeries | Unset): The Media Series type is used to contain a collection of Media
            Items.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MediaSeries
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            include=include,
        )
    ).parsed

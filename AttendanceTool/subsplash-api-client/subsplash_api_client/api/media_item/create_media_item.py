from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_media_item_body import CreateMediaItemBody
from ...models.create_media_item_include_item import CreateMediaItemIncludeItem
from ...models.error_response import ErrorResponse
from ...models.media_item import MediaItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateMediaItemBody | Unset = UNSET,
    include: list[CreateMediaItemIncludeItem] | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/media/v1/media-items",
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MediaItem | None:
    if response.status_code == 201:
        response_201 = MediaItem.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | MediaItem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMediaItemBody | Unset = UNSET,
    include: list[CreateMediaItemIncludeItem] | Unset = UNSET,
) -> Response[ErrorResponse | MediaItem]:
    """Create a MediaItem

     Adds a new MediaItem

    Args:
        include (list[CreateMediaItemIncludeItem] | Unset):
        body (CreateMediaItemBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MediaItem]
    """

    kwargs = _get_kwargs(
        body=body,
        include=include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMediaItemBody | Unset = UNSET,
    include: list[CreateMediaItemIncludeItem] | Unset = UNSET,
) -> ErrorResponse | MediaItem | None:
    """Create a MediaItem

     Adds a new MediaItem

    Args:
        include (list[CreateMediaItemIncludeItem] | Unset):
        body (CreateMediaItemBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MediaItem
    """

    return sync_detailed(
        client=client,
        body=body,
        include=include,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMediaItemBody | Unset = UNSET,
    include: list[CreateMediaItemIncludeItem] | Unset = UNSET,
) -> Response[ErrorResponse | MediaItem]:
    """Create a MediaItem

     Adds a new MediaItem

    Args:
        include (list[CreateMediaItemIncludeItem] | Unset):
        body (CreateMediaItemBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MediaItem]
    """

    kwargs = _get_kwargs(
        body=body,
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMediaItemBody | Unset = UNSET,
    include: list[CreateMediaItemIncludeItem] | Unset = UNSET,
) -> ErrorResponse | MediaItem | None:
    """Create a MediaItem

     Adds a new MediaItem

    Args:
        include (list[CreateMediaItemIncludeItem] | Unset):
        body (CreateMediaItemBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MediaItem
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            include=include,
        )
    ).parsed

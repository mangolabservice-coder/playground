from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response_public import ErrorResponsePublic
from ...models.json_web_key import JSONWebKey
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tokens/v1/keys/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponsePublic | JSONWebKey | None:
    if response.status_code == 200:
        response_200 = JSONWebKey.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponsePublic.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponsePublic.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponsePublic.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponsePublic.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponsePublic | JSONWebKey]:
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
) -> Response[ErrorResponsePublic | JSONWebKey]:
    """Get one Public Key

     Gets one Public Key (as a [JSONWebKey](https://datatracker.ietf.org/doc/html/rfc7517))
    identified by the ID in the request. Clients should use this endpoint
    when they receive a token with an unrecognized key ID (`kid`). This
    endpoint's responses may be cached indefinitely.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponsePublic | JSONWebKey]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponsePublic | JSONWebKey | None:
    """Get one Public Key

     Gets one Public Key (as a [JSONWebKey](https://datatracker.ietf.org/doc/html/rfc7517))
    identified by the ID in the request. Clients should use this endpoint
    when they receive a token with an unrecognized key ID (`kid`). This
    endpoint's responses may be cached indefinitely.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponsePublic | JSONWebKey
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponsePublic | JSONWebKey]:
    """Get one Public Key

     Gets one Public Key (as a [JSONWebKey](https://datatracker.ietf.org/doc/html/rfc7517))
    identified by the ID in the request. Clients should use this endpoint
    when they receive a token with an unrecognized key ID (`kid`). This
    endpoint's responses may be cached indefinitely.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponsePublic | JSONWebKey]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponsePublic | JSONWebKey | None:
    """Get one Public Key

     Gets one Public Key (as a [JSONWebKey](https://datatracker.ietf.org/doc/html/rfc7517))
    identified by the ID in the request. Clients should use this endpoint
    when they receive a token with an unrecognized key ID (`kid`). This
    endpoint's responses may be cached indefinitely.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponsePublic | JSONWebKey
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed

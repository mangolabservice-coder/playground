from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response_public import ErrorResponsePublic
from ...models.get_all_public_keys_response_200 import GetAllPublicKeysResponse200
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tokens/v1/keys",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponsePublic | GetAllPublicKeysResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllPublicKeysResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponsePublic.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponsePublic.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponsePublic.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ErrorResponsePublic.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponsePublic | GetAllPublicKeysResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponsePublic | GetAllPublicKeysResponse200]:
    """Get All Public Keys

     This endpoint lists all active public keys as a
    [JSONWebKeySet](https://tools.ietf.org/html/rfc7517#page-10).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponsePublic | GetAllPublicKeysResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponsePublic | GetAllPublicKeysResponse200 | None:
    """Get All Public Keys

     This endpoint lists all active public keys as a
    [JSONWebKeySet](https://tools.ietf.org/html/rfc7517#page-10).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponsePublic | GetAllPublicKeysResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponsePublic | GetAllPublicKeysResponse200]:
    """Get All Public Keys

     This endpoint lists all active public keys as a
    [JSONWebKeySet](https://tools.ietf.org/html/rfc7517#page-10).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponsePublic | GetAllPublicKeysResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponsePublic | GetAllPublicKeysResponse200 | None:
    """Get All Public Keys

     This endpoint lists all active public keys as a
    [JSONWebKeySet](https://tools.ietf.org/html/rfc7517#page-10).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponsePublic | GetAllPublicKeysResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed

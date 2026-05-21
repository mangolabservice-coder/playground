from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_one_payment_include import GetOnePaymentInclude
from ...models.payment import Payment
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    include: GetOnePaymentInclude | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/payments/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Payment | None:
    if response.status_code == 200:
        response_200 = Payment.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Payment]:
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
    include: GetOnePaymentInclude | Unset = UNSET,
) -> Response[Error | Payment]:
    """Get one Payment

     Retrieves a single Payment by ID

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        include (GetOnePaymentInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Payment]
    """

    kwargs = _get_kwargs(
        id=id,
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
    include: GetOnePaymentInclude | Unset = UNSET,
) -> Error | Payment | None:
    """Get one Payment

     Retrieves a single Payment by ID

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        include (GetOnePaymentInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Payment
    """

    return sync_detailed(
        id=id,
        client=client,
        include=include,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: GetOnePaymentInclude | Unset = UNSET,
) -> Response[Error | Payment]:
    """Get one Payment

     Retrieves a single Payment by ID

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        include (GetOnePaymentInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Payment]
    """

    kwargs = _get_kwargs(
        id=id,
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: GetOnePaymentInclude | Unset = UNSET,
) -> Error | Payment | None:
    """Get one Payment

     Retrieves a single Payment by ID

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        include (GetOnePaymentInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Payment
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            include=include,
        )
    ).parsed

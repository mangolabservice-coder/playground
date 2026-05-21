from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_all_donation_terminals_include_item import (
    GetAllDonationTerminalsIncludeItem,
)
from ...models.get_all_donation_terminals_response_200 import GetAllDonationTerminalsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterid: UUID | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    include: list[GetAllDonationTerminalsIncludeItem] | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[short_code]"] = filtershort_code

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/terminals",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetAllDonationTerminalsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllDonationTerminalsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | GetAllDonationTerminalsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    include: list[GetAllDonationTerminalsIncludeItem] | Unset = UNSET,
) -> Response[ErrorResponse | GetAllDonationTerminalsResponse200]:
    """List DonationTerminals

     Retrieves a list of donation terminals based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filtershort_code (str | Unset):
        include (list[GetAllDonationTerminalsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllDonationTerminalsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filtershort_code=filtershort_code,
        include=include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    include: list[GetAllDonationTerminalsIncludeItem] | Unset = UNSET,
) -> ErrorResponse | GetAllDonationTerminalsResponse200 | None:
    """List DonationTerminals

     Retrieves a list of donation terminals based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filtershort_code (str | Unset):
        include (list[GetAllDonationTerminalsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllDonationTerminalsResponse200
    """

    return sync_detailed(
        client=client,
        filterid=filterid,
        filtershort_code=filtershort_code,
        include=include,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    include: list[GetAllDonationTerminalsIncludeItem] | Unset = UNSET,
) -> Response[ErrorResponse | GetAllDonationTerminalsResponse200]:
    """List DonationTerminals

     Retrieves a list of donation terminals based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filtershort_code (str | Unset):
        include (list[GetAllDonationTerminalsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllDonationTerminalsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filtershort_code=filtershort_code,
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    include: list[GetAllDonationTerminalsIncludeItem] | Unset = UNSET,
) -> ErrorResponse | GetAllDonationTerminalsResponse200 | None:
    """List DonationTerminals

     Retrieves a list of donation terminals based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filtershort_code (str | Unset):
        include (list[GetAllDonationTerminalsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllDonationTerminalsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterid=filterid,
            filtershort_code=filtershort_code,
            include=include,
        )
    ).parsed

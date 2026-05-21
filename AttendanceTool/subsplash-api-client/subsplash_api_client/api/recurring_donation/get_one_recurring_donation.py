from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_one_recurring_donation_filterstatus import (
    GetOneRecurringDonationFilterstatus,
)
from ...models.get_one_recurring_donation_include_item import (
    GetOneRecurringDonationIncludeItem,
)
from ...models.recurring_donation import RecurringDonation
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    include: list[GetOneRecurringDonationIncludeItem] | Unset = UNSET,
    filterstatus: GetOneRecurringDonationFilterstatus | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recurring-donations/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RecurringDonation | None:
    if response.status_code == 200:
        response_200 = RecurringDonation.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RecurringDonation]:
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
    include: list[GetOneRecurringDonationIncludeItem] | Unset = UNSET,
    filterstatus: GetOneRecurringDonationFilterstatus | Unset = UNSET,
) -> Response[RecurringDonation]:
    """Get one RecurringDonation

     Retrieves detailed information about a specific recurring donation by its ID.

    Args:
        id (UUID):
        include (list[GetOneRecurringDonationIncludeItem] | Unset):
        filterstatus (GetOneRecurringDonationFilterstatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecurringDonation]
    """

    kwargs = _get_kwargs(
        id=id,
        include=include,
        filterstatus=filterstatus,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: list[GetOneRecurringDonationIncludeItem] | Unset = UNSET,
    filterstatus: GetOneRecurringDonationFilterstatus | Unset = UNSET,
) -> RecurringDonation | None:
    """Get one RecurringDonation

     Retrieves detailed information about a specific recurring donation by its ID.

    Args:
        id (UUID):
        include (list[GetOneRecurringDonationIncludeItem] | Unset):
        filterstatus (GetOneRecurringDonationFilterstatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecurringDonation
    """

    return sync_detailed(
        id=id,
        client=client,
        include=include,
        filterstatus=filterstatus,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: list[GetOneRecurringDonationIncludeItem] | Unset = UNSET,
    filterstatus: GetOneRecurringDonationFilterstatus | Unset = UNSET,
) -> Response[RecurringDonation]:
    """Get one RecurringDonation

     Retrieves detailed information about a specific recurring donation by its ID.

    Args:
        id (UUID):
        include (list[GetOneRecurringDonationIncludeItem] | Unset):
        filterstatus (GetOneRecurringDonationFilterstatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecurringDonation]
    """

    kwargs = _get_kwargs(
        id=id,
        include=include,
        filterstatus=filterstatus,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    include: list[GetOneRecurringDonationIncludeItem] | Unset = UNSET,
    filterstatus: GetOneRecurringDonationFilterstatus | Unset = UNSET,
) -> RecurringDonation | None:
    """Get one RecurringDonation

     Retrieves detailed information about a specific recurring donation by its ID.

    Args:
        id (UUID):
        include (list[GetOneRecurringDonationIncludeItem] | Unset):
        filterstatus (GetOneRecurringDonationFilterstatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecurringDonation
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            include=include,
            filterstatus=filterstatus,
        )
    ).parsed

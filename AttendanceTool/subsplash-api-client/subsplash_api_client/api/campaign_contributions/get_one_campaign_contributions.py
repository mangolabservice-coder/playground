from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_one_campaign_contributions_accept import (
    GetOneCampaignContributionsAccept,
)
from ...models.get_one_campaign_contributions_response_200 import GetOneCampaignContributionsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    accept: GetOneCampaignContributionsAccept | Unset = "application/hal+json",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept, Unset):
        headers["Accept"] = str(accept)

    params: dict[str, Any] = {}

    params["filter[org_key]"] = filterorg_key

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    params["filter[search]"] = filtersearch

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/campaigns/{id}/contributions".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetOneCampaignContributionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOneCampaignContributionsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | GetOneCampaignContributionsResponse200]:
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
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    accept: GetOneCampaignContributionsAccept | Unset = "application/hal+json",
) -> Response[Error | GetOneCampaignContributionsResponse200]:
    """Get one Campaign's Contributions

     Retrieves a list of contributions for a specific campaign.

    Args:
        id (UUID):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtersearch (str | Unset):
        accept (GetOneCampaignContributionsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOneCampaignContributionsResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtersearch=filtersearch,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    accept: GetOneCampaignContributionsAccept | Unset = "application/hal+json",
) -> Error | GetOneCampaignContributionsResponse200 | None:
    """Get one Campaign's Contributions

     Retrieves a list of contributions for a specific campaign.

    Args:
        id (UUID):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtersearch (str | Unset):
        accept (GetOneCampaignContributionsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOneCampaignContributionsResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtersearch=filtersearch,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    accept: GetOneCampaignContributionsAccept | Unset = "application/hal+json",
) -> Response[Error | GetOneCampaignContributionsResponse200]:
    """Get one Campaign's Contributions

     Retrieves a list of contributions for a specific campaign.

    Args:
        id (UUID):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtersearch (str | Unset):
        accept (GetOneCampaignContributionsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOneCampaignContributionsResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtersearch=filtersearch,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    accept: GetOneCampaignContributionsAccept | Unset = "application/hal+json",
) -> Error | GetOneCampaignContributionsResponse200 | None:
    """Get one Campaign's Contributions

     Retrieves a list of contributions for a specific campaign.

    Args:
        id (UUID):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtersearch (str | Unset):
        accept (GetOneCampaignContributionsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOneCampaignContributionsResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            filterorg_key=filterorg_key,
            filterend_user_id=filterend_user_id,
            filtersearch=filtersearch,
            accept=accept,
        )
    ).parsed

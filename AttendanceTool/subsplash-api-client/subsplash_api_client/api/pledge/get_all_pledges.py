import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_all_pledges_include_item import GetAllPledgesIncludeItem
from ...models.get_all_pledges_response_200 import GetAllPledgesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    include: list[GetAllPledgesIncludeItem] | Unset = UNSET,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params["filter[org_key]"] = filterorg_key

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    json_filtercampaign_id: str | Unset = UNSET
    if not isinstance(filtercampaign_id, Unset):
        json_filtercampaign_id = str(filtercampaign_id)
    params["filter[campaign.id]"] = json_filtercampaign_id

    json_filtercreated_at: str | Unset = UNSET
    if not isinstance(filtercreated_at, Unset):
        json_filtercreated_at = filtercreated_at.isoformat()
    params["filter[created_at]"] = json_filtercreated_at

    json_filterupdated_at: str | Unset = UNSET
    if not isinstance(filterupdated_at, Unset):
        json_filterupdated_at = filterupdated_at.isoformat()
    params["filter[updated_at]"] = json_filterupdated_at

    params["page[number]"] = pagenumber

    params["page[size]"] = pagesize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/pledges",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetAllPledgesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllPledgesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | GetAllPledgesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: list[GetAllPledgesIncludeItem] | Unset = UNSET,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Response[Error | GetAllPledgesResponse200]:
    """List Pledges

     This endpoint returns a list of pledges based on the given filters and sorts.

    Args:
        include (list[GetAllPledgesIncludeItem] | Unset):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtercampaign_id (UUID | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllPledgesResponse200]
    """

    kwargs = _get_kwargs(
        include=include,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtercampaign_id=filtercampaign_id,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        pagenumber=pagenumber,
        pagesize=pagesize,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    include: list[GetAllPledgesIncludeItem] | Unset = UNSET,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Error | GetAllPledgesResponse200 | None:
    """List Pledges

     This endpoint returns a list of pledges based on the given filters and sorts.

    Args:
        include (list[GetAllPledgesIncludeItem] | Unset):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtercampaign_id (UUID | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllPledgesResponse200
    """

    return sync_detailed(
        client=client,
        include=include,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtercampaign_id=filtercampaign_id,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        pagenumber=pagenumber,
        pagesize=pagesize,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: list[GetAllPledgesIncludeItem] | Unset = UNSET,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Response[Error | GetAllPledgesResponse200]:
    """List Pledges

     This endpoint returns a list of pledges based on the given filters and sorts.

    Args:
        include (list[GetAllPledgesIncludeItem] | Unset):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtercampaign_id (UUID | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllPledgesResponse200]
    """

    kwargs = _get_kwargs(
        include=include,
        filterorg_key=filterorg_key,
        filterend_user_id=filterend_user_id,
        filtercampaign_id=filtercampaign_id,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        pagenumber=pagenumber,
        pagesize=pagesize,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    include: list[GetAllPledgesIncludeItem] | Unset = UNSET,
    filterorg_key: str,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Error | GetAllPledgesResponse200 | None:
    """List Pledges

     This endpoint returns a list of pledges based on the given filters and sorts.

    Args:
        include (list[GetAllPledgesIncludeItem] | Unset):
        filterorg_key (str):
        filterend_user_id (UUID | Unset):
        filtercampaign_id (UUID | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllPledgesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            include=include,
            filterorg_key=filterorg_key,
            filterend_user_id=filterend_user_id,
            filtercampaign_id=filtercampaign_id,
            filtercreated_at=filtercreated_at,
            filterupdated_at=filterupdated_at,
            pagenumber=pagenumber,
            pagesize=pagesize,
        )
    ).parsed

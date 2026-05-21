import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_all_campaigns_collection_total import (
    GetAllCampaignsCollectionTotal,
)
from ...models.get_all_campaigns_filterstate import GetAllCampaignsFilterstate
from ...models.get_all_campaigns_include_item import GetAllCampaignsIncludeItem
from ...models.get_all_campaigns_response_200 import GetAllCampaignsResponse200
from ...models.get_all_campaigns_sort_type_0 import GetAllCampaignsSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterorg_key: str,
    filtertitle: str | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filterstart_date_min: datetime.datetime | Unset = UNSET,
    filterstart_date_max: datetime.datetime | Unset = UNSET,
    filterend_date_min: datetime.datetime | Unset = UNSET,
    filterend_date_max: datetime.datetime | Unset = UNSET,
    filterstate: GetAllCampaignsFilterstate | Unset = UNSET,
    sort: GetAllCampaignsSortType0 | Unset = UNSET,
    include: list[GetAllCampaignsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllCampaignsCollectionTotal | Unset = "omit",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(collection_total, Unset):
        headers["Collection-Total"] = str(collection_total)

    params: dict[str, Any] = {}

    params["filter[org_key]"] = filterorg_key

    params["filter[title]"] = filtertitle

    json_filtercampaign_id: str | Unset = UNSET
    if not isinstance(filtercampaign_id, Unset):
        json_filtercampaign_id = str(filtercampaign_id)
    params["filter[campaign.id]"] = json_filtercampaign_id

    json_filterstart_date_min: str | Unset = UNSET
    if not isinstance(filterstart_date_min, Unset):
        json_filterstart_date_min = filterstart_date_min.isoformat()
    params["filter[start_date.min]"] = json_filterstart_date_min

    json_filterstart_date_max: str | Unset = UNSET
    if not isinstance(filterstart_date_max, Unset):
        json_filterstart_date_max = filterstart_date_max.isoformat()
    params["filter[start_date.max]"] = json_filterstart_date_max

    json_filterend_date_min: str | Unset = UNSET
    if not isinstance(filterend_date_min, Unset):
        json_filterend_date_min = filterend_date_min.isoformat()
    params["filter[end_date.min]"] = json_filterend_date_min

    json_filterend_date_max: str | Unset = UNSET
    if not isinstance(filterend_date_max, Unset):
        json_filterend_date_max = filterend_date_max.isoformat()
    params["filter[end_date.max]"] = json_filterend_date_max

    json_filterstate: str | Unset = UNSET
    if not isinstance(filterstate, Unset):
        json_filterstate = filterstate

    params["filter[state]"] = json_filterstate

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort

    params["sort"] = json_sort

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params["page[number]"] = pagenumber

    params["page[size]"] = pagesize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/campaigns",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetAllCampaignsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllCampaignsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetAllCampaignsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filtertitle: str | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filterstart_date_min: datetime.datetime | Unset = UNSET,
    filterstart_date_max: datetime.datetime | Unset = UNSET,
    filterend_date_min: datetime.datetime | Unset = UNSET,
    filterend_date_max: datetime.datetime | Unset = UNSET,
    filterstate: GetAllCampaignsFilterstate | Unset = UNSET,
    sort: GetAllCampaignsSortType0 | Unset = UNSET,
    include: list[GetAllCampaignsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllCampaignsCollectionTotal | Unset = "omit",
) -> Response[GetAllCampaignsResponse200]:
    """List Campaigns

     Retrieves a list of campaigns based on the provided filters and pagination parameters.

    Args:
        filterorg_key (str):
        filtertitle (str | Unset):  Example: Building Campaign.
        filtercampaign_id (UUID | Unset):
        filterstart_date_min (datetime.datetime | Unset):
        filterstart_date_max (datetime.datetime | Unset):
        filterend_date_min (datetime.datetime | Unset):
        filterend_date_max (datetime.datetime | Unset):
        filterstate (GetAllCampaignsFilterstate | Unset):
        sort (GetAllCampaignsSortType0 | Unset):
        include (list[GetAllCampaignsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllCampaignsCollectionTotal | Unset):  Default: 'omit'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllCampaignsResponse200]
    """

    kwargs = _get_kwargs(
        filterorg_key=filterorg_key,
        filtertitle=filtertitle,
        filtercampaign_id=filtercampaign_id,
        filterstart_date_min=filterstart_date_min,
        filterstart_date_max=filterstart_date_max,
        filterend_date_min=filterend_date_min,
        filterend_date_max=filterend_date_max,
        filterstate=filterstate,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filtertitle: str | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filterstart_date_min: datetime.datetime | Unset = UNSET,
    filterstart_date_max: datetime.datetime | Unset = UNSET,
    filterend_date_min: datetime.datetime | Unset = UNSET,
    filterend_date_max: datetime.datetime | Unset = UNSET,
    filterstate: GetAllCampaignsFilterstate | Unset = UNSET,
    sort: GetAllCampaignsSortType0 | Unset = UNSET,
    include: list[GetAllCampaignsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllCampaignsCollectionTotal | Unset = "omit",
) -> GetAllCampaignsResponse200 | None:
    """List Campaigns

     Retrieves a list of campaigns based on the provided filters and pagination parameters.

    Args:
        filterorg_key (str):
        filtertitle (str | Unset):  Example: Building Campaign.
        filtercampaign_id (UUID | Unset):
        filterstart_date_min (datetime.datetime | Unset):
        filterstart_date_max (datetime.datetime | Unset):
        filterend_date_min (datetime.datetime | Unset):
        filterend_date_max (datetime.datetime | Unset):
        filterstate (GetAllCampaignsFilterstate | Unset):
        sort (GetAllCampaignsSortType0 | Unset):
        include (list[GetAllCampaignsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllCampaignsCollectionTotal | Unset):  Default: 'omit'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllCampaignsResponse200
    """

    return sync_detailed(
        client=client,
        filterorg_key=filterorg_key,
        filtertitle=filtertitle,
        filtercampaign_id=filtercampaign_id,
        filterstart_date_min=filterstart_date_min,
        filterstart_date_max=filterstart_date_max,
        filterend_date_min=filterend_date_min,
        filterend_date_max=filterend_date_max,
        filterstate=filterstate,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filtertitle: str | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filterstart_date_min: datetime.datetime | Unset = UNSET,
    filterstart_date_max: datetime.datetime | Unset = UNSET,
    filterend_date_min: datetime.datetime | Unset = UNSET,
    filterend_date_max: datetime.datetime | Unset = UNSET,
    filterstate: GetAllCampaignsFilterstate | Unset = UNSET,
    sort: GetAllCampaignsSortType0 | Unset = UNSET,
    include: list[GetAllCampaignsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllCampaignsCollectionTotal | Unset = "omit",
) -> Response[GetAllCampaignsResponse200]:
    """List Campaigns

     Retrieves a list of campaigns based on the provided filters and pagination parameters.

    Args:
        filterorg_key (str):
        filtertitle (str | Unset):  Example: Building Campaign.
        filtercampaign_id (UUID | Unset):
        filterstart_date_min (datetime.datetime | Unset):
        filterstart_date_max (datetime.datetime | Unset):
        filterend_date_min (datetime.datetime | Unset):
        filterend_date_max (datetime.datetime | Unset):
        filterstate (GetAllCampaignsFilterstate | Unset):
        sort (GetAllCampaignsSortType0 | Unset):
        include (list[GetAllCampaignsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllCampaignsCollectionTotal | Unset):  Default: 'omit'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllCampaignsResponse200]
    """

    kwargs = _get_kwargs(
        filterorg_key=filterorg_key,
        filtertitle=filtertitle,
        filtercampaign_id=filtercampaign_id,
        filterstart_date_min=filterstart_date_min,
        filterstart_date_max=filterstart_date_max,
        filterend_date_min=filterend_date_min,
        filterend_date_max=filterend_date_max,
        filterstate=filterstate,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterorg_key: str,
    filtertitle: str | Unset = UNSET,
    filtercampaign_id: UUID | Unset = UNSET,
    filterstart_date_min: datetime.datetime | Unset = UNSET,
    filterstart_date_max: datetime.datetime | Unset = UNSET,
    filterend_date_min: datetime.datetime | Unset = UNSET,
    filterend_date_max: datetime.datetime | Unset = UNSET,
    filterstate: GetAllCampaignsFilterstate | Unset = UNSET,
    sort: GetAllCampaignsSortType0 | Unset = UNSET,
    include: list[GetAllCampaignsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllCampaignsCollectionTotal | Unset = "omit",
) -> GetAllCampaignsResponse200 | None:
    """List Campaigns

     Retrieves a list of campaigns based on the provided filters and pagination parameters.

    Args:
        filterorg_key (str):
        filtertitle (str | Unset):  Example: Building Campaign.
        filtercampaign_id (UUID | Unset):
        filterstart_date_min (datetime.datetime | Unset):
        filterstart_date_max (datetime.datetime | Unset):
        filterend_date_min (datetime.datetime | Unset):
        filterend_date_max (datetime.datetime | Unset):
        filterstate (GetAllCampaignsFilterstate | Unset):
        sort (GetAllCampaignsSortType0 | Unset):
        include (list[GetAllCampaignsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllCampaignsCollectionTotal | Unset):  Default: 'omit'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllCampaignsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterorg_key=filterorg_key,
            filtertitle=filtertitle,
            filtercampaign_id=filtercampaign_id,
            filterstart_date_min=filterstart_date_min,
            filterstart_date_max=filterstart_date_max,
            filterend_date_min=filterend_date_min,
            filterend_date_max=filterend_date_max,
            filterstate=filterstate,
            sort=sort,
            include=include,
            pagenumber=pagenumber,
            pagesize=pagesize,
            collection_total=collection_total,
        )
    ).parsed

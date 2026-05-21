from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_all_links_filterstatus import GetAllLinksFilterstatus
from ...models.get_all_links_response_200 import GetAllLinksResponse200
from ...models.get_all_links_sort_type_0 import GetAllLinksSortType0
from ...models.get_all_links_sort_type_1 import GetAllLinksSortType1
from ...models.get_all_links_sort_type_2 import GetAllLinksSortType2
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterstatus: GetAllLinksFilterstatus | Unset = UNSET,
    filterhas_tap: bool | Unset = UNSET,
    filterdeleted: bool | Unset = UNSET,
    sort: GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[app_key]"] = filterapp_key

    params["filter[short_code]"] = filtershort_code

    params["filter[title]"] = filtertitle

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    params["filter[has_tap]"] = filterhas_tap

    params["filter[deleted]"] = filterdeleted

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    elif isinstance(sort, str):
        json_sort = sort
    elif isinstance(sort, str):
        json_sort = sort
    else:
        json_sort = sort

    params["sort"] = json_sort

    params["page[number]"] = pagenumber

    params["page[size]"] = pagesize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/pages/v1/links",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetAllLinksResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllLinksResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | GetAllLinksResponse200]:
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
    filterapp_key: str | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterstatus: GetAllLinksFilterstatus | Unset = UNSET,
    filterhas_tap: bool | Unset = UNSET,
    filterdeleted: bool | Unset = UNSET,
    sort: GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Response[ErrorResponse | GetAllLinksResponse200]:
    """List Links

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtershort_code (str | Unset):
        filtertitle (str | Unset):
        filterstatus (GetAllLinksFilterstatus | Unset):
        filterhas_tap (bool | Unset):
        filterdeleted (bool | Unset):
        sort (GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllLinksResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtershort_code=filtershort_code,
        filtertitle=filtertitle,
        filterstatus=filterstatus,
        filterhas_tap=filterhas_tap,
        filterdeleted=filterdeleted,
        sort=sort,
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
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterstatus: GetAllLinksFilterstatus | Unset = UNSET,
    filterhas_tap: bool | Unset = UNSET,
    filterdeleted: bool | Unset = UNSET,
    sort: GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> ErrorResponse | GetAllLinksResponse200 | None:
    """List Links

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtershort_code (str | Unset):
        filtertitle (str | Unset):
        filterstatus (GetAllLinksFilterstatus | Unset):
        filterhas_tap (bool | Unset):
        filterdeleted (bool | Unset):
        sort (GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllLinksResponse200
    """

    return sync_detailed(
        client=client,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtershort_code=filtershort_code,
        filtertitle=filtertitle,
        filterstatus=filterstatus,
        filterhas_tap=filterhas_tap,
        filterdeleted=filterdeleted,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterstatus: GetAllLinksFilterstatus | Unset = UNSET,
    filterhas_tap: bool | Unset = UNSET,
    filterdeleted: bool | Unset = UNSET,
    sort: GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> Response[ErrorResponse | GetAllLinksResponse200]:
    """List Links

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtershort_code (str | Unset):
        filtertitle (str | Unset):
        filterstatus (GetAllLinksFilterstatus | Unset):
        filterhas_tap (bool | Unset):
        filterdeleted (bool | Unset):
        sort (GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllLinksResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtershort_code=filtershort_code,
        filtertitle=filtertitle,
        filterstatus=filterstatus,
        filterhas_tap=filterhas_tap,
        filterdeleted=filterdeleted,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterstatus: GetAllLinksFilterstatus | Unset = UNSET,
    filterhas_tap: bool | Unset = UNSET,
    filterdeleted: bool | Unset = UNSET,
    sort: GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
) -> ErrorResponse | GetAllLinksResponse200 | None:
    """List Links

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtershort_code (str | Unset):
        filtertitle (str | Unset):
        filterstatus (GetAllLinksFilterstatus | Unset):
        filterhas_tap (bool | Unset):
        filterdeleted (bool | Unset):
        sort (GetAllLinksSortType0 | GetAllLinksSortType1 | GetAllLinksSortType2 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllLinksResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterid=filterid,
            filterapp_key=filterapp_key,
            filtershort_code=filtershort_code,
            filtertitle=filtertitle,
            filterstatus=filterstatus,
            filterhas_tap=filterhas_tap,
            filterdeleted=filterdeleted,
            sort=sort,
            pagenumber=pagenumber,
            pagesize=pagesize,
        )
    ).parsed

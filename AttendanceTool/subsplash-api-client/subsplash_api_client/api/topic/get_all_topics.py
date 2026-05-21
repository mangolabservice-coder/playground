import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_all_topics_page import GetAllTopicsPage
from ...models.get_all_topics_response_200 import GetAllTopicsResponse200
from ...models.get_all_topics_sort_type_0 import GetAllTopicsSortType0
from ...models.get_all_topics_sort_type_1 import GetAllTopicsSortType1
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteris_general: bool | Unset = UNSET,
    filteris_private: bool | Unset = UNSET,
    filterdeactivated_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset = UNSET,
    page: GetAllTopicsPage | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["filter[app_key]"] = filterapp_key

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[is_general]"] = filteris_general

    params["filter[is_private]"] = filteris_private

    json_filterdeactivated_at: str | Unset = UNSET
    if not isinstance(filterdeactivated_at, Unset):
        json_filterdeactivated_at = filterdeactivated_at.isoformat()
    params["filter[deactivated_at]"] = json_filterdeactivated_at

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    elif isinstance(sort, str):
        json_sort = sort
    else:
        json_sort = sort

    params["sort"] = json_sort

    json_page: dict[str, Any] | Unset = UNSET
    if not isinstance(page, Unset):
        json_page = page.to_dict()
    if not isinstance(json_page, Unset):
        params.update(json_page)

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/topics",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetAllTopicsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllTopicsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetAllTopicsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteris_general: bool | Unset = UNSET,
    filteris_private: bool | Unset = UNSET,
    filterdeactivated_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset = UNSET,
    page: GetAllTopicsPage | Unset = UNSET,
) -> Response[GetAllTopicsResponse200]:
    """List Topics

     Lists all Topics based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filteris_general (bool | Unset):
        filteris_private (bool | Unset):
        filterdeactivated_at (datetime.datetime | Unset):
        sort (GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset):
        page (GetAllTopicsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllTopicsResponse200]
    """

    kwargs = _get_kwargs(
        filterapp_key=filterapp_key,
        filterid=filterid,
        filteris_general=filteris_general,
        filteris_private=filteris_private,
        filterdeactivated_at=filterdeactivated_at,
        sort=sort,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteris_general: bool | Unset = UNSET,
    filteris_private: bool | Unset = UNSET,
    filterdeactivated_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset = UNSET,
    page: GetAllTopicsPage | Unset = UNSET,
) -> GetAllTopicsResponse200 | None:
    """List Topics

     Lists all Topics based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filteris_general (bool | Unset):
        filteris_private (bool | Unset):
        filterdeactivated_at (datetime.datetime | Unset):
        sort (GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset):
        page (GetAllTopicsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllTopicsResponse200
    """

    return sync_detailed(
        client=client,
        filterapp_key=filterapp_key,
        filterid=filterid,
        filteris_general=filteris_general,
        filteris_private=filteris_private,
        filterdeactivated_at=filterdeactivated_at,
        sort=sort,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteris_general: bool | Unset = UNSET,
    filteris_private: bool | Unset = UNSET,
    filterdeactivated_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset = UNSET,
    page: GetAllTopicsPage | Unset = UNSET,
) -> Response[GetAllTopicsResponse200]:
    """List Topics

     Lists all Topics based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filteris_general (bool | Unset):
        filteris_private (bool | Unset):
        filterdeactivated_at (datetime.datetime | Unset):
        sort (GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset):
        page (GetAllTopicsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllTopicsResponse200]
    """

    kwargs = _get_kwargs(
        filterapp_key=filterapp_key,
        filterid=filterid,
        filteris_general=filteris_general,
        filteris_private=filteris_private,
        filterdeactivated_at=filterdeactivated_at,
        sort=sort,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteris_general: bool | Unset = UNSET,
    filteris_private: bool | Unset = UNSET,
    filterdeactivated_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset = UNSET,
    page: GetAllTopicsPage | Unset = UNSET,
) -> GetAllTopicsResponse200 | None:
    """List Topics

     Lists all Topics based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filteris_general (bool | Unset):
        filteris_private (bool | Unset):
        filterdeactivated_at (datetime.datetime | Unset):
        sort (GetAllTopicsSortType0 | GetAllTopicsSortType1 | Unset):
        page (GetAllTopicsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllTopicsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterapp_key=filterapp_key,
            filterid=filterid,
            filteris_general=filteris_general,
            filteris_private=filteris_private,
            filterdeactivated_at=filterdeactivated_at,
            sort=sort,
            page=page,
        )
    ).parsed

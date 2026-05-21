import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_all_topic_subscriptions_page import GetAllTopicSubscriptionsPage
from ...models.get_all_topic_subscriptions_response_200 import GetAllTopicSubscriptionsResponse200
from ...models.get_all_topic_subscriptions_sort_type_0 import (
    GetAllTopicSubscriptionsSortType0,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filtertopic: UUID | Unset = UNSET,
    filterplatform_endpoint: UUID | Unset = UNSET,
    filterdeleted_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicSubscriptionsSortType0 | Unset = UNSET,
    page: GetAllTopicSubscriptionsPage | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["filter[app_key]"] = filterapp_key

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    json_filtertopic: str | Unset = UNSET
    if not isinstance(filtertopic, Unset):
        json_filtertopic = str(filtertopic)
    params["filter[topic]"] = json_filtertopic

    json_filterplatform_endpoint: str | Unset = UNSET
    if not isinstance(filterplatform_endpoint, Unset):
        json_filterplatform_endpoint = str(filterplatform_endpoint)
    params["filter[platform_endpoint]"] = json_filterplatform_endpoint

    json_filterdeleted_at: str | Unset = UNSET
    if not isinstance(filterdeleted_at, Unset):
        json_filterdeleted_at = filterdeleted_at.isoformat()
    params["filter[deleted_at]"] = json_filterdeleted_at

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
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
        "url": "/topic-subscriptions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetAllTopicSubscriptionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllTopicSubscriptionsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetAllTopicSubscriptionsResponse200]:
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
    filtertopic: UUID | Unset = UNSET,
    filterplatform_endpoint: UUID | Unset = UNSET,
    filterdeleted_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicSubscriptionsSortType0 | Unset = UNSET,
    page: GetAllTopicSubscriptionsPage | Unset = UNSET,
) -> Response[GetAllTopicSubscriptionsResponse200]:
    """List Topic Subscriptions

     Lists all Topic Subscriptions based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filtertopic (UUID | Unset):
        filterplatform_endpoint (UUID | Unset):
        filterdeleted_at (datetime.datetime | Unset):
        sort (GetAllTopicSubscriptionsSortType0 | Unset):
        page (GetAllTopicSubscriptionsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllTopicSubscriptionsResponse200]
    """

    kwargs = _get_kwargs(
        filterapp_key=filterapp_key,
        filterid=filterid,
        filtertopic=filtertopic,
        filterplatform_endpoint=filterplatform_endpoint,
        filterdeleted_at=filterdeleted_at,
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
    filtertopic: UUID | Unset = UNSET,
    filterplatform_endpoint: UUID | Unset = UNSET,
    filterdeleted_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicSubscriptionsSortType0 | Unset = UNSET,
    page: GetAllTopicSubscriptionsPage | Unset = UNSET,
) -> GetAllTopicSubscriptionsResponse200 | None:
    """List Topic Subscriptions

     Lists all Topic Subscriptions based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filtertopic (UUID | Unset):
        filterplatform_endpoint (UUID | Unset):
        filterdeleted_at (datetime.datetime | Unset):
        sort (GetAllTopicSubscriptionsSortType0 | Unset):
        page (GetAllTopicSubscriptionsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllTopicSubscriptionsResponse200
    """

    return sync_detailed(
        client=client,
        filterapp_key=filterapp_key,
        filterid=filterid,
        filtertopic=filtertopic,
        filterplatform_endpoint=filterplatform_endpoint,
        filterdeleted_at=filterdeleted_at,
        sort=sort,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterapp_key: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filtertopic: UUID | Unset = UNSET,
    filterplatform_endpoint: UUID | Unset = UNSET,
    filterdeleted_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicSubscriptionsSortType0 | Unset = UNSET,
    page: GetAllTopicSubscriptionsPage | Unset = UNSET,
) -> Response[GetAllTopicSubscriptionsResponse200]:
    """List Topic Subscriptions

     Lists all Topic Subscriptions based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filtertopic (UUID | Unset):
        filterplatform_endpoint (UUID | Unset):
        filterdeleted_at (datetime.datetime | Unset):
        sort (GetAllTopicSubscriptionsSortType0 | Unset):
        page (GetAllTopicSubscriptionsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllTopicSubscriptionsResponse200]
    """

    kwargs = _get_kwargs(
        filterapp_key=filterapp_key,
        filterid=filterid,
        filtertopic=filtertopic,
        filterplatform_endpoint=filterplatform_endpoint,
        filterdeleted_at=filterdeleted_at,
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
    filtertopic: UUID | Unset = UNSET,
    filterplatform_endpoint: UUID | Unset = UNSET,
    filterdeleted_at: datetime.datetime | Unset = UNSET,
    sort: GetAllTopicSubscriptionsSortType0 | Unset = UNSET,
    page: GetAllTopicSubscriptionsPage | Unset = UNSET,
) -> GetAllTopicSubscriptionsResponse200 | None:
    """List Topic Subscriptions

     Lists all Topic Subscriptions based on requested filters

    Args:
        filterapp_key (str | Unset):
        filterid (UUID | Unset):
        filtertopic (UUID | Unset):
        filterplatform_endpoint (UUID | Unset):
        filterdeleted_at (datetime.datetime | Unset):
        sort (GetAllTopicSubscriptionsSortType0 | Unset):
        page (GetAllTopicSubscriptionsPage | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllTopicSubscriptionsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterapp_key=filterapp_key,
            filterid=filterid,
            filtertopic=filtertopic,
            filterplatform_endpoint=filterplatform_endpoint,
            filterdeleted_at=filterdeleted_at,
            sort=sort,
            page=page,
        )
    ).parsed

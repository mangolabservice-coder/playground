from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_refunds_fields import ListRefundsFields
from ...models.list_refunds_include_item import ListRefundsIncludeItem
from ...models.list_refunds_page import ListRefundsPage
from ...models.list_refunds_response_200 import ListRefundsResponse200
from ...models.list_refunds_sort_type_0 import ListRefundsSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: ListRefundsPage | Unset = UNSET,
    sort: ListRefundsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListRefundsFields | Unset = UNSET,
    include: list[ListRefundsIncludeItem] | Unset = UNSET,
    filterpayment_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_page: dict[str, Any] | Unset = UNSET
    if not isinstance(page, Unset):
        json_page = page.to_dict()
    if not isinstance(json_page, Unset):
        params.update(json_page)

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort

    params["sort"] = json_sort

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[org_key]"] = filterorg_key

    json_fields: dict[str, Any] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields.to_dict()
    if not isinstance(json_fields, Unset):
        params.update(json_fields)

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    json_filterpayment_id: str | Unset = UNSET
    if not isinstance(filterpayment_id, Unset):
        json_filterpayment_id = str(filterpayment_id)
    params["filter[payment.id]"] = json_filterpayment_id

    params["filter[external_id]"] = filterexternal_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/refunds",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListRefundsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListRefundsResponse200.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ListRefundsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListRefundsPage | Unset = UNSET,
    sort: ListRefundsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListRefundsFields | Unset = UNSET,
    include: list[ListRefundsIncludeItem] | Unset = UNSET,
    filterpayment_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
) -> Response[Error | ListRefundsResponse200]:
    """List Refunds

     Lists all Refunds by Org

    Args:
        page (ListRefundsPage | Unset):
        sort (ListRefundsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListRefundsFields | Unset):
        include (list[ListRefundsIncludeItem] | Unset):
        filterpayment_id (UUID | Unset):
        filterexternal_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRefundsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        include=include,
        filterpayment_id=filterpayment_id,
        filterexternal_id=filterexternal_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: ListRefundsPage | Unset = UNSET,
    sort: ListRefundsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListRefundsFields | Unset = UNSET,
    include: list[ListRefundsIncludeItem] | Unset = UNSET,
    filterpayment_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
) -> Error | ListRefundsResponse200 | None:
    """List Refunds

     Lists all Refunds by Org

    Args:
        page (ListRefundsPage | Unset):
        sort (ListRefundsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListRefundsFields | Unset):
        include (list[ListRefundsIncludeItem] | Unset):
        filterpayment_id (UUID | Unset):
        filterexternal_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRefundsResponse200
    """

    return sync_detailed(
        client=client,
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        include=include,
        filterpayment_id=filterpayment_id,
        filterexternal_id=filterexternal_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListRefundsPage | Unset = UNSET,
    sort: ListRefundsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListRefundsFields | Unset = UNSET,
    include: list[ListRefundsIncludeItem] | Unset = UNSET,
    filterpayment_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
) -> Response[Error | ListRefundsResponse200]:
    """List Refunds

     Lists all Refunds by Org

    Args:
        page (ListRefundsPage | Unset):
        sort (ListRefundsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListRefundsFields | Unset):
        include (list[ListRefundsIncludeItem] | Unset):
        filterpayment_id (UUID | Unset):
        filterexternal_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRefundsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        include=include,
        filterpayment_id=filterpayment_id,
        filterexternal_id=filterexternal_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: ListRefundsPage | Unset = UNSET,
    sort: ListRefundsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListRefundsFields | Unset = UNSET,
    include: list[ListRefundsIncludeItem] | Unset = UNSET,
    filterpayment_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
) -> Error | ListRefundsResponse200 | None:
    """List Refunds

     Lists all Refunds by Org

    Args:
        page (ListRefundsPage | Unset):
        sort (ListRefundsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListRefundsFields | Unset):
        include (list[ListRefundsIncludeItem] | Unset):
        filterpayment_id (UUID | Unset):
        filterexternal_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRefundsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            sort=sort,
            filterid=filterid,
            filterorg_key=filterorg_key,
            fields=fields,
            include=include,
            filterpayment_id=filterpayment_id,
            filterexternal_id=filterexternal_id,
        )
    ).parsed
